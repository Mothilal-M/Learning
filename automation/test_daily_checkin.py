import base64
from datetime import datetime, timezone
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
import daily_checkin as app


def document(text, sha="old"):
    return {"content": base64.b64encode(text.encode()).decode(), "sha": sha}


def failure(code):
    return HTTPError("https://api.github.com/", code, "test", {}, None)


class CheckInTests(unittest.TestCase):
    instant = datetime(2026, 12, 25, 18, 30, tzinfo=timezone.utc)
    success = {"commit": {"html_url": "https://github.com/Mothilal-M/Learning/commit/test"}}

    def test_actual_local_date_and_preserve_existing_content(self):
        with patch.object(app, "api", side_effect=[document(app.HEADER), self.success]) as api:
            self.assertTrue(app.check_in(self.instant))
            payload = api.call_args.args[2]
            text = base64.b64decode(payload["content"]).decode()
            self.assertTrue(text.startswith(app.HEADER))
            self.assertIn("| 2026-12-26 | Automated repository check-in |", text)
            self.assertEqual(payload["author"]["date"], "2026-12-26T00:00:00+05:30")
            self.assertEqual(payload["author"]["date"], payload["committer"]["date"])
            self.assertEqual(payload["sha"], "old")

    def test_duplicate_day_does_not_commit(self):
        text = app.HEADER + "| 2026-12-26 | Automated repository check-in |\n"
        with patch.object(app, "api", return_value=document(text)) as api:
            self.assertFalse(app.check_in(self.instant))
            self.assertEqual(api.call_count, 1)

    def test_missing_log_is_created(self):
        with patch.object(app, "api", side_effect=[failure(404), self.success]) as api:
            self.assertTrue(app.check_in(self.instant))
            self.assertNotIn("sha", api.call_args.args[2])

    def test_conflict_rereads_and_preserves_new_content(self):
        newer = app.HEADER + "| 2026-12-25 | Automated repository check-in |\n"
        with patch.object(app, "api", side_effect=[document(app.HEADER), failure(409), document(newer, "new"), self.success]) as api:
            self.assertTrue(app.check_in(self.instant))
            payload = api.call_args.args[2]
            text = base64.b64decode(payload["content"]).decode()
            self.assertIn("| 2026-12-25 |", text)
            self.assertIn("| 2026-12-26 |", text)
            self.assertEqual(payload["sha"], "new")

    def test_permission_error_fails_instead_of_overwriting(self):
        with patch.object(app, "api", side_effect=failure(403)):
            with self.assertRaises(HTTPError):
                app.check_in(self.instant)

    def test_naive_time_rejected(self):
        with self.assertRaises(ValueError):
            app.check_in(datetime(2026, 12, 25))


if __name__ == "__main__":
    unittest.main()
