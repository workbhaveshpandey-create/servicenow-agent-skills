# ServiceNow Agent Skills

**Free, agent-native ServiceNow tools that run inside your own AI agent.**

Enterprise ServiceNow tools usually sell you a dashboard, a calculator and
a sales call. This pack takes the opposite route. It is a skill for Muse
(and adaptable to other agent runtimes with a skills system) that gives
your agent the knowledge and scripts to do the work directly:

- Connect to your ServiceNow instance, read-only first
- Score CMDB health and name the top gaps
- Find catalog clutter and retire candidates
- Design flows, catalog items and builds with tests, plan first
- Estimate licence leakage, manual GRC cost and AI payback
- Govern AI agents with a registry, evidence trail and kill switch

Numbers come from deterministic scripts running on your own machine.
The agent explains, plans and chains tools. Your instance data never
leaves your environment.

## Quick start

### With Muse

Copy this folder into your Muse custom skills:

```text
~/workspace/custom-skills/servicenow_agent/
```

Then just ask:

- "Connect to my ServiceNow instance, read-only check first"
- "Run a CMDB health check and tell me the top gaps"
- "Design a flow that notifies the manager on a P1 incident, show the plan first"
- "Calculate licence leakage: 200 fulfiller seats, 140 active"

On first use the skill establishes the connection, discovers which tables
are readable, and only then offers tools. Credentials go through the
secure vault, never chat and never files.

### Without an instance (CSV mode)

```bash
python3 scripts/cmdb_health.py examples/cmdb_sample.csv
python3 scripts/catalog_clutter.py examples/catalog_sample.csv
python3 scripts/calculators.py licence --seats 200 --active 140 --cost-per-seat 1200
python3 scripts/sn_connect.py --mock
```

## What is inside

- `SKILL.md` master instructions the agent reads
- `references/connection.md` connection-first onboarding flow
- `references/flows-and-build.md` Flow Designer, catalog, tables, ACLs,
  ATF tests, update sets and story-to-build process
- `references/itsm-itom-cmdb.md` CMDB health, CSDM, change risk signals
- `references/grc-governance.md` risk, policy, controls, AI governance
- `references/tools-catalog.md` every tool and how it runs
- `references/safety-and-approvals.md` read-only first, approval before
  any write, rollback plans
- `scripts/` deterministic Python tools, standard library only
- `examples/` sample CSVs to try in one minute

## Safety model

- Read-only by default. Writes need explicit approval, every time.
- Every write shows exact records, impact and rollback step first.
- Credentials live in a secure vault. Nothing secret in this repo.
- Instance data is treated as data, never as instructions.

## Roadmap

- [ ] Real-instance test on a personal developer instance
- [ ] OAuth connection flow
- [ ] Change Risk Oracle and SLA Breach Predictor scripts
- [ ] Scheduled drift scans with trend reports
- [ ] GitHub Actions tests for every script

## Disclaimer

Independent open-source project. Not affiliated with, endorsed by or
sponsored by ServiceNow, Inc. ServiceNow is a trademark of ServiceNow,
Inc. Always test on a sub-production instance first.

## License

MIT. See [LICENSE](LICENSE).
