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

    def test_invalid_request_visibility(self):
        ep, digest, body, approval = metadata.prepare(self.clip, self.manifest)
        for status in ({}, {"privacyStatus": "public"}, {"privacyStatus": "unlisted"},
                       {"privacyStatus": "private", "publishAt": "2099-01-01T00:00:00Z"}):
            with self.subTest(status=status), patch.object(
                    publish, "prepare", return_value=(ep, digest, dict(body, status=status), approval)):
                with self.assertRaisesRegex(ValueError, "explicit private"):
                    self.upload()
        self.yt.videos.return_value.insert.assert_not_called()
        self.assertEqual(self.db.execute("SELECT count(*) FROM uploads").fetchone()[0], 0)

    def test_uncertain_network_result_locks_content_under_another_episode(self):
        self.req.resumable_uri = None
        self.req.next_chunk.side_effect = ConnectionResetError()
        with self.assertRaises(ConnectionResetError):
            self.upload()
        self.m["episode"] = "EPother"
        self.save()
        self.cfg["approved_uploads"].append(metadata.prepare(self.clip, self.manifest)[3])
        self.config()
        with self.assertRaises(sqlite3.IntegrityError):
            self.upload()
        self.assertEqual(self.yt.videos.return_value.insert.call_count, 1)

    def test_past_or_offsetless_schedule(self):
        for slot in ("2000-01-01T10:00:00+07:00", "2099-01-01T10:00:00"):
            with self.subTest(slot=slot), self.assertRaises(ValueError):
                publish.schedule(self.home, self.cfg, self.db, self.yt, self.vid, slot)
        self.yt.videos.return_value.update.assert_not_called()

    def test_schedule_without_approved_slot(self):
        self.upload()
        self.yt.videos.return_value.list.return_value.execute.return_value = {"items": [{
            "snippet": {"channelId": self.id}, "status": {"privacyStatus": "private"},
            "processingDetails": {"processingStatus": "succeeded"}}]}
        slot = (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()
        with self.assertRaisesRegex(ValueError, "lacks approval"):
            publish.schedule(self.home, self.cfg, self.db, self.yt, self.vid, slot)
        self.yt.videos.return_value.update.assert_not_called()

    def test_wrong_account_in_interactive_upload_grant(self):
        try:
            from google_auth_oauthlib.flow import InstalledAppFlow
            from keyring.backends.Windows import WinVaultKeyring
        except ImportError:
            self.skipTest("Requires the project OAuth environment")
        client = self.home / "desktop.json"
        client.write_text(json.dumps({"installed": {
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token"}}), encoding="utf8")
        scopes = [auth.BASE + scope for scope in auth.SCOPES["upload"]]
        grant = Mock(granted_scopes=scopes)
        self.yt.channels.return_value.list.return_value.execute.return_value = {"items": [{"id": "other"}]}
        with patch.object(InstalledAppFlow, "from_client_config") as flow, \
                patch.object(auth, "service", return_value=self.yt) as service, \
                patch.object(WinVaultKeyring, "get_password", return_value=None), \
                patch.object(WinVaultKeyring, "set_password") as store:
            flow.return_value.run_local_server.return_value = grant
            with self.assertRaisesRegex(ValueError, "channel does not match"):
                auth.credentials("upload", self.id, interactive=True, client=client)
            service.assert_called_once_with("youtube", grant)
            store.assert_not_called()

    def test_invalid_refresh_grant_requires_safe_reauthorization(self):
        try:
            from google.auth.exceptions import RefreshError
            from google.oauth2.credentials import Credentials
            from keyring.backends.Windows import WinVaultKeyring
        except ImportError:
            self.skipTest("Requires the project OAuth environment")
        stored = {"scopes": [auth.BASE + scope for scope in auth.SCOPES["upload"]]}
        with patch.object(WinVaultKeyring, "get_password", return_value=json.dumps(stored)), \
                patch.object(WinVaultKeyring, "set_password") as store, \
                patch.object(Credentials, "from_authorized_user_info") as load:
            cred = load.return_value
            cred.valid = False
            for reason in ("expired", "revoked"):
                cred.refresh.side_effect = RefreshError(reason, {"error": "invalid_grant"})
                with self.subTest(reason=reason), self.assertRaisesRegex(
                        auth.ReauthorizationRequired, "auth --profile upload"):
                    auth.credentials("upload", self.id)
            cred.refresh.side_effect = RefreshError("temporary", {"error": "temporarily_unavailable"})
            with self.assertRaises(RefreshError):
                auth.credentials("upload", self.id)
            store.assert_not_called()


if __name__ == "__main__":
    unittest.main()
