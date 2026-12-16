# Full System Run and the 90-Day Operator Path

## When to use it
You want to see the whole outbound system applied once end to end, or you (or a hire) are
learning to run it and need a 90-day plan that ends in a working campaign and a portfolio.

## The method
**The full system, run once**

| Stage | What gets built | Play |
|---|---|---|
| Research | ICP narrowed to one tight vertical | `account-research` |
| Data | Every account in that vertical mapped from local listings and directories | `list-and-data` |
| Enrichment | Each account enriched across 15–20 custom data points | `list-and-data` |
| Scoring | Fit + intent score per account | `account-research` |
| Sending | Email and calling against the same scored list | `sending-infrastructure`, `speed-to-lead` |
| RevOps | Replies routed in seconds; response SLA enforced | `speed-to-lead` |

Intent signals should be scrapable (e.g. outsourcing work, hiring, complaints in reviews, recent
portfolio activity, ad spend, new software adoption). Accounts with two signals get worked before
accounts with none — that ordering is the point of scoring. The scored account database is a
lasting asset: next quarter starts from it, not from zero.

**Principle of the 90 days:** you learn by shipping a campaign, not finishing a course. Stay
small at first — the aim is understanding each part, not volume.

**Month one: groundwork and a first small build**

| Week | Work on | Deliverable |
|---|---|---|
| 1 | Campaign math; research one market end to end | One-page ICP and market-size brief |
| 2 | Data tool basics; qualification pass | ~1,000 companies scored vs ICP |
| 3 | Sending setup | A few domains with a handful of inboxes each, warming |
| 4 | Waterfall enrichment; messaging | Verified list + 4 variants |

**Month two: launch and run it**

| Week | Work on | Deliverable |
|---|---|---|
| 5 | Go live at a low daily cap per inbox, ramping slowly | Campaign running |
| 6 | Four metrics read daily | First contacts-per-lead reading |
| 7 | Handling responses | Automated reply routing, or a human rule to answer within minutes |
| 8 | Per-variant review | Weak variants paused, sends shifted to the best |

**Month three: automation and evidence**

| Week | Work on | Deliverable |
|---|---|---|
| 9 | Research prompt chain | Reusable research for the next market |
| 10 | Message generator | Prompt/skill file producing variants |
| 11 | Signals | Scored signal layer on the list |
| 12 | Case study | Results, evidence, failures and the fixes you would make next time |

**Portfolio projects that show range**
- A scraper + qualification pipeline turning a public source into a scored list (sourcing and
  judgment at volume).
- A reply-routing workflow classifying responses into a CRM (you know where revenue leaks).
- A monitor that alerts when a chosen trigger event appears in a market (you can build things
  that run unattended).

Then build one unsolicited: choose a company you'd like to work for, build the list or workflow
you would use there, and send the result to their growth lead with a sentence estimating its
impact at their scale. Share
builds publicly; the audience is the people who hire for the role. In interviews, talk outcomes —
meetings per rep, pipeline created, hours removed — and ask what their current SDR team costs and
produces.

**Career progression:** SDR/RevOps (learn what creates pipeline) → first systems (SQL, an
automation platform, one pipeline) → junior operator → senior → reporting into growth and owning
plays → variable pay tied to pipeline → consulting priced on annual output → a client book.
Joining an agency early exposes you to many offers quickly. Your reusable library of pipelines,
scoring models and routing flows compounds: later builds are assembly, not construction.

## Steps
1. Pick one market you can access and write the week-1 brief.
2. Block the 12 weeks on a calendar with each week's output as the deliverable.
3. Buy domains in week 1 so warm-up finishes by week 5.
4. Track every metric from day one in a single sheet — it becomes the write-up.
5. In week 12, publish the case study and send one unsolicited build.

## Example
A former SDR, Priya, chose independent veterinary clinics: 12,400 accounts from listings,
qualified to 8,900, 3 domains and 9 inboxes. Week 6 showed 1 lead per 640 contacts; a variant
audit in week 8 moved it to 1:410. Her week-12 write-up plus an unsolicited scored list for a
pet-insurance startup landed her a role.

## Pitfalls
- Spending the first month on copywriting courses.
- Scaling volume before a contacts-per-lead reading exists.
- Building signals before full-market coverage.
- A portfolio of screenshots with no numbers.

## Metrics & targets
- By day 60: one live campaign with a measured contacts-per-lead ratio.
- By day 90: three portfolio projects and a numeric write-up.

## Related plays
`outbound-build-order`, `account-research`, `list-and-data`, `sending-infrastructure`,
`campaign-operations`, `ai-in-gtm`, `speed-to-lead`
