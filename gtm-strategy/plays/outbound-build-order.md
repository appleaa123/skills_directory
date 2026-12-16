# Outbound Build Order and Campaign Math

## When to use it
You are standing up an outbound motion from nothing, or inheriting one that "kind of works," and
need to know what the system is, which pieces to build first, and whether the economics can ever
pay off. Run the math here before buying any tool.

## The method
**What the function is.** A modern outbound operator (often called a go-to-market engineer) is one
person running, through software and automation, the work that used to need a data buyer, a
list cleaner, several reps writing and sending, an ops admin and a manager. The job is systems,
not sending. Most of the hours go to finding and qualifying the right accounts; copywriting is a
small slice that becomes simple when targeting is correct.

**Skill areas, in order of where time goes:**
1. Data work — sourcing, scraping, qualifying, enriching, verifying.
2. Campaign strategy — offer, segmentation, angles.
3. Technical setup — domains, inboxes, sequencing software, DNS, warm-up.
4. Automation and AI workflows.
5. Analytics — reading a small set of metrics and knowing which to fix first.
6. Sales handoff — reply routing, response speed, CRM hygiene.

**Build order (each stage feeds the next):**
1. Campaign math → 2. Account research and ICP → 3. Offer → 4. List and data →
5. Sending infrastructure → 6. Message system → 7. Daily operations → 8. AI layer →
9. Reply handling and speed to lead.

**The master number: contacts per interested lead.** How many people must be reached to produce
one positive reply? Every other metric is a component of it:
- Reply rate mostly reflects deliverability.
- Positive-reply rate mostly reflects the offer.
- Contacts per interested lead reflects the whole machine.

| Contacts per interested lead | Reading |
|---|---|
| under ~50 | Exceptional offer; rare |
| ~250–500 | Healthy, well-run campaign |
| up to ~1,000 | Workable; improve the offer first |
| several thousand+ | Broken; usually offer or targeting, rarely copy |

Enterprise targets typically cost about three times as many contacts per lead as SMB: bigger
deals, stricter mail filtering, more people in the decision. Very large companies (tens of
thousands of staff) as the *minimum* target are often a poor fit for cold email at all.

**Funnel arithmetic (generic template):**

| Stage | Assumption | Formula |
|---|---|---|
| Sends | daily volume × working days | S |
| Positive replies | 1 per N contacts | S ÷ N |
| Meetings booked | ~20–30% of positives | × book rate |
| Held and qualified | ~70% show × ~80% fit | × show × fit |
| Closed | ~15–25% close | × close rate |

Multiply closed deals by average deal value and divide infrastructure plus labour cost by
closed deals: that is your cost per acquisition *before* you send anything. Improving N from
1,000 to ~330 roughly triples every downstream line.

## Steps
1. Write down average deal value, gross margin and the most you will pay to acquire a customer.
2. Pick a conservative contacts-per-lead assumption (start at ~1,000; enterprise ~2,500).
3. Fill in the funnel template with your planned daily volume; compute monthly deals and CAC.
4. If CAC exceeds what a customer is worth, fix the offer or segment on paper before building.
5. Size the addressable contact pool (see `account-research`) and confirm it can feed the
   volume for at least a quarter.
6. Build stages 2–9 in order; do not skip ahead to copy or tooling.
7. After launch, replace each assumption with your measured rate weekly.

## Example
Fernhill Logistics Software sells a $9,000/year routing tool to regional haulers. Plan: 4,000
sends/day for 21 days = 84,000. At 1 lead per 900 contacts → ~93 positives → 23 meetings →
13 held and qualified → 3 deals ($27,000 first-year). Monthly cost ~$2,400, so CAC ≈ $800.
After an offer change pushes the ratio to 1:350, the same volume yields ~8 deals.

## Pitfalls
- Buying tools before knowing the ratio — every purchase is then a guess on a guess.
- Spending the first months polishing copy, the smallest lever.
- Judging a campaign on open rate or raw reply rate instead of interested leads.
- Planning enterprise volume with SMB ratios and running out of market.

## Metrics & targets
- Contacts per interested lead: target under ~500; investigate anything above ~1,000.
- Meetings per positive reply ~20–30%; show rate ~70%; close ~20%.
- CAC versus customer lifetime profit: aim for at least a 3:1 return.

## Related plays
`account-research`, `list-and-data`, `sending-infrastructure`, `campaign-operations`,
`irresistible-offer`, `gtm-engineer-90-day`
