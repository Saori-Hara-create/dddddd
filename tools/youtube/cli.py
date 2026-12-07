"""Run from the repository root with py -m tools.youtube.cli."""
import argparse
import json
import sys
import tempfile
from pathlib import Path

from . import analytics, auth
from .metadata import prepare
from .publish import inspect_video, schedule, slot_utc, upload
from .state import channel_id, config, local_dir, registry, writing


def parser():
    p = argparse.ArgumentParser()
    subs = p.add_subparsers(dest="cmd", required=True)
    for name in ("status", "pause", "resume", "emergency-stop", "channel-info"):
        subs.add_parser(name)
    sub = subs.add_parser("auth")
    sub.add_argument("--profile", choices=auth.SCOPES, required=True)
    sub.add_argument("--client", type=Path, required=True)
    sub = subs.add_parser("revoke")
    sub.add_argument("--profile", choices=auth.SCOPES, required=True)
    sub.add_argument("--execute", action="store_true")
    for name in ("prepare-upload", "upload"):
        sub = subs.add_parser(name)
        sub.add_argument("--media", type=Path, required=True)
        sub.add_argument("--manifest", type=Path, required=True)
        if name == "upload":
            sub.add_argument("--private", action="store_true", required=True)
            sub.add_argument("--execute", action="store_true")
    sub = subs.add_parser("schedule")
    sub.add_argument("--video", required=True)
    sub.add_argument("--at", required=True)
    sub.add_argument("--execute", action="store_true")
    sub = subs.add_parser("processing")
    sub.add_argument("--video", required=True)
    sub = subs.add_parser("analytics")
    sub.add_argument("--days", type=int, choices=(1, 3, 7, 28), default=7)
    sub.add_argument("--dimension", choices=analytics.REPORTS, default="day")
    sub.add_argument("--video")
    sub.add_argument("--end")
    return p


def main(args):
    home = local_dir()
    stop = home / "STOP"
    if args.cmd in ("pause", "emergency-stop"):
        stop.touch()
        return {"writes": "stopped", "existing_native_schedules": "check in Studio"}
    if args.cmd == "resume":
        stop.unlink(missing_ok=True)
        return {"local_stop": False, "config_paused": config(home)["paused"]}
    cfg = config(home)
    if args.cmd == "revoke":
        if args.execute:
            auth.revoke(args.profile, channel_id(cfg))
        return {"dry_run": not args.execute, "profile": args.profile}
    if args.cmd == "status":
        with registry(home) as db:
            rows = db.execute("SELECT channel, episode, video, state, slot FROM uploads").fetchall()
        return {"mode": cfg["mode"], "paused": stop.exists() or cfg["paused"], "uploads": list(map(dict, rows))}
    if args.cmd in ("prepare-upload", "upload"):
        ep, _, body, fingerprint = prepare(args.media, args.manifest)
        if not getattr(args, "execute", False):
            return {"dry_run": True, "episode": ep, "approval": fingerprint, "metadata": body}
    if args.cmd == "schedule" and not args.execute:
        return {"dry_run": True, "video": args.video, "at": slot_utc(args.at), "mode": cfg["mode"],
                "channel_configured": bool(cfg["channel_id"])}
    profiles = {"channel-info": "read", "processing": "read", "schedule": "schedule", "upload": "upload",
                "analytics": "analytics"}
    cid = channel_id(cfg)
    if getattr(args, "execute", False):
        writing(home, cfg)
    if args.cmd == "auth":
        auth.credentials(args.profile, cid, interactive=True, client=args.client)
        return {"authorized_channel": cid, "profile": args.profile}
    cred = auth.credentials(profiles[args.cmd], cid)
    yt = auth.service("youtube", cred)
    if args.cmd == "upload":
        from googleapiclient.http import MediaIoBaseUpload
        with registry(home) as db:
            vid = upload(home, cfg, db, yt, args.media, args.manifest,
                         lambda stream: MediaIoBaseUpload(stream, mimetype="video/mp4", resumable=True, chunksize=8*1024*1024))
        return {"video": vid, "next": "processing"}
    if args.cmd == "schedule":
        with registry(home) as db:
            return {"scheduled": schedule(home, cfg, db, yt, args.video, args.at)}
    channel = auth.verify(yt, cid, details=args.cmd == "channel-info")
    if args.cmd == "channel-info":
        return {"channel": cid, "title": channel["snippet"]["title"],
                "custom_url": channel["snippet"].get("customUrl"), "statistics": channel["statistics"],
                "uploads_playlist": channel["contentDetails"]["relatedPlaylists"]["uploads"]}
    if args.cmd == "processing":
        item = inspect_video(yt, cid, args.video)
        return {"processing": item.get("processingDetails", {}).get("processingStatus"),
                "privacy": item["status"]["privacyStatus"], "publishAt": item["status"].get("publishAt")}
    data = analytics.report(auth.service("youtubeAnalytics", cred), cid, args.days, args.dimension, args.video, args.end)
    folder = home / "analytics"
    folder.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf8", suffix=".json", prefix="report-", dir=folder,
                                     delete=False) as out:
        json.dump(data, out, ensure_ascii=False)
    return {"report_file": out.name, "availability": data["availability"]}


if __name__ == "__main__":
    try:
        print(json.dumps(main(parser().parse_args()), ensure_ascii=True, indent=2))
    except auth.ReauthorizationRequired as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
    except (ValueError, FileNotFoundError, KeyError, ImportError) as exc:
        # Upstream exceptions may contain signed URLs, tokens or private response bodies.
        print("Aborted: check inputs, dependencies, approval, identity and local status. Error class:",
              type(exc).__name__, file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        print("Stopped; reconcile any pending action. Error class:", type(exc).__name__,
              "HTTP:", getattr(getattr(exc, "resp", None), "status", None), file=sys.stderr)
        sys.exit(1)
