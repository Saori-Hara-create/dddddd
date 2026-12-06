"""Private, single-user Windows state; no credentials in this database."""
import json
import os
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "channel/CHANNEL_CONFIG.example.json"


def local_dir():
    path = (Path(os.environ["LOCALAPPDATA"]) / "MMO-YouTube").resolve()
    if path.is_relative_to(ROOT):
        raise ValueError("Local state must be outside the checkout")
    path.mkdir(parents=True, exist_ok=True)
    return path


def config(home):
    path = home / "config.json"
    cfg = json.loads((path if path.exists() else DEFAULT).read_text(encoding="utf-8-sig"))
    if cfg["mode"] not in ("ASSISTED", "SEMI_AUTONOMOUS", "AUTONOMOUS"):
        raise ValueError("Unknown mode")
    if type(cfg["paused"]) is not bool or type(cfg["daily_publish_limit"]) is not int:
        raise ValueError("Invalid configuration")
    return cfg


def channel_id(cfg):
    if not re.fullmatch(r"UC[A-Za-z0-9_-]{22}", cfg["channel_id"]):
        raise ValueError("Set the approved Channel ID")
    return cfg["channel_id"]


def writing(home, cfg):
    if config(home) != cfg or cfg["mode"] == "ASSISTED" or cfg["paused"] or (home / "STOP").exists():
        raise ValueError("Writes disabled or configuration changed")


def registry(home):
    db = sqlite3.connect(home / "registry.sqlite", timeout=5)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS uploads (
        channel TEXT, episode TEXT, digest TEXT, approval TEXT, video TEXT UNIQUE,
        state TEXT, slot TEXT, PRIMARY KEY(channel,episode), UNIQUE(channel,digest))""")
    return db
