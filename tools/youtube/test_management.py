"""Offline integration tests. No Google account or outbound transport."""
import hashlib
import json
import sqlite3
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import Mock, patch

from . import analytics, auth, cli, metadata, publish, scan_staged, state


class ManagementTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.db = state.registry(self.home)
        self.addCleanup(self.db.close)
        self.id = "UC" + "a"*22
        self.vid = "v"*11
        self.yt = Mock()
        self.yt.channels.return_value.list.return_value.execute.return_value = {"items": [{"id": self.id}]}
        self.req = self.yt.videos.return_value.insert.return_value
        self.response = {"id": self.vid, "status": {"privacyStatus": "private"}}
        self.req.next_chunk.return_value = (None, self.response)
        self.clip = self.home / "fake.mp4"
        self.clip.write_bytes(b"mock media for transport only")
        self.manifest = self.home / "episode.json"
        self.m = dict(episode="EPtest", sha256=hashlib.sha256(self.clip.read_bytes()).hexdigest(),
                      title="The Last Crumb", description="A crumb takes the lead.", category_id="23",
                      made_for_kids=False, synthetic=True, checks=dict.fromkeys(metadata.CHECKS, True))
        self.save()
        self.cfg = dict(mode="SEMI_AUTONOMOUS", channel_id=self.id, paused=False, daily_publish_limit=1,
                        approved_uploads=[metadata.prepare(self.clip,self.manifest)[3]], approved_schedules=[])
        self.config()

    def config(self):
        (self.home/"config.json").write_text(json.dumps(self.cfg), encoding="utf8")

    def save(self):
        self.manifest.write_text(json.dumps(self.m), encoding="utf8")

    def upload(self):
        return publish.upload(self.home,self.cfg,self.db,self.yt,self.clip,self.manifest,lambda stream: "mock")

    def test_01_mock_auth(self):
        self.assertEqual(auth.verify(self.yt,self.id)["id"],self.id)
        self.assertNotIn("youtube.upload",auth.SCOPES["analytics"])
        args = cli.parser().parse_args(["auth","--profile","read","--client","fake.json"])
        with patch.object(cli,"local_dir",return_value=self.home), patch.object(auth,"credentials") as grant:
            self.assertEqual(cli.main(args)["authorized_channel"],self.id)
            grant.assert_called_once_with("read", self.id, interactive=True, client=Path("fake.json"))

    def test_02_private_upload(self):
        self.assertEqual(self.upload(),self.vid)
        kw = self.yt.videos.return_value.insert.call_args.kwargs
        self.assertEqual(kw["body"]["status"]["privacyStatus"],"private")
        self.assertEqual(self.db.execute("select state from uploads").fetchone()[0],"uploaded_private")

    def test_03_metadata(self):
        self.m["made_for_kids"] = "false"
        self.save()
        with self.assertRaises(ValueError):
            self.upload()
        self.m["made_for_kids"] = False
        self.m["title"] = "Changed after approval"
        self.save()
        with self.assertRaises(ValueError):
            self.upload()
        self.yt.videos.return_value.insert.assert_not_called()

    def test_04_duplicates(self):
        self.upload()
        with self.assertRaises(sqlite3.IntegrityError):
            self.upload()
        self.assertEqual(self.yt.videos.return_value.insert.call_count,1)

    def test_05_wrong_channel(self):
        self.yt.channels.return_value.list.return_value.execute.return_value = {"items":[{"id":"wrong"}]}
        with self.assertRaises(ValueError):
            self.upload()
        self.yt.videos.return_value.insert.assert_not_called()

    def test_06_dry_run(self):
        when = (datetime.now(timezone.utc)+timedelta(days=1)).isoformat()
        args = cli.parser().parse_args(["schedule","--video",self.vid,"--at",when])
        with patch.object(cli,"local_dir",return_value=self.home), patch.object(auth,"credentials") as grant:
            self.assertTrue(cli.main(args)["dry_run"])
            grant.assert_not_called()

    def test_07_analytics(self):
        api = Mock()
        result = api.reports.return_value.query.return_value.execute
        result.return_value = {"columnHeaders":[{"name":"views"}],"rows":[[7]]}
        self.assertEqual(analytics.report(api,self.id,7,"day")["rows"],[{"views":7}])
        result.return_value = {}
        self.assertEqual(analytics.report(api,self.id,28,"day")["availability"],"no_rows")
        with self.assertRaises(ValueError):
            analytics.report(api,self.id,7,"elapsedVideoTimeRatio")

    def test_08_unknown_upload(self):
        self.req.next_chunk.side_effect = PermissionError("fake")
        with self.assertRaises(PermissionError):
            self.upload()
        with self.assertRaises(sqlite3.IntegrityError):
            self.upload()
        self.assertEqual(self.db.execute("select state from uploads").fetchone()[0],"upload_uncertain")

    def test_09_same_session_retry(self):
        self.req.resumable_uri = "mock-session"
        self.req.next_chunk.side_effect = [TimeoutError(), (None,self.response)]
        self.assertEqual(publish.send_chunks(self.req,lambda:None,lambda _:None),self.response)
        self.req.resumable_uri = None
        self.req.next_chunk.side_effect = TimeoutError()
        with self.assertRaises(TimeoutError):
            publish.send_chunks(self.req,lambda:None)

    def test_10_secrets(self):
        sample = b'{"refresh_' + b'token":"synth-test-marker"}'
        self.assertTrue(scan_staged.PATTERN.search(sample))
        self.assertTrue(scan_staged.PRIVATE.search("channel/private/report.json"))
        self.assertFalse(scan_staged.PRIVATE.search("channel/CHANNEL_CONFIG.example.json"))

    def test_11_schedule_modes_cap_and_stop(self):
        self.upload()
        when = publish.slot_utc((datetime.now(timezone.utc)+timedelta(days=1)).isoformat())
        self.cfg["approved_schedules"] = [{"video":self.vid,"at":when}]
        item = {"id":self.vid, "etag":"test-tag", "snippet":{"channelId":self.id},
                "status":{"privacyStatus":"private","embeddable":False},
                "processingDetails":{"processingStatus":"succeeded"}}
        self.yt.videos.return_value.list.return_value.execute.return_value = {"items":[item]}
        update = self.yt.videos.return_value.update
        update.return_value.headers = {}
        update.return_value.execute.return_value = {"id":self.vid, "status":{"privacyStatus":"private","publishAt":when}}
        for key,val in (("mode","ASSISTED"),("paused",True),("daily_publish_limit",0)):
            original = self.cfg[key]
            self.cfg[key] = val
            self.config()
            with self.assertRaises(ValueError):
                publish.schedule(self.home,self.cfg,self.db,self.yt,self.vid,when)
            self.cfg[key] = original
        self.config()
        (self.home/"STOP").touch()
        with self.assertRaises(ValueError):
            publish.schedule(self.home,self.cfg,self.db,self.yt,self.vid,when)
        (self.home/"STOP").unlink()
        update.assert_not_called()
        item["status"]["privacyStatus"] = "public"
        with self.assertRaises(ValueError):
            publish.schedule(self.home,self.cfg,self.db,self.yt,self.vid,when)
        item["status"]["privacyStatus"] = "private"
        publish.schedule(self.home,self.cfg,self.db,self.yt,self.vid,when)
        self.assertFalse(update.call_args.kwargs["body"]["status"]["embeddable"])
        with self.assertRaises(ValueError):
            publish.schedule(self.home,self.cfg,self.db,self.yt,self.vid,when)
        self.assertEqual(update.call_count,1)

    def test_12_unconfirmed_privacy(self):
        self.response["status"] = {}
        with self.assertRaises(ValueError):
            self.upload()
        self.assertEqual(tuple(self.db.execute("select video,state from uploads").fetchone()),
                         (self.vid,"verify_privacy"))


if __name__ == "__main__":
    unittest.main()
