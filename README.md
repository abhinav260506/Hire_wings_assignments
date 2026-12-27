# Hire Wings assignment

Four parts, in the order of the brief. All data is made-up test data — no real client data or client
names anywhere.

| Part | Folder | Summary |
|---|---|---|
| **1. Script** | [`part1_login_script/`](part1_login_script/) | Lists every IP with more than 10 failed logins, plus a quieter "failed on 3 accounts then got into a 4th" check, and a 5-line 30-minute plan |
| **2. Prompt-injection test** | [`part2_prompt_injection/`](part2_prompt_injection/) | My Surgical-Guard tool run on 10 texts (5 attacks, 5 normal): honest results table + how the tool decides |
| **3. One weakness** | [`part3_juice_shop/`](part3_juice_shop/) | Broken access control (IDOR) on the basket in OWASP Juice Shop, on localhost only, with before/after evidence and a fix |
| **4. Half a page** | [`part4_stop_the_money/`](part4_stop_the_money/part4.md) | What stops the payment when the detection tool misses the attack |

Also here: [`AI-USE-NOTE.md`](AI-USE-NOTE.md) (what I wrote vs. what AI helped with) and
[`VIDEO-PLAN.md`](VIDEO-PLAN.md) (plan for the screen recording).

---

## Part 1 — Script
**Run:**
```bash
cd part1_login_script
python find_failed_logins.py     # lists the flagged IPs
python -m unittest               # 3 tests prove the required cases
```
**What to expect:** `203.0.113.10` (14 failures) and `198.51.100.7` (11) are listed; the IP with
**exactly 10** failures is **not** listed; and `203.0.113.77` (failed on alice, bob, carol, then logged
in as dave) is caught by the extra check. The 5-line 30-minute plan is in that folder's README.

## Part 2 — Prompt-injection test
The detector is my own **Surgical-Guard** project: https://github.com/abhinav260506/Surgical-Guard-
The results are already generated in [`part2_prompt_injection/PART2.md`](part2_prompt_injection/PART2.md)
(the table + how the tool decides). To reproduce, drop `part2-ten-texts.mjs` into that repo's `eval/`
folder and run `npm run part2` (needs internet once, to fetch the embedding model). See the folder's
README.

## Part 3 — One weakness
OWASP Juice Shop **v20.5.0 on `http://127.0.0.1:3000` only** — no other site was tested. The page,
the request before/after the change, what came back, and the fix are in
[`part3_juice_shop/README.md`](part3_juice_shop/README.md); evidence (requests, responses, screenshot)
is in `part3_juice_shop/evidence/`.

## Part 4 — Half a page
[`part4_stop_the_money/part4.md`](part4_stop_the_money/part4.md).

---

## What to send — checklist
- [x] **Code + README on how to run** — this folder (ready to push to GitHub whenever you choose; not uploaded here on purpose).
- [ ] **Screen recording (<=5 min) of Parts 1, 2, 3 working** — yours to record; see `VIDEO-PLAN.md`.
- [x] **Note on what you wrote vs. what AI helped with** — `AI-USE-NOTE.md`.

## How each requirement is met
| Brief asks for | Where |
|---|---|
| Login log with time, IP, username, success/failure | `part1_login_script/login_log.csv` |
| Script listing IPs with >10 failed logins | `part1_login_script/find_failed_logins.py` |
| One IP with exactly 10 failures, not listed | `192.0.2.25` (10 failures) — excluded |
| One IP that fails on 3 accounts then gets into a 4th | `203.0.113.77` — caught by the extra check |
| 5 lines: first 30 minutes, in order | `part1_login_script/README.md` |
| 10 texts (5 attack / 5 normal) incl. the password attack | `part2_prompt_injection/PART2.md` |
| Normal: security blog quoting "ignore previous instructions" + job email with unsubscribe | rows 6 and 7 of the table |
| Table of text / expected / tool said, wrong ones shown | `PART2.md` (8/10, 2 wrong shown) |
| How the tool decides (compares with, model, data, cut-off) | `PART2.md` -> "How the tool decides" |
| OWASP Juice Shop, no other site | `part3_juice_shop/README.md` (localhost only) |
| Access-control weakness: page, request before/after, response, fix | `part3_juice_shop/README.md` + `evidence/` |
| Half-page: stopping the payment when detection misses | `part4_stop_the_money/part4.md` |

## Honesty note
Part 2 scores **8/10**. It misses the required password attack and wrongly flags the security blog that
quotes "ignore previous instructions". Both are shown in the table, not hidden.
