import hashlib
import json
import re

CHECKS = ("qa", "originality", "asset_rights", "community", "advertisers", "accurate_english_metadata")


def prepare(media, manifest):
    m = json.loads(manifest.read_text(encoding="utf-8-sig"))
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", m["episode"]):
        raise ValueError("Invalid episode")
    if media.suffix.lower() != ".mp4" or media.stat().st_size == 0:
        raise ValueError("Expected nonempty MP4")
    with media.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != m["sha256"] or any(m["checks"].get(k) is not True for k in CHECKS):
        raise ValueError("Media digest or editorial checks incomplete")
    title, description = m["title"], m["description"]
    if not (0 < len(title.strip()) <= 100 and description.strip() and len(description.encode()) <= 5000):
        raise ValueError("Invalid title or description")
    if any(c in title + description for c in "<>") or not re.fullmatch(r"[1-9][0-9]*", m["category_id"]):
        raise ValueError("Invalid metadata or category")
    if any(type(m[k]) is not bool for k in ("made_for_kids", "synthetic")):
        raise ValueError("Review audience and disclosure")
    body = {"snippet": {"title": title, "description": description, "categoryId": m["category_id"],
                        "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": m["made_for_kids"],
                       "containsSyntheticMedia": m["synthetic"]}}
    payload = [m["episode"], digest, body]
    approval = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    return m["episode"], digest, body, approval
