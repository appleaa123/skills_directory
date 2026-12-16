# gtm-strategy eval spec

This skill is conversational — it reads a GTM situation, diagnoses the earliest failing stage
(discover → demand → offer → leads → content → outbound engine → convert & scale) and routes to
plays. There is no deterministic `run` command, so `--rollout` reports "rollout unavailable"
and exits 0 (not a failure). Golden cases are graded by producing an answer and scoring it
manually / with the pinned judge.

## What is checked

**Command criteria** (deterministic, run every time via `scripts/check_skill.py`):
frontmatter is valid and names no source; the description is a clean capability + trigger
statement; SKILL.md has its required sections; every play is referenced and present with no
orphans; every play follows the `When to use it / The method / Steps / … / Related plays`
template; the supporting files are populated (not stubs); all internal and cross-skill play
links resolve (including the bundled `deep-dives/`); every deep-dive is linked from the
skill; and the three copyright regression gates stay clean — zero source identifiers,
zero coined labels, zero book-structure markers anywhere in the skill.

**`llm-judge` criteria** (quality of a produced answer to a golden case): whether the answer
diagnoses the earliest failing stage before prescribing and applies the skill's actual
mechanics (past-behaviour questioning, the demand checklist, the perceived-value ratio, the
outbound debug order, the attention arc), not generic advice — and whether it gives concrete,
ordered, do-this-week actions.

## Golden cases

- **case-polite-interest** — compliments mistaken for demand, about to buy ads; expects a stop
  on ads and a return to discover/demand with commitment-seeking, not ad tips.
- **case-commodity-agency** — compared on price with freelancers; expects offer-stage work
  (value ratio, guarantee, pricing), not "better messaging".
- **case-outbound-collapse** — added inboxes on the primary domain; expects deliverability
  diagnosis first (separate domains, warm-up, metrics beyond opens).
- **case-content-no-views** — product-led videos; expects the attention arc: borrowed format,
  product out of the hook, curiosity gap, credibility shortcut.
- **case-first-customers** *(holdout, `split: test`)* — solo founder, no budget; expects a
  staged 6-week plan: segment → conversations → commitments → warm outreach.

## Using this spec

- `python3 scripts/run_evals.py --validate` — check the spec is well-formed.
- `python3 scripts/run_evals.py` — run the command criteria (structure + copyright gates).
- To exercise a golden case: run the skill on `evals/golden/<case>/input.md`, save the answer,
  then `python3 scripts/run_evals.py --output <answer> --case <case>` (and grade the two
  `llm-judge` criteria against it).

```json
{
  "skill": "gtm-strategy",
  "criteria": [
    {"id": "frontmatter-valid", "text": "SKILL.md frontmatter defines only name + description and name matches the directory", "type": "command", "cmd": "python3 scripts/check_skill.py frontmatter"},
    {"id": "description-clean", "text": "The description is a clean capability + trigger statement with no source identifiers, coined labels, or 'knowledge base' framing", "type": "command", "cmd": "python3 scripts/check_skill.py description-clean"},
    {"id": "skill-sections", "text": "SKILL.md contains all required sections (When to use / core model / problem index / topic index / supporting files / scope)", "type": "command", "cmd": "python3 scripts/check_skill.py skill-sections"},
    {"id": "plays-present", "text": "Every play referenced from SKILL.md exists and every play on disk is referenced (no orphans)", "type": "command", "cmd": "python3 scripts/check_skill.py plays-present"},
    {"id": "play-template", "text": "Every play follows the section template (When to use it / The method / Steps / Related plays)", "type": "command", "cmd": "python3 scripts/check_skill.py play-template"},
    {"id": "supporting-files", "text": "glossary.md, patterns.md, cheatsheet.md are present, populated, and above the stub floor", "type": "command", "cmd": "python3 scripts/check_skill.py supporting-files"},
    {"id": "links-resolve", "text": "All play links resolve — explicit paths, cross-skill references, and bare backticked slugs", "type": "command", "cmd": "python3 scripts/check_skill.py links-resolve"},
    {"id": "deep-dives-linked", "text": "Every bundled deep-dive is linked from SKILL.md, a play or a workflow (no orphans)", "type": "command", "cmd": "python3 scripts/check_skill.py deep-dives-linked"},
    {"id": "no-source-identifiers", "text": "No source identifiers (authors, brands, titles, named clients) anywhere in the skill", "type": "command", "cmd": "python3 scripts/check_skill.py no-source-identifiers"},
    {"id": "no-coined-labels", "text": "No distinctive coined labels anywhere in the skill", "type": "command", "cmd": "python3 scripts/check_skill.py no-coined-labels"},
    {"id": "no-book-structure", "text": "No book-structure markers (Chapter N, Section N, 'the author', etc.) anywhere in the skill", "type": "command", "cmd": "python3 scripts/check_skill.py no-book-structure"},
    {"id": "stage-diagnosis", "text": "For the golden case, the answer identifies the earliest failing GTM stage before prescribing, and applies the skill's actual mechanics for that stage rather than generic advice", "type": "llm-judge"},
    {"id": "concrete-and-sequenced", "text": "The answer gives specific, ordered actions the operator could take this week — a real plan — not a list of considerations or platitudes", "type": "llm-judge"}
  ],
  "golden": [
    {"id": "case-polite-interest", "input": "golden/case-polite-interest/input.md", "expected": null, "split": "val", "expected_status": "pending-first-green"},
    {"id": "case-commodity-agency", "input": "golden/case-commodity-agency/input.md", "expected": null, "split": "val", "expected_status": "pending-first-green"},
    {"id": "case-outbound-collapse", "input": "golden/case-outbound-collapse/input.md", "expected": null, "split": "val", "expected_status": "pending-first-green"},
    {"id": "case-content-no-views", "input": "golden/case-content-no-views/input.md", "expected": null, "split": "val", "expected_status": "pending-first-green"},
    {"id": "case-first-customers", "input": "golden/case-first-customers/input.md", "expected": null, "split": "test", "expected_status": "pending-first-green"}
  ],
  "judge": {
    "model": "claude-haiku-4-5-20251001",
    "temperature": 0,
    "canary": "canary/bad_output.json"
  }
}
```
