# ServiceNow Agent Skills

![ServiceNow Agent Skills — 36 helpers, one skill, ask in normal words](assets/banner.png)

### ▶ [Open Muse](https://muse.ai) — then paste the one prompt in [INSTALL.md](INSTALL.md) and the skill installs and starts itself

## In simple words

ServiceNow is the software many companies use to track computers,
requests, problems and approvals.

This pack teaches your Muse to help with that work. You just ask in
normal words, English or Hinglish:

- "Check the health of our ServiceNow and tell me what is wrong."
- "CMDB health check karo, sabse badi gadbad batao."
- "Every Monday, check again and tell me only if something changed."

Muse checks, explains the result in simple words, and asks before
changing anything. It is free. Your data stays on your computer.

Behind that simple chat there are 36 specialist helpers, called
agents. Each one does one job well: checking the asset list, finding
wasted licence money, reading policy changes, preparing board
reports, watching for problems before they grow. You do not need to
know their names. Muse picks the right ones for your question.

## Why this exists

Enterprise ServiceNow tooling is sold as separate products: one for
build, one for estate health, one for CMDB governance, one for risk,
one for policy, one for intake, one for board packs, one for
sentiment. This pack covers those categories with named specialist
agents in a single skill, then adds what one-shot products cannot do:
the agents chain into each other, remember every scan, report drift
over time, and hash-chain their evidence so every number in a report
traces back to a script output.

## The 36 agents

- **Build (7):** Story Architect, Flow Builder, Catalog Architect,
  ACL and Policy Guardian, ATF Test Generator, Integration Mapper,
  Update-Set Surgeon
- **Operate (9):** Estate Twin Scanner, CMDB Sentinel, Classification
  Judge, Ownership Resolver, Change Risk Predictor, SLA Breach Predictor,
  Ticket DNA, Sentiment and Escalation Watch, Licence Leakage Hunter
- **Govern (12):** Risk Classifier, Coverage Judge, Gap Control
  Drafter, Governance Publisher, Policy Change Tracker, Policy Impact
  Analyst, Compliance Assessor, Compliance Router, Universal Intake,
  Agent Registry, Flight Recorder, Kill-Switch Operator
- **Intelligence (4):** Board Pack Verifier, Maturity Scorecard, ROI
  and Payback Planner, AI Use-Case Finder
- **Continuous (4):** Drift Watch, Release Radar, Upgrade Autopilot,
  Evidence Auditor

Full roster with missions, inputs, outputs and approval gates:
[references/agent-roster.md](references/agent-roster.md).
Machine-readable roster Muse routes with: [agents.json](agents.json).

## What actually runs today

Deterministic scripts, tested on sample data
(`python3 -m unittest discover -s tests -v`):

- `scripts/agent_router.py` — routes any request, English or
  Hinglish, to the right specialist agents
- `scripts/estate_sweep.py` — chained CMDB + catalog scan, maturity
  stage, verified board headline, drift delta, hash-chained evidence
- `scripts/cmdb_health.py` — CMDB health score, stale, duplicate and
  ownerless CIs
- `scripts/catalog_clutter.py` — duplicate, unused and stale catalog
  items with retire candidates
- `scripts/risk_treatment.py` — four-agent pipeline classifying
  control coverage as STRONG, PARTIAL or GAP
- `scripts/compliance_intake.py` — structures and routes a concern
  from email, form, portal or chat
- `scripts/policy_diff.py` — clause-level policy diff with impact areas
- `scripts/calculators.py` — licence leakage, manual GRC cost, ROI
- `scripts/sn_connect.py` — read-only connection test and capability
  discovery
- `scripts/report_html.py` — explanatory HTML report card from a snapshot
- `scripts/release_radar.py` — what ServiceNow launched lately, filtered
  to your modules, with a plain security-patch check for your version.
  Latest knowledge lives in `references/latest-releases.md`, refreshed
  weekly from official ServiceNow sources only

22 of the 36 agents are backed by these scripts. The other 14 are
knowledge workflows Muse follows step by step. The roster marks
every agent honestly.

## UI, notifications and weekly checks

Results arrive as an explanatory card, not a JSON dump: the headline
score, what it means in plain words, the top gaps with why they
matter, drift since the last scan, and the next action with its
approval gate. A shareable HTML report is one script away
(`scripts/report_html.py`).

Ask Muse once and it sets up read-only schedules for you: a weekly
estate drift check that notifies only on change, Release Radar for
ServiceNow launches and API changes in your modules, SLA and
escalation watches, change-window risk reminders, monthly licence
leakage reviews and approval reminders. And when there is actual
work to do, Muse runs the full loop: plan, your approval, execute,
verify, file the evidence.

## Safety rules

- Read-only first on every instance. Writes need explicit approval,
  with exact records, impact and rollback shown first.
- Credentials live in the secure vault, never in chat or skill files.
- Numbers come from scripts, never from the model.
- Clean-room design from public product categories. No third-party
  proprietary code, prompts or branding. Not affiliated with
  ServiceNow, Inc.

## Status

Version 0.2. Scripts and tests pass on sample data. First run against
a real instance should be read-only, ideally on a PDI. Weekly updates
track ServiceNow releases, APIs and AI features, closing one maturity
gap per week with a changelog and no empty commits.

## Licence

MIT. Use it, fork it, beat us with it.
