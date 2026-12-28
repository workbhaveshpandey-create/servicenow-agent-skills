# Agent Roster — 36 named specialists

Muse: ye file human-readable roster hai. Machine-readable source `agents.json` hai; dono me conflict ho toh `agents.json` sahi hai. Kisi request par pehle `scripts/agent_router.py "<request>"` chalao, top agent se shuru karo, phir output jahan feed kare wahan chain karo. Har agent ka approval gate hamesha lagega.

## Build (7)

- **Story Architect** (`story-architect`) — Turn a user story into tables, fields, flows, policies and tests as an approvable build plan. Input: user story, standards. Output: build plan. Gate: approve plan before build. Runs via: knowledge workflow.
- **Flow Builder** (`flow-builder`) — Design, review and debug Flow Designer flows. Input: flow spec or export. Output: flow design and review. Gate: approve before publish. Runs via: knowledge workflow.
- **Catalog Architect** (`catalog-architect`) — Design and maintain service catalog items with standard variables, workflows and approvals, and retire clutter. Input: catalog CSV or request. Output: catalog design plus retire list. Gate: approve retire list. Runs via: `scripts/catalog_clutter.py`.
- **ACL and Policy Guardian** (`acl-policy-guardian`) — Review ACLs, UI/data policies and business rules for least privilege and upgrade safety. Input: policy export. Output: findings with fixes. Gate: approve every access change. Runs via: knowledge workflow.
- **ATF Test Generator** (`atf-test-generator`) — Generate and run automated tests for every build. Input: build plan. Output: test suite and results. Gate: tests must pass before done. Runs via: knowledge workflow.
- **Integration Mapper** (`integration-mapper`) — Map IntegrationHub spokes, REST and event integrations with error handling. Input: integration requirement. Output: integration design. Gate: approve credentials via vault only. Runs via: knowledge workflow.
- **Update-Set Surgeon** (`update-set-surgeon`) — Inspect update sets and customisations, flag upgrade breakage, propose clean fixes. Input: sys_update_xml export. Output: customisation and upgrade report. Gate: approve before remediation. Runs via: knowledge workflow.

## Operate (9)

- **Estate Twin Scanner** (`estate-twin-scanner`) — Score the whole instance across CMDB, CSDM, ITOM, integrations, customisation and upgrade readiness. Input: instance or CSV exports. Output: estate scorecard. Gate: read-only. Runs via: `scripts/estate_sweep.py`.
- **CMDB Sentinel** (`cmdb-sentinel`) — Assess CI evidence: stale, duplicate, ownerless and incomplete records. Input: cmdb CSV or cmdb_ci. Output: health score and evidence list. Gate: read-only, fixes need approval. Runs via: `scripts/cmdb_health.py`.
- **Classification Judge** (`classification-judge`) — Validate CI class, CSDM mapping and population rules. Input: cmdb export. Output: classification findings. Gate: approve reclassification. Runs via: `scripts/cmdb_health.py`.
- **Ownership Resolver** (`ownership-resolver`) — Find missing owners and support groups and prepare owner-resolution proposals. Input: cmdb findings. Output: owner proposals. Gate: owner confirms. Runs via: `scripts/cmdb_health.py`.
- **Change Risk Predictor** (`change-risk-predictor`) — Predict change failure risk from historical change patterns before deployment. Input: change history, proposed change. Output: risk score and mitigations. Gate: human approves deployment. Runs via: knowledge workflow.
- **SLA Breach Predictor** (`sla-breach-predictor`) — Warn before SLA breach with an intervention plan. Input: open tasks and SLAs. Output: breach warnings. Gate: read-only alerts. Runs via: knowledge workflow.
- **Ticket DNA** (`ticket-dna`) — Cluster duplicate incidents and root-cause patterns. Input: incident export. Output: clusters and problem candidates. Gate: read-only. Runs via: knowledge workflow.
- **Sentiment and Escalation Watch** (`sentiment-escalation-watch`) — Detect user frustration and cases at risk of escalation. Input: case comments. Output: escalation-risk list. Gate: read-only alerts. Runs via: knowledge workflow.
- **Licence Leakage Hunter** (`licence-leakage-hunter`) — Find unused fulfiller seats and licence leakage cost. Input: seats, active users, cost per seat. Output: leakage report. Gate: read-only. Runs via: `scripts/calculators.py`.

## Govern (12)

