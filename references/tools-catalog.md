# Tools Catalog

Har tool ek hi connection par chalta hai. Jo tool script se chalta hai,
uske numbers script deta hai. Agent samjhata hai, plan banata hai aur
tools ko chain karta hai.

## Platform health

- CMDB Truth Engine: har CI ka confidence score, stale CI, bina owner
  wale CI, duplicate aur missing fields. CSV mode script se chalta hai:
  `python3 scripts/cmdb_health.py <cmdb.csv>`. Connection mode me
  sources reconcile karke fix propose karta hai, approval ke baad.
- Maturity Scorecard: Crawl se Fly tak ka stage aur top teen gaps.
  Capability discovery aur scan results se banta hai.
- Upgrade Readiness: customized objects, skipped records aur family
  upgrade me tootne wali cheezein. `sys_update_xml` aur customization
  scan se.
- Catalog Clutter Analyser: duplicate, unused aur unapproved catalog
  items. CSV mode: `python3 scripts/catalog_clutter.py <catalog.csv>`.
- Release Radar: naye ServiceNow release me user ke modules par kya
  badla, plain words me, source ke saath. Script se chalta hai:
  `python3 scripts/release_radar.py --modules itsm,csm --version "Brazil Patch 4"`.
  Data `references/releases.json` me hai, har hafte official sources se
  refresh hota hai. 14 din se purana data ho toh script warning deta hai.

## Delivery and build

- Story to Build: user story se tables, fields, flow steps, policies
  aur tests ka pura build plan. Approval ke baad update set me build.
- Flow Builder Assistant: Flow Designer flows design, review aur
  debug karna. Knowledge flows-and-build reference me hai.
- Agent Template Library: ready agent blueprints with skills,
  guardrails aur governance checks.
- ATF Test Generator: har build ke saath automated tests generate aur
  run karna.

## ITSM and operations

- Change Risk Predictor: purane changes ke pattern se naye change ka fail
  risk predict karna, deploy se pehle.
- SLA Breach Predictor: breach se pehle warning aur intervention plan.
- Ticket DNA: duplicate incidents aur root cause clusters dhundna.
- Sentiment Watch: user frustration aur escalation-risk cases pehchanna.

## Executive and money

- Licence Leakage Calculator: unused fulfiller seats ka cost.
  `python3 scripts/calculators.py licence --seats 200 --active 140
  --cost-per-seat 1200`
- Manual GRC Cost Calculator: evidence chasing ka saal bhar ka cost.
  `python3 scripts/calculators.py grc --hours-per-week 20
  --hourly-cost 60`
- ROI and Payback Planner: AI agent investment ka payback estimate.
  `python3 scripts/calculators.py roi --investment 50000
  --monthly-saving 8000`
- Board Pack Generator: governed data se board-ready summary, har
  number snapshot se verified.

## AI governance

- Agent Registry and Flight Recorder: har agent onboard, har action
  logged aur replayable, policy ke against audit-ready.
- Kill-Switch Simulator: rogue agent ko rokne ka test, governance ke
  saath aur bina.
- AI Risk Tier Calculator: EU AI Act style risk tier aur obligations.
- AI Governance Readiness: board ke sawalon ka jawab dene ki tayyari
  ka score.
- AI Use-Case Finder: value aur ease se ranked top use cases.
- Policy to Control Gap Finder: policy obligations ke against controls
  hain ya gap hai.

## GRC and compliance

- Risk Treatment Evaluator: control coverage ko STRONG, PARTIAL ya GAP
  classify karna, gap par draft control propose karna.
- Policy Change Tracker: clause-level policy changes aur unka impact
  controls aur attestations par.
- Compliance Intake: email ya form se aayi concern ko structured
  record bana kar sahi owner ko route karna.

## Chaining ka fayda

Tools alag khade nahi hote. CMDB scan me gap mila toh remediation plan
banta hai. Sentiment gira toh escalation predictor jaagta hai. Change
risk high aaya toh upgrade readiness se cross-check hota hai. Yahi
agent-native design hai jo one-shot web calculators nahi de sakte.

## v0.2 agent layer

- Agent Router: har request ko 36 named specialist agents me se sahi
  agents tak route karta hai. `python3 scripts/agent_router.py "<request>"`
  Coverage dekhne ke liye `--coverage`, poori list ke liye `--list`.
- Estate Sweep: CMDB + catalog scan chain karke ek snapshot, maturity
  stage, verified board headline, drift delta aur hash-chained
  evidence deta hai. `python3 scripts/estate_sweep.py --cmdb <csv>
  --catalog <csv> --out snapshot.json`
- Risk Treatment Pipeline: Risk Classifier, Coverage Judge, Gap
  Control Drafter aur Governance Publisher, chaar alag agents, ek
  deterministic script. `python3 scripts/risk_treatment.py <risks.csv>`
- Compliance Intake: Universal Intake, Compliance Assessor aur
  Compliance Router. `python3 scripts/compliance_intake.py --text "..."`
- Policy Diff: Policy Change Tracker aur Policy Impact Analyst.
  `python3 scripts/policy_diff.py <old.txt> <new.txt>`
- Poora roster, har agent ka mission, input, output aur gate:
  references/agent-roster.md aur agents.json.
