import shutil
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .auth import verify
from .metadata import prepare
from .state import channel_id, writing


def send_chunks(request, guard, sleep=time.sleep):
    for attempt in range(4):
        try:
            while True:
                guard()
                _, response = request.next_chunk(num_retries=0)
                if response:
                    return response
        except Exception as exc:
            status = getattr(getattr(exc, "resp", None), "status", None)
            transient = isinstance(exc, (TimeoutError, ConnectionError)) or status in (429, 500, 502, 503, 504)
            if not transient or not request.resumable_uri or attempt == 3:
                raise
            sleep(2 ** attempt)


def upload(home, cfg, db, yt, media, manifest, make_media):
    cid = channel_id(cfg)
    guard = lambda: writing(home, cfg)
    guard()
    verify(yt, cid)
    with tempfile.TemporaryDirectory(dir=home) as temp:
        # Upload the exact immutable snapshot that passed the approval hash.
        if media.suffix.lower() != ".mp4":
            raise ValueError("Expected MP4")
        snapshot = Path(temp) / "release.mp4"
        shutil.copyfile(media, snapshot)
        ep, digest, body, approval = prepare(snapshot, manifest)
        status = body.get("status", {})
        if status.get("privacyStatus") != "private" or "publishAt" in status:
            raise ValueError("Upload requires explicit private visibility without a publication date")
        if approval not in cfg["approved_uploads"]:
            raise ValueError("Release fingerprint lacks owner approval")
        with db:
            db.execute("INSERT INTO uploads(channel,episode,digest,approval,state) VALUES(?,?,?,?,?)",
                       (cid, ep, digest, approval, "upload_uncertain"))
        with snapshot.open("rb") as stream:
            req = yt.videos().insert(part="snippet,status", body=body, media_body=make_media(stream),
                                     notifySubscribers=False)
            result = send_chunks(req, guard)
        video = result["id"]
        confirmed = result.get("status", {}).get("privacyStatus") == "private"
        with db:
            db.execute("UPDATE uploads SET video=?, state=? WHERE channel=? AND episode=?",
                       (video, "uploaded_private" if confirmed else "verify_privacy", cid, ep))
        if not confirmed:
            raise ValueError("Reconcile video privacy in Studio")
        return video


def inspect_video(yt, cid, video):
    items = yt.videos().list(part="snippet,status,processingDetails", id=video).execute()["items"]
    if len(items) != 1 or items[0]["snippet"]["channelId"] != cid:
        raise ValueError("Wrong or missing video")
    return items[0]


def slot_utc(value):
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None or dt <= datetime.now(timezone.utc) + timedelta(minutes=5):
        raise ValueError("Use an offset and allow five minutes before publication")
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds")


def schedule(home, cfg, db, yt, video, value):
    slot = slot_utc(value)
    cid = channel_id(cfg)
    writing(home, cfg)
    verify(yt, cid)
    item = inspect_video(yt, cid, video)
    status = item["status"]
    if (status["privacyStatus"] != "private" or status.get("publishAt")
            or item.get("processingDetails", {}).get("processingStatus") != "succeeded"):
        raise ValueError("Expected processed, unscheduled private video")
    if {"video": video, "at": slot} not in cfg["approved_schedules"]:
        raise ValueError("Publication slot lacks approval")
    with db:
        db.execute("BEGIN IMMEDIATE")
        count = db.execute("SELECT count(*) FROM uploads WHERE channel=? AND substr(slot,1,10)=?",
                           (cid, slot[:10])).fetchone()[0]
        if count >= cfg["daily_publish_limit"]:
            raise ValueError("UTC daily publishing limit")
        changed = db.execute("""UPDATE uploads SET slot=?,state='schedule_uncertain'
            WHERE channel=? AND video=? AND state='uploaded_private'""", (slot, cid, video)).rowcount
        if not changed:
            raise ValueError("Video not eligible in registry")
    writable = ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids", "containsSyntheticMedia")
    patch = {k: status[k] for k in writable if k in status}
    patch.update(privacyStatus="private", publishAt=slot)
    writing(home, cfg)
    slot_utc(slot)
    req = yt.videos().update(part="status", body={"id": video, "status": patch})
    req.headers["If-Match"] = item["etag"]
    saved = req.execute(num_retries=0)
    returned = saved.get("status", {})
    if (saved.get("id") != video or returned.get("privacyStatus") != "private"
            or not returned.get("publishAt")
            or datetime.fromisoformat(returned["publishAt"]) != datetime.fromisoformat(slot)):
        raise ValueError("Reconcile scheduled publication in Studio")
    with db:
        db.execute("UPDATE uploads SET state='scheduled' WHERE channel=? AND video=?", (cid, video))
    return slot
