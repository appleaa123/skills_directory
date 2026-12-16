# List Building and Data Engineering

## When to use it
Whenever you need a contact list for outbound — new market, new segment, or refreshing an old
one. List quality decides most campaigns before a message is written: an average email to an
excellent list will outperform an excellent email to an average list.

## The method
**Three source types.**

| Source | Best for | Notes |
|---|---|---|
| Directories and map/local listings | Local trades, niche verticals | Many local firms have no professional-network presence, so databases miss them |
| B2B account databases | Broad B2B | Roughly 40% of exported rows will be unusable |
| Lookalike data | Scaling a winning segment | Seed with best customers |

Niche directories are the real edge: association member lists, licensing and certification
registries, government filings, award lists. If you assemble a list yourself, its contacts have
seen fewer cold pitches. Try software first, then list brokers (test a sample from each), then
manual collection from communities.

**Scraping local listings:** query by postal code, not city — each small query returns results
instead of being truncated. Enrich each record from the listing and the company website.

**Order of operations (most money is saved here):**
pull accounts → check company fit → look up people → validate emails → send.
Never enrich before qualifying; databases are wrong often (wrong industry, wrong model, closed).

**Qualification pass.** Have an agent read each company's website, then a cheap classification
model judges it against your criteria. Drop anything below ~80% match. Typical fit: raw export
50–60% → after the pass 90–95%. Prompt rules:
- Define what the ICP is *not* as sharply as what it is, or the model approves marginal rows.
- Require a written reason per verdict; read reasons in bulk to find definition errors.
- Forbid invention: return "none" when no signal exists, and "no data" when a page won't load.
- Calibrate on ~50 rows first: 10 clear yes, 10 clear no, 30 uncertain; compare to your judgment.
- Cheapest model first to cut obvious misses; a stronger model only scores survivors.

| Symptom | Likely cause |
|---|---|
| Keeps rows you'd drop | Disqualifiers vague |
| Drops rows you'd keep | One criterion too narrow — read ~20 rejection reasons |
| Generic reasons | Not reading deeply; require citing a specific page |
| Scores bunch at one value | Bands not differentiated |

**Enrichment waterfall.** No single provider has everyone. Chain contact-finding providers
cheapest first; each pass only runs on rows the previous one missed; the last also verifies. A
waterfall typically finds 20–30% more contacts than any one provider. Then run an email-
verification service; optionally a catch-all tester instead of discarding catch-alls.

**Generic and personal addresses.** Conventional advice says skip info@/hello@ and free-mail
addresses. On local lists these are often half or more of findable contacts, and scraped public
addresses can outperform paid data. Run them safely:
- An isolated sending workspace, so a bad list cannot damage the reputation of your main sending setup.
- Inboxes on the provider that handles free-mail recipients best.
- No first-name variable — these addresses carry no name.

**Re-enrichment.** 30–50% of a six-month-old list has changed jobs or details. Re-run old lists
through the waterfall, verify, remove anyone booked or opted out, and send a new angle.
Re-contacting non-responders after 3–6 months catches people whose circumstances changed.

**Running scrapers safely.**
- Respect site terms and robots rules; rate-limit and back off on errors.
- Collect only business contact data you have a legitimate reason to use; honour opt-outs
  permanently via a suppression list shared across all tools.
- Store raw scrapes separately from cleaned lists; keep source and date per row.
- Check local law (e.g. consent rules for certain countries) before mailing a region.

## Steps
1. Choose source type per segment; list 3–5 niche directories nobody buys.
2. Pull accounts only (no contacts yet); dedupe against CRM and suppression lists.
3. Write the qualification prompt with explicit exclusions; calibrate on 50 rows; run.
4. Find contacts for qualified accounts via a 2–3 provider waterfall.
5. Verify every address; drop invalids; decide on catch-alls.
6. Tag each row with fit tier, signals, source and date; load into the sequencer.
7. Monthly: build next month's list and re-enrich lists older than six months.

## Example
A commercial-cleaning software vendor scraped 41,000 janitorial firms from map listings by postal
code. A qualification pass cut it to 27,500; a three-provider waterfall found contacts for
19,800 (versus 15,600 from its best single provider). Free-mail addresses went to a separate,
isolated sending pool with no name merge field.

## Pitfalls
- Enriching 50,000 raw rows before qualifying — paying for contacts who can never buy.
- A frontier model on every raw row when a cheap one would sort most of them.
- Filtering to company-domain emails only on local lists, deleting half the market.
- Letting a model "find a signal" without permission to say none.

## Metrics & targets
- ICP fit after qualification: 90%+.
- Bounce rate: under ~3%.
- Waterfall lift vs single provider: ~20–30%.
- Lists replenished monthly; nothing older than ~6 months sent without re-enrichment.

## Related plays
`account-research`, `sending-infrastructure`, `ai-in-gtm`, `campaign-operations`,
`customer-acquisition/plays/cold-outreach`
