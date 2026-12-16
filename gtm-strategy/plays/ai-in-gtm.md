# The AI Layer in Outbound

## When to use it
Once the basic outbound system runs and you want one operator to produce the output of a team —
or when someone proposes "AI personalization" as the first project. This play sets the order of
automation and the guardrails that keep it safe.

## The method
**Principle:** models gather and draft; deterministic systems with guardrails execute. The LLM
researches and writes; the data tool and the sequencer handle the actual sending. Anything a
prospect will see passes a review step first.

**Automate in this order (highest return, lowest blast radius first):**

| Priority | Workflow | Replaces |
|---|---|---|
| 1 | Company qualification (read site → classify vs ICP) | A week of a person reading websites |
| 2 | Linked research prompts (market → segments → personas → data sources → keywords) | Days of desk research |
| 3 | Message generation | Hand-writing variants |
| 4 | Reply intent classification and routing | Someone watching an inbox |
| 5 | Personalization at scale | The flashy one — do it last |

**Qualification guardrails** (see `list-and-data`): explicit exclusions, a written reason per
verdict, an explicit "none / no data" option, calibration on ~50 hand-labelled rows, a cheap
model for triage and a stronger one only for survivors.

**Research chain.** Load a context file about the company (offer, proof, customers) and run
prompts in sequence, each consuming the last one's output. A good first pass gets you most of
the way; a human edits the rest.

**Message generator.** A reusable prompt or skill file that asks four inputs:
- Segment / audience
- Headcount range
- Target titles
- One named ideal target company as the model reader
The last input forces concrete copy; then generalize. Generate ~10 variants, pick the best 4,
load them as split tests.

**Personalization — when it pays.** Most high-volume campaigns perform fine with none. Where AI
earns its place is use-case relevance per prospect (tailoring which outcome you lead with based on
their business model), applied *after* a broad campaign has revealed the winning segment — not
flattery about a recent post.

**Reply triage automation.** Pipeline: sequencer API → automation platform → intent classifier → team chat
alert → rep responds.
- Classes: interested · wants info · not now · wrong person · out of office · unsubscribe.
- Positive replies arrive in chat with the full thread, contact name, email and an enriched phone
  number.
- The agent checks the calendar and drafts a reply; the rep only edits and sends.
- Aim to alert the rep within half a minute of a reply arriving.
- Sync to the CRM automatically and round-robin across reps — no manual CRM entry.

**Guardrails checklist**
- Never let a model invent facts; instruct "return none" and spot-check citations.
- Keep humans approving anything sent to a prospect in reply threads.
- Log prompt version, model and output per row for auditing.
- Cap spend per run; test on small batches before tens of thousands of rows.
- Respect data-protection rules for any personal data sent to a model provider.
- Watch for machine tells (em dashes, over-polished phrasing) in generated copy.

## Steps
1. Build the qualification workflow first; calibrate on 50 rows; run on your next list.
2. Write a company context file; build the 5–6 step research chain; save outputs.
3. Create the message generator with the four inputs; produce 10 variants; human-pick 4.
4. Wire reply classification into team chat and the CRM; measure alert latency.
5. Only after a segment wins, add use-case-level personalization and A/B it against the plain
   version.

## Example
Quarry & Co., a two-person agency selling to vertical software for gyms, used the generator with
the ideal target set to a specific regional gym-booking app. The winning draft: "{{first_name}},
your sales team can't hand-write to 30,000 independent gyms. We read each gym's public reviews
and turn them into a tailored opener per club. Made 10 for {{company}} already, should I send them?"
Classification plus chat alerts cut median response time from 3 hours to 4 minutes.

## Pitfalls
- Starting with personalization because it demos well.
- Letting a model qualify without exclusions — it errs toward saying yes to borderline accounts.
- Running a frontier model over every raw row.
- Auto-sending AI replies without a human approving.
- Treating AI output as finished rather than a strong first draft.

## Metrics & targets
- Qualification accuracy vs hand labels: ~90%+ agreement before scaling.
- Reply-to-alert latency: under ~30 seconds.
- Personalization must beat the plain control on positive-reply rate, or drop it.

## Related plays
`list-and-data`, `account-research`, `cold-message-system`, `speed-to-lead`,
`gtm-engineer-90-day`
