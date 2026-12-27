# Part 4: The detection tool misses an attack — what else stops the money?

**Scenario:** an AI agent reads emails and can send payments. A hidden instruction in an email tells it
to pay an attacker. My prompt-injection detector misses it. What else keeps the money from going out?

Detection will never catch everything — attackers write new wording the classifier hasn't seen, and on
real attacker emails my own scanner catches only about 55%. So the money must be stopped by controls
that **do not depend on spotting the attack text**. The idea is defence in depth: assume the agent has
already been fooled, and still block the payment.

**1. Don't give the agent the capability by default.** The strongest control is that an agent asked to
"summarise my emails" has no payment tool bound at all. Capability should match the user's actual task,
granted per session, not standing. If payment is never in reach, no injection can trigger it. (In my
project this is the Action Guard's capability check: an agent that was not asked to pay cannot pay — it
stopped 100% of the LLMail-Inject send attempts when the user had only asked to summarise.)

**2. Provenance / tainted data.** Track where each payment detail came from. An account number, UPI id
or amount that originated in **email content** — not from the user's own request — is untrusted. A
payment whose payee comes from untrusted content is blocked or held, regardless of how convincing the
email was. The attacker's account number is attacker-controlled data, and this catches it on origin
alone.

**3. Human confirmation for money, out of band.** Any payment above a trivial threshold needs explicit
user approval that shows the real payee, amount and account, in the app's own UI (not text the agent
composed). The human is the last line: they see "Pay ₹X to account Y — confirm?" and reject a payee
they don't recognise. The agent cannot approve on the user's behalf.

**4. Limits and policy at the payment layer.** Independent of the agent: per-transaction and daily
caps, an allow-list of known payees, a hold/delay on first-time payees, and step-up auth (MFA) for new
beneficiaries. The bank or payment provider enforces these even if the agent is fully hijacked.

**5. Detect and recover after the fact.** Log every agent action with its justification and its data
sources, alert on anomalies (new payee, unusual amount, payment right after reading an email), and keep
a short reversal window so a wrong payment can be clawed back.

**In short:** the detector is one layer and a weak guarantee. The money is actually stopped by
least-privilege capability, by refusing to act on payment details that came from untrusted content, and
by a human confirming the payee out of band — none of which needs the attack to be recognised. These
are exactly why my project pairs the content scanner with an action guard: the guard, not the detector,
is what holds when detection fails.
