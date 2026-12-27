import unittest
from pathlib import Path

from find_failed_logins import failed_then_got_in, read_log, too_many_failures

ROWS = read_log(Path(__file__).with_name("login_log.csv"))


class LoginLogTest(unittest.TestCase):
    def test_lists_only_ips_with_more_than_10_failures(self):
        self.assertEqual(too_many_failures(ROWS), {"203.0.113.10": 14, "198.51.100.7": 11})

    def test_ip_with_exactly_10_failures_is_in_the_log_but_not_listed(self):
        failures = [r for r in ROWS if r["ip"] == "192.0.2.25" and r["result"] == "failure"]
        self.assertEqual(len(failures), 10)
        self.assertNotIn("192.0.2.25", too_many_failures(ROWS))

    def test_finds_the_ip_that_failed_on_three_accounts_then_got_in(self):
        self.assertEqual(
            failed_then_got_in(ROWS),
            [("203.0.113.77", ["alice", "bob", "carol"], "dave", "2026-12-27T09:33:15")],
        )


if __name__ == "__main__":
    unittest.main()