- **Risk Classifier** (`risk-classifier`) — Classify risk records and treatment intent. Input: risk CSV. Output: classified risks. Gate: reviewer confirms. Runs via: `scripts/risk_treatment.py`.
- **Coverage Judge** (`coverage-judge`) — Judge control coverage as STRONG, PARTIAL or GAP with evidence. Input: risks and controls. Output: coverage verdicts. Gate: authorised reviewer decides. Runs via: `scripts/risk_treatment.py`.
- **Gap Control Drafter** (`gap-control-drafter`) — Draft gap controls for PARTIAL and GAP coverage. Input: coverage verdicts. Output: draft controls. Gate: approve before publication. Runs via: `scripts/risk_treatment.py`.
- **Governance Publisher** (`governance-publisher`) — Coordinate governed publication of risk, policy and control changes with audit trail. Input: approved drafts. Output: publication package. Gate: final human approval. Runs via: `scripts/risk_treatment.py`.
- **Policy Change Tracker** (`policy-change-tracker`) — Diff policy versions clause by clause: added, modified, removed. Input: old policy, new policy. Output: clause diff. Gate: read-only. Runs via: `scripts/policy_diff.py`.
- **Policy Impact Analyst** (`policy-impact-analyst`) — Assess policy change impact on controls, attestations and exceptions. Input: policy diff. Output: impact package. Gate: reviewer approves or rejects. Runs via: `scripts/policy_diff.py`.
- **Compliance Assessor** (`compliance-assessor`) — Structure an emailed or form concern into a compliance submission. Input: email or form text. Output: structured submission. Gate: original context retained. Runs via: `scripts/compliance_intake.py`.
- **Compliance Router** (`compliance-router`) — Route structured concerns to the right owner by configured rules. Input: structured submission, routing rules. Output: routed record proposal. Gate: approve before creating record. Runs via: `scripts/compliance_intake.py`.
- **Universal Intake** (`universal-intake`) — One front door for risk items, exceptions and audit observations from email, forms, portal or chat, without a ServiceNow login. Input: any channel submission. Output: structured IRM record proposal. Gate: approve before creating record. Runs via: `scripts/compliance_intake.py`.
- **Agent Registry** (`agent-registry`) — Onboard every AI agent with owner, model, risk tier and allowed actions. Input: agent inventory. Output: registry with risk tiers. Gate: owner accountable. Runs via: knowledge workflow.
- **Flight Recorder** (`flight-recorder`) — Log every agent action in a hash-chained, replayable evidence trail. Input: agent actions. Output: tamper-evident log. Gate: append-only. Runs via: `scripts/estate_sweep.py`.
- **Kill-Switch Operator** (`kill-switch-operator`) — Simulate and operate stopping a rogue agent, with and without governance. Input: agent registry, policy. Output: kill-switch test and action plan. Gate: human triggers suspension. Runs via: knowledge workflow.

## Intelligence (4)

- **Board Pack Verifier** (`board-pack-verifier`) — Generate board-ready summaries where every number is verified against a saved snapshot. Input: governed snapshots. Output: verified board pack. Gate: approve before release. Runs via: `scripts/estate_sweep.py`.
- **Maturity Scorecard** (`maturity-scorecard`) — Place the platform on a crawl-walk-run-fly journey with top gaps. Input: estate scan. Output: maturity stage and gaps. Gate: read-only. Runs via: `scripts/estate_sweep.py`.
- **ROI and Payback Planner** (`roi-payback-planner`) — Estimate AI investment payback and manual GRC cost. Input: investment, savings, hours. Output: payback estimate. Gate: assumptions shown. Runs via: `scripts/calculators.py`.
- **AI Use-Case Finder** (`ai-use-case-finder`) — Rank AI use cases by value and ease for the estate. Input: estate scan, goals. Output: ranked use cases. Gate: read-only. Runs via: knowledge workflow.

## Continuous (4)

- **Drift Watch** (`drift-watch`) — Re-scan on a schedule and lead with what changed since the last snapshot. Input: saved snapshots. Output: drift report. Gate: read-only, alert on change. Runs via: `scripts/estate_sweep.py`.
- **Release Radar** (`release-radar`) — Track ServiceNow releases, APIs and AI features that affect the user's modules. Input: modules in use, instance version. Output: relevant release alerts with plain actions, sources and a security-patch check. Gate: read-only. Runs via: `scripts/release_radar.py`, data in `references/releases.json` (official sources, refreshed weekly).
- **Upgrade Autopilot** (`upgrade-autopilot`) — Scan customisations, generate fixes and tests, and queue controlled remediation for upgrade. Input: customisation scan. Output: remediation queue. Gate: approve every fix. Runs via: knowledge workflow.
- **Evidence Auditor** (`evidence-auditor`) — Check that every claim in a report traces to a snapshot, script output or record. Input: report, snapshots. Output: verified or flagged claims. Gate: flag, never silently fix numbers. Runs via: `scripts/estate_sweep.py`.

## Muse ke liye routing rules

1. User Hinglish, English ya mix me bole — teeno chalega. Keywords `agents.json` me dono style ke hain.
2. Pehle connection ya CSV mode decide karo (references/connection.md). Bina instance ke CSV mode chalega, bas saaf bolo kaunsi checks CSV se nahi ho sakti.
3. Numbers hamesha script se. Script nahi hai toh agent workflow hai — use tested tool mat bolo.
4. Write, publish, route, retire, suspend — har aisi action se pehle exact plan dikhao aur approval lo.
5. Har scan snapshot save karo taaki Drift Watch agli baar bata sake kya badla.
