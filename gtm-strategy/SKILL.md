---
name: gtm-strategy
description: "End-to-end go-to-market playbook from first customer conversation to a scaled acquisition engine. Use when you're validating a new product or market, can't tell if demand is real, need an offer people buy without haggling, want a reliable flow of leads, are setting up cold outbound (data, sending infrastructure, messaging, campaign ops), need attention-grabbing content, or growth has stalled and you don't know which stage is broken. Diagnoses the GTM stage first, then routes to discovery, demand validation, offer design, lead generation, content, outbound engineering, or conversion plays."
---

<!-- argument-hint: a GTM situation, or a stage like discovery / demand / offer / leads / content / outbound / speed-to-lead -->

# Go-to-Market Strategy

An operating playbook that takes a product from "is anyone actually going to buy this?" to a
repeatable machine that finds, engages and converts buyers. It works in **stages**, and the
most common GTM failure is working on a later stage while an earlier one is still broken —
polishing cold-email copy for an offer nobody urgently wants, or buying ads before you can
describe the buyer's project in their own words.

## When to use this

- You have an idea or early product and need to learn whether real buyers exist
- Prospects are polite and encouraging but nobody commits, pays, or follows up
- You have some customers but can't explain why *those* people bought
- Your offer gets compared on price, or conversion is weak even with traffic
- Lead flow is low or lumpy, or you don't know which channel to start with
- You're setting up (or fixing) cold outbound: lists, domains, copy, campaigns
- You need content or ads that people actually stop and watch
- Growth stalled and you can't tell whether the problem is demand, offer, leads, or execution

## The core model

**1. Stages run in order; diagnose before prescribing.** Discover → Demand → Offer → Leads →
Content → Outbound engine → Convert & scale. Find the earliest stage that is failing and work
there. A later-stage fix cannot rescue an earlier-stage failure.

| # | Stage | Question it answers | Exit signal |
|---|---|---|---|
| 1 | Discover | What is the buyer's real problem, in their words? | You can predict what the next interviewee will say |
| 2 | Demand | Is there an active, unavoidable project you fit? | Buyers give a **strong yes** — commit time, money or reputation |
| 3 | Offer | Why would they buy *this*, now, at this price? | Buyers say yes without haggling; price no longer the objection |
| 4 | Leads | How do enough of the right people hear about it? | A predictable number of engaged leads per week |
| 5 | Content | How do we earn attention at scale? | Content that is watched to the end and produces inbound |
| 6 | Outbound engine | How do we reach buyers on purpose, systematically? | Campaigns with known reply and meeting rates you can scale |
| 7 | Convert & scale | Do leads become customers fast, and do wins repeat? | Fast response, low no-shows, wins that replicate |

**2. Ask about the past, never pitch the future (Discover).** People lie to be nice. Ask about
their life, specific past behaviour and what they already spend — not whether they like your
idea. Compliments are noise; commitments are signal. → `plays/customer-conversations.md`,
`plays/finding-conversations.md`, `plays/commitment-and-advancement.md`, `plays/discovery-process.md`

**3. Demand is the buyer's project, not your product (Demand).** Buyers act when they have a
project they must get done, it's unavoidable, they're actively looking, and current options
fall short — **the demand checklist**. Sell into that project; don't push supply at people who
don't have it. → `plays/buyer-demand-map.md`, `plays/demand-hypothesis.md`,
`plays/demand-led-sales-call.md`, `plays/debug-demand.md`

**4. Market beats offer beats copy (Offer).** Pick a hungry market first, then raise
perceived value: value ≈ (desired outcome × believed odds of success) ÷ (time to result × effort required).
Add scarcity, urgency, bonuses and a guarantee instead of discounting.
→ `plays/hungry-market-selection.md`, `plays/irresistible-offer.md`, `plays/pricing-power.md`,
`plays/offer-enhancers.md`, `plays/guarantees-and-risk-reversal.md`

**5. Four channels, one at a time, at fixed daily volume (Leads).** Warm or cold audience ×
one-to-one or one-to-many. Start with the cheapest channel you can do today, commit to a daily
volume, then scale → improve → expand. Get others (customers, staff, agencies, partners) to
bring leads once a channel works. → `plays/lead-engagement.md`, `plays/warm-outreach-launch.md`,
`plays/paid-ads-basics.md`, `plays/lead-multipliers.md`, `plays/growth-roadmap.md`

**6. Earn attention with a familiar shape and a broken prediction (Content).** Borrow a format
people already love, open a question in the first two seconds, show credibility instantly,
and keep the product out of the hook. → `plays/content-engine.md`, `plays/attention-storytelling.md`

**7. Outbound is an engineered system (Outbound engine).** Build in order: research → data →
sending infrastructure → messaging → campaign operations → AI layer. When results drop,
debug in the same order: deliverability → list → offer → copy.
→ `plays/outbound-build-order.md`, `plays/account-research.md`, `plays/list-and-data.md`,
`plays/sending-infrastructure.md`, `plays/cold-message-system.md`, `plays/campaign-operations.md`,
`plays/ai-in-gtm.md`

**8. Speed and repetition convert (Convert & scale).** Respond in minutes, warm leads up
before the call, then turn every win into a story that finds the next buyer with the same
project. → `plays/speed-to-lead.md`, `plays/win-replication-loop.md`,
`plays/bottom-up-market-expansion.md`, `plays/gtm-engineer-90-day.md`

## Output standards

Two standards apply across every stage, whatever play is running:

- **Questions put to customers** (interview guides, survey items, discovery-call scripts,
  qualification questions) follow the three question rules in `customer-conversations`:
  about their life, about specific past behaviour, you talk less. Never hooks, never pitches.
