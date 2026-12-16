# Sending Infrastructure and Deliverability

## When to use it
Before the first cold email, when scaling volume, or when reply rates fall for no obvious reason.
Mailbox providers have tightened filtering repeatedly; if setup is wrong you land in spam and
never learn why.

## The method
Three components: **domains, inboxes, a sequencer** — plus warm-up and monitoring.

**Deliverability rules**

| Area | Rule |
|---|---|
| Primary domain | Never send cold email from it; if sending burns, company mail burns too |
| Domain volume | ~3 inboxes per domain, ~15–20 cold sends per inbox per day |
| Domain names | Readable variations of the brand; no digits, no hyphens |
| TLDs | .com first; cheaper TLDs can work at volume |
| Registrars | Spread purchases across two or three registrars |
| DNS | SPF, DKIM, DMARC on every domain; custom tracking domain if any tracking is used |
| Inboxes | Buy through a reseller that sets up DNS and loads the sequencer; often a fraction of direct cost |
| Provider mix | One consistent provider is fine; if diversifying, split evenly |
| Enterprise targets | Skew toward the provider large companies use internally (up to ~70%) |
| Generic SMTP inboxes | Avoid; they place poorly under current filtering |
| Reserve capacity | Ideally a 1:1 warming reserve; at least ~20% |
| Sequencer | Low volume: a standard per-seat tool. High volume: a dedicated-IP platform priced per inbox with a reliable API |
| Content | Plain text, no images, attachments or open-tracking pixel |

**Volume math.** Daily target ÷ per-inbox cap = inboxes; inboxes ÷ 3 = domains. E.g. 6,000/day
÷ 15 = 400 inboxes across ~134 domains. Generate name variations in bulk with an LLM and check
availability in batches.

**Warm-up protocol (two to three weeks minimum).**
- Day 1: ~5 warm-up emails per inbox; add ~1 per day until ~20.
- Warm-up should show high engagement and run in the same window as live sends.
- Cold ramp: start ~5/day per inbox, add ~1/day.
- If reply rate dips after a volume step, step back and hold.
- Ceiling: ~10–20/day per inbox on the major workspace provider (~15 is a safe middle). The
  other major provider's high-volume builds behave differently — far fewer sends per inbox and
  many more inboxes per domain; treat it as a separate design.

**Monitoring.**

| Check | Cadence |
|---|---|
| Inbox-placement test (seed test) | Weekly; monthly at minimum |
| Bounce rate per inbox | Weekly |
| Reply-rate trend per inbox/domain | Weekly |
| Unified reply inbox across all accounts | Daily |

**When an inbox gets burned** (inevitable, even with good practice):
- Placement test shows decay → remove the inbox, swap in a reserve.
- One inbox's bounces climbing → remove it before the whole domain suffers.
- Replies collapse across a domain → retire the domain; the rest keep sending.
Never try to rehabilitate a burned inbox; the hours aren't worth it. Warm reserves make the swap
take minutes instead of two dark weeks.

**Copy also decays.** The same message loses effect after roughly 4–6 weeks even with
variation; rotate angles on a schedule rather than waiting for the drop.

## Steps
1. Set the daily send target; compute inboxes, domains and reserve.
2. Buy domain variations across registrars; configure SPF/DKIM/DMARC and redirects to the main site.
3. Order inboxes through a reseller; choose provider mix by target size.
4. Connect to the sequencer; start warm-up on all inboxes including reserves.
5. After 2–3 weeks, run a placement test; ramp cold sends from ~5/day.
6. Put weekly placement, bounce and reply checks on a calendar; document the burn-swap procedure.

## Example
Brightwater Analytics wanted 3,000 sends/day to mid-market finance teams: 200 inboxes on 67
domains plus 60 warming reserves, split 60/40 toward the provider its targets used internally.
In week seven a placement test flagged four domains; they were retired and reserves swapped in
the same afternoon with no visible dip.

## Pitfalls
- Sending cold from the main domain.
- Skipping or shortening warm-up to launch faster.
- No reserves — one burn means weeks offline.
- Open tracking and HTML templates that hurt placement for a vanity metric.
- Diagnosing copy when the real problem is inbox placement.

## Metrics & targets
- Bounce under ~3% per inbox.
- Reply rate above ~1%; under ~0.5% means placement, not copy.
- Placement tests passing weekly; reserves ≥20% of active inboxes.

## Related plays
`campaign-operations`, `list-and-data`, `cold-message-system`, `outbound-build-order`
