# What I wrote and what AI tools helped with

I used an AI assistant (Claude) while putting this together. I can explain every line of what is here;
below is an honest split.

## Me
- Surgical-Guard (Part 2) is my own project — the detection pipeline, rules, action guard, training and
  evaluation are mine from earlier work.
- The choices in each part: which access-control weakness to show in Juice Shop, the two accounts and
  the before/after idea, the shape of the test log for Part 1 (the exactly-10 case and the spray-then-
  succeed case), and the argument in Part 4.
- Running everything on my own laptop and checking the output.

## AI helped with
- **Part 1:** drafting `find_failed_logins.py` and its tests from my description, and wording the
  30-minute plan. I chose the two detection rules and the test cases.
- **Part 2:** writing `eval/part2-ten-texts.mjs`, which runs my existing detector on the 10 texts and
  writes the table. The detector itself is unchanged. I picked the 8 texts that the brief left open.
- **Part 3:** the `localhost-only.cjs` binding helper, the curl steps that prove the IDOR, and the
  write-up with the suggested fix. I verified the fix idea against Juice Shop's own code.
- **Part 4:** tightening the wording. The points are my own understanding from the project.

## How to verify
- Part 1: `python -m unittest` in `part1-login-script/`.
- Part 2: `npm run part2` in the surgical-guard folder.
- Part 3: follow `part3-juice-shop/README.md` on a local Juice Shop; the evidence files are included.
