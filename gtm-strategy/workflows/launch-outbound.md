# Workflow — Launch Cold Outbound From Nothing

For a team that has a validated offer (stages 1–3 pass) and wants outbound as a predictable
channel. Build in this order; when results drop, debug in the reverse-dependency order
deliverability → list → offer → copy.

## 1. Do the math first (day 1)
Work back from the meetings you need: meetings ÷ meeting-per-reply rate ÷ reply rate = contacts
per month; contacts ÷ safe sends per inbox per day ÷ sending days = inboxes needed.
→ `outbound-build-order`

## 2. Stand up sending infrastructure (week 1–3)
Secondary domains, authenticated (SPF, DKIM, DMARC), a few inboxes per domain, warm-up running
for 2–3 weeks before any campaign. Never send cold from the primary domain. →
`sending-infrastructure`

## 3. Research and build the list (week 1–3, in parallel)
Define fit tiers and the buying signals that mean "now" (hiring, funding, new tools, public
complaints). Source, enrich, verify; remove role and risky addresses. → `account-research`,
`list-and-data`

## 4. Engineer the offer for cold (week 2)
A cold reader needs a low-risk first step: a free audit, a teardown, a pilot with a guarantee.
→ `guarantees-and-risk-reversal`, `irresistible-offer`

## 5. Write the message system (week 2–3)
Pick 2–3 angles, write short plain emails with one soft call to action, build variation so no
two sends are identical, and personalize on a real signal. → `cold-message-system`, `ai-in-gtm`

## 6. Launch small, read, adjust (week 3–6)
Send weekdays only, a few hundred contacts per angle, and judge on replies and meetings, not
opens. Kill angles that lose, scale those that win. → `campaign-operations`

## 7. Make every reply count (ongoing)
Route positive replies within minutes, confirm meetings with a pre-call sequence, and log
outcomes back to the list. → `speed-to-lead`

## Exit test
Two consecutive weeks where volume, reply rate and meeting rate land within your math.
