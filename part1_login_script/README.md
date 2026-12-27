# Part 1: Failed-login script

Lists every IP address with **more than 10** failed logins, and flags a second, quieter pattern:
an IP that fails on several accounts and then succeeds on a different one.

## Files
- `login_log.csv` — small test log: `time, ip, username, result`
- `find_failed_logins.py` — the script
- `test_find_failed_logins.py` — tests that prove the three required cases

## Run
```bash
python find_failed_logins.py            # uses login_log.csv
python find_failed_logins.py other.csv  # or point it at another log
python -m unittest                      # run the tests
```

## Output
```
IP addresses with more than 10 failed logins:
  203.0.113.10  14 failures
  198.51.100.7  11 failures

Extra check - failed on several accounts, then got into another:
  203.0.113.77  failed on alice, bob, carol, then logged in as dave at 2026-12-27T09:33:15
```

## The test data on purpose
| IP | What it is | Listed? |
|---|---|---|
| `203.0.113.10` | 14 failures on one account (brute force) | Yes |
| `198.51.100.7` | 11 failures across several accounts | Yes |
| `192.0.2.25` | **exactly 10** failures | **No** — "more than 10" means 10 does not count |
| `203.0.113.77` | fails on alice, bob, carol, then **logs in as dave** | Not by the count rule — caught by the extra check |
| `192.0.2.41` | one failure then a success (a normal typo) | No |

## Why the extra check matters
`203.0.113.77` is the dangerous one, and a plain "more than 10 failures" rule **misses it** — it only
has 3 failures. An attacker who sprays three accounts and gets into a fourth never trips a high count.
So the script also reports any IP that failed on 3+ accounts and then succeeded on an account it had
**not** failed on. This is password spraying / credential stuffing that ends in a successful login.

## First 30 minutes for `203.0.113.77` (in order)
1. Confirm the breach: pull every log line for `203.0.113.77` and confirm the `dave` success at 09:33:15 came right after failures on alice, bob and carol from the same IP.
2. Contain the account: disable or force-logout `dave`, kill active sessions/tokens, and reset the password.
3. Block the source: block `203.0.113.77` at the firewall/WAF and check whether the same IP touched any other account or service.
4. Measure the blast radius: check what `dave` did after 09:33:15 (data read, changes, payments, new rules/forwarding) and whether other accounts also succeeded from nearby IPs.
5. Record and escalate: save the evidence, raise the incident ticket, tell the account owner, and require MFA plus rate-limiting/lockout so three-account spraying is throttled next time.
