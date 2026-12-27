# Changelog

## 0.2.1 — 2026-12-27

- Cleaned every routing keyword to generic ServiceNow words. No third-party product or company names anywhere in the pack.

## 0.2.0 — 2026-12-27

- 36 named specialist agents in a machine-readable roster
  (`agents.json`) that Muse routes every request through, in English
  or Hinglish. 21 agents are script-backed, 15 are knowledge
  workflows, and the roster marks each one honestly.
- New deterministic scripts: agent router, chained estate sweep with
  drift delta and hash-chained evidence, four-agent risk treatment
  pipeline, universal compliance intake, clause-level policy diff,
  and an explanatory HTML report card.
- UI and behaviour layer: four-layer explanations, visual cards,
  one-tap next actions, notification and weekly-check templates
  Muse sets up on request, and a plan-approve-execute-verify loop.
- INSTALL.md: open Muse, paste one prompt, the skill installs and
  starts itself.
- 10 unit tests covering the roster, router and every new pipeline.

## 0.1.0 — 2026-12-24

- First public release: connection-first Muse skill with CMDB
  health, catalog clutter and calculator scripts, flow/build, ITSM,
  CMDB and GRC references, read-only first, approval before writes.