- **Audience-facing attention content** (short video scripts, social posts, ad creative, lead
  magnet intros, webinar openers) is checked against the attention arc in
  `attention-storytelling`. Do **not** apply it to cold emails (they follow
  `cold-message-system`: short, plain, specific), interview questions, or internal documents.

## Build sequence

Narrow segment → conversations → demand hypothesis → strong yes from first buyers → offer →
first channel at daily volume → content / outbound engine → speed-to-lead → replicate wins →
expand to the adjacent segment.

## Problem → play index

| Situation | Start with |
|---|---|
| "Everyone says they love the idea" but nobody buys | `customer-conversations`, `commitment-and-advancement` |
| Can't get anyone to talk to us | `finding-conversations` |
| Don't know which customers to focus on | `discovery-process`, `buyer-demand-map` |
| Some sales, but can't explain why those people bought | `buyer-demand-map`, `demand-hypothesis` |
| Sales calls end in "let me think about it" | `demand-led-sales-call`, `debug-demand` |
| Lots of interest, few strong yeses | `debug-demand` |
| Nothing works no matter what we try | `hungry-market-selection`, `buyer-demand-map` |
| "You're too expensive" / compared on price | `pricing-power`, `irresistible-offer` |
| Traffic but low conversion | `irresistible-offer`, `guarantees-and-risk-reversal` |
| Deals stall with no decision | `offer-enhancers`, `guarantees-and-risk-reversal` |
| Need first customers this month, no budget | `warm-outreach-launch`, `lead-engagement` |
| Leads come in but don't engage | `lead-engagement` |
| Want to start posting / build an audience | `content-engine`, `attention-storytelling` |
| Videos or posts get no views | `attention-storytelling` |
| Ready to spend on ads | `paid-ads-basics` |
| Want others to bring us leads | `lead-multipliers` |
| Don't know which channel to scale next | `growth-roadmap` |
| Setting up cold outbound from scratch | `outbound-build-order`, `sending-infrastructure` |
| Emails land in spam / reply rate collapsed | `sending-infrastructure`, `campaign-operations` |
| Bad or thin prospect lists | `account-research`, `list-and-data` |
| Cold emails get opens but no replies | `cold-message-system`, `campaign-operations` |
| Want to use AI in prospecting | `ai-in-gtm` |
| Meetings booked but no-shows / slow follow-up | `speed-to-lead` |
| One segment works; how do we grow? | `win-replication-loop`, `bottom-up-market-expansion` |
| Hiring or becoming a GTM engineer | `gtm-engineer-90-day`, `outbound-build-order` |

## Topic index

- attention arc / hooks / borrowed formats → `attention-storytelling`, `content-engine`
- bonuses / scarcity / urgency / naming → `offer-enhancers`
- campaign math / funnel arithmetic → `outbound-build-order`, `campaign-operations`
- commitment currencies (time, reputation, money) → `commitment-and-advancement`
- customer referrals / affiliates / agencies / employees → `lead-multipliers`
- daily volume commitment / scale-improve-expand → `growth-roadmap`
- deliverability / domains / inbox warm-up → `sending-infrastructure`
- demand checklist / buyer's project → `buyer-demand-map`, `demand-hypothesis`
- enrichment / verification / scraping → `list-and-data`
- guarantees / risk reversal / front-end offer → `guarantees-and-risk-reversal`
- interview questions / compliments / fluff → `customer-conversations`
- lead magnets / calls to action → `lead-engagement`
- market selection → `hungry-market-selection`
- no-shows / pre-call sequence / routing → `speed-to-lead`
- payback / customer value vs acquisition cost → `paid-ads-basics`
- perceived-value ratio / building the offer → `irresistible-offer`
- premium pricing → `pricing-power`
- segment slicing / note-taking → `discovery-process`
- signals / triggers / ICP fit tiers → `account-research`
- strong yes vs polite interest → `debug-demand`, `commitment-and-advancement`

## Workflows

End-to-end sequences that chain plays across stages:

- `workflows/zero-to-first-customers.md` — idea → first 10 paying customers
- `workflows/launch-outbound.md` — cold outbound system from nothing to a scaled campaign
- `workflows/diagnose-stalled-growth.md` — find the broken stage when growth flattens

## Supporting files

- `glossary.md` — working definitions of every term used here
- `patterns.md` — the core methods and anti-patterns as compact, reusable plays
- `cheatsheet.md` — decision rules, thresholds, and diagnostic tells on one page
- `deep-dives/offer/` — 10 detailed offer plays (market selection, perceived value, building
  the offer, premium pricing, escaping price competition, differentiation, bonuses, scarcity
  and urgency, guarantees, naming). Open one when a play's Related plays links to it.
- `deep-dives/acquisition/` — 13 detailed lead-generation plays (defining the lead, lead
  magnets, warm and cold outreach, content, paid ads, scaling a channel, referrals,
  employees, agencies, affiliates, growth stages, a daily advertising plan)

## Scope

A general operating playbook for early- and growth-stage go-to-market: discovery, demand
validation, offers, lead generation, content, outbound systems and conversion. Deeper offer
and channel material ships inside this folder under `deep-dives/`, so the skill is complete
on its own. If they are installed, the related skills `offer-monetization` (sequencing
upsells and continuity) and `startup-gtm-skill` (founder-led sales narrative, objections and
first sales hires) go further; if not, continue without them.
Numeric guidance is a starting heuristic — validate against your own data. Cold outreach
must follow the anti-spam and privacy law where you and your recipients are.
