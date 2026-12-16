# Campaign Operations

## When to use it
Every day once a campaign is live. Operations is the actual job: running settings correctly,
reading a few metrics, diagnosing in the right order, and pushing volume into what works.

## The method
**Campaign settings**

| Setting | Value | Reason |
|---|---|---|
| Open tracking | Disabled | Tracking pixels damage inbox placement, and open data is unreliable |
| Format | Plain text | No HTML, images, attachments |
| Unsubscribe | Written opt-out line, not a link | e.g. "reply with the word *pickle* and I'll stop" — spin the word |
| Auto-replies | Count them | Out-of-office replies reveal new contacts and return dates |
| Days | Weekdays | |
| Start time | Randomized, never on the hour | Most senders fire at exactly 9:00 |
| Follow-ups | One, 2–3 days later, same thread | |

A written keyword opt-out helps because filters read a wall of "no thanks"/"unsubscribe"
replies as negative; an odd keyword reads as conversation.

**Why only one follow-up (at volume).** Most positive replies come from the first email; later
steps spend a large share of volume for a small share of results. Put that volume into fresh
contacts. Exception: small markets, where longer, multi-channel sequences (email, call, social
message, voicemail) make sense because you can't afford new names. Use non-response on one
channel as the reason to try another ("following up on my note").

**Four metrics**

| Metric | Healthy | Diagnoses |
|---|---|---|
| Reply rate | over ~1% | Whether mail is landing |
| Positive-reply rate | trending up | Offer and message |
| Bounce rate | under ~3% | List quality |
| Contacts per interested lead | under ~500 | The whole machine |

Reply rate under ~0.5% is a placement problem, not a copy problem. A sudden drop (e.g. 2.5% →
0.4%) means something broke — run a placement test before touching the script.

**Diagnosis order — always:**
1. Deliverability (placement, bounces, burned inboxes)
2. List (fit, verification, freshness)
3. Offer (is the up-front value strong enough?)
4. Copy
Most people start at the bottom. Copy is rarely the cause.

**Testing rules.**
- Test the offer before the wording; offers move results far more.
- Run 7–8 angles, find the winner, then scale it rather than chasing small copy gains.
- ~500 sends per variant minimum; ~2,000 when the list allows.
- One change at a time.
- Put 10–20% of effort into a new tool, channel or technique to keep discovering.

**Per-variant review.** In a campaign that's working, check each variant separately. Often one of four
produces nearly all leads. Kill the rest and shift volume to the winner — a near-free doubling.

**Re-cycling the list.** After a full pass, wait 3–6 months and contact non-responders again with a
new angle; timing and circumstances change.

## Steps
1. Apply the settings table to every campaign; verify in the sequencer.
2. Daily: read reply, positive-reply and bounce rates per campaign; route replies within minutes.
3. Weekly: placement tests; per-inbox bounce and reply trends.
4. When numbers fall, walk the diagnosis order top to bottom and stop at the first failure.
5. Monthly checklist:
   - Benchmark contacts per lead per campaign.
   - Bounce above ~3% → audit list, then inboxes.
   - Audit every variant; cut losers.
   - Placement-test every account; replace (never revive) decayed ones.
   - Rotate copy older than ~4–6 weeks.
   - Build next month's list.

## Example
Tidemark Payroll's campaign slid from 1.8% to 0.6% replies. The team was about to rewrite copy;
instead a placement test showed two domains landing in spam. Swapping reserves restored 1.7%.
A per-variant review then showed variant C producing 70% of leads; volume moved there and monthly
interested leads rose from 38 to 61.

## Pitfalls
- Rewriting copy first.
- Long 6–8 step sequences on large markets, starving fresh contacts.
- Changing offer, list and copy at once — nothing learned.
- Forgetting to audit variants in campaigns that "look fine."
- Running out of list because nobody built next month's.

## Metrics & targets
- Reply rate >1%, bounce <3%, contacts per lead <500.
- Speed: replies acknowledged within 5 minutes during working hours.
- Copy age <6 weeks.

## Related plays
`sending-infrastructure`, `cold-message-system`, `list-and-data`, `speed-to-lead`,
`debug-demand`, `customer-acquisition/plays/scale-a-channel`
