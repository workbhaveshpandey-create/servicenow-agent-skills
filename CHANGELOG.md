# Changelog

## 0.2.2 — 2026-12-28

- Release Radar is now script-backed (22 of 36 agents run on scripts,
  14 stay knowledge workflows). `scripts/release_radar.py` filters the
  latest ServiceNow changes to your modules and checks whether your
  version carries the December 2026 security fixes. Read-only.
- New latest-knowledge file, refreshed weekly from official ServiceNow
  sources only: Brazil Patch 4 and Patch 3m, AI assets off by default
  since the December 2026 release, AI agents in the Otto panel, the
  AI Admin Center rename, the CSM case management AI specialist, the
  EmployeeWorks December release and its new plugin ID, Build Agent in
  ServiceNow Studio, and the December 2026 security advisory.
  Plain words first, source link on every item
  (`references/latest-releases.md`, data in `references/releases.json`).
- The script warns when its release data is more than 14 days old, so
  stale knowledge is never presented as current.
- Routing keywords updated for the new names (Otto, Brazil, patch,
  security advisory, AI specialist), and two leftover third-party
  product words removed, and one agent renamed to plain generic words.
  The pack stays generic ServiceNow words only.
- 4 new tests for the radar. Sample data only, still no real
  instance or PDI run.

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
