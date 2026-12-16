# gtm-strategy

An agent skill for end-to-end go-to-market work: from the first customer conversation to a
scaled, engineered acquisition system.

It diagnoses which GTM stage is failing, then routes to the right play:

| Stage | Plays |
|---|---|
| Discover | `customer-conversations`, `finding-conversations`, `commitment-and-advancement`, `discovery-process` |
| Demand | `buyer-demand-map`, `demand-hypothesis`, `demand-led-sales-call`, `debug-demand` |
| Offer | `hungry-market-selection`, `irresistible-offer`, `pricing-power`, `offer-enhancers`, `guarantees-and-risk-reversal` |
| Leads | `lead-engagement`, `warm-outreach-launch`, `paid-ads-basics`, `lead-multipliers`, `growth-roadmap` |
| Content | `content-engine`, `attention-storytelling` |
| Outbound engine | `outbound-build-order`, `account-research`, `list-and-data`, `sending-infrastructure`, `cold-message-system`, `campaign-operations`, `ai-in-gtm` |
| Convert & scale | `speed-to-lead`, `objection-handling`, `closing-and-pipeline`, `first-sales-hire`, `win-replication-loop`, `bottom-up-market-expansion`, `gtm-engineer-90-day` |

Plus three cross-stage workflows in `workflows/`, `glossary.md`, `patterns.md` and
`cheatsheet.md` for quick reference, 41 detailed plays in `deep-dives/` (offer, lead
generation, and post-sale monetization), and fill-in document templates in `templates/`.
The folder is self-contained: copy it on its own and every link still works.

## Install

Copy or symlink this folder into your agent's skills directory, for example:

```bash
cp -r gtm-strategy ~/.claude/skills/
```

Then ask about a go-to-market situation ("we have signups but nobody pays", "set up cold
outbound for us", "why did our reply rate collapse?").

## Refreshing the deep-dives

`deep-dives/offer/`, `deep-dives/acquisition/` and `deep-dives/monetization/` are bundled
copies of the `offer-design`, `customer-acquisition` and `offer-monetization` plays from the
same repository. Links between them are rewritten
to local paths, and the copies pass this skill's stricter source-hygiene gate. If those
skills change, re-copy the plays, re-apply the link rewrite, and run
`python3 scripts/check_skill.py all` until it passes.

## Evals

```bash
cd gtm-strategy
python3 scripts/run_evals.py --validate   # spec is well-formed
python3 scripts/run_evals.py              # structure + copyright gates
```

See `evals/README.md` for the golden cases.

## Methodology

A synthesis of widely used go-to-market practice — customer discovery, demand validation,
offer design, lead generation, short-form content, outbound engineering and revenue
operations — rewritten as an operating playbook. All examples are illustrative; names and
figures in them are invented.

## License

MIT — see `LICENSE` in this folder.
