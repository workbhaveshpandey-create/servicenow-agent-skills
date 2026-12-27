# Start in Muse in under a minute

You do not need to be technical. Two steps, about one minute.
Muse does not have a one-click install link for skills yet, so this
is the closest honest version: open Muse, paste one message, done.
Muse does the rest itself.

## Step 1: Open Muse

[Open Muse](https://muse.ai)

## Step 2: Paste this one prompt

```text
Install and start the ServiceNow Agent Skill Pack for me.
Clone https://github.com/workbhaveshpandey-create/servicenow-agent-skills
into ~/workspace/custom-skills/servicenow_agent (replace that folder if
it already exists), run its tests with
python3 -m unittest discover -s tests -v from that folder, read its
SKILL.md and agents.json, then start the skill: ask me for my
ServiceNow instance URL or a CMDB/catalog CSV, keep everything
read-only first, never ask for a password in chat, and route my first
request through scripts/agent_router.py.
```

## Step 3: Just ask, in your own words

You do not need special commands. Talk normally.

After that, just say things like:

- "CMDB health check karo, sabse bade gaps batao"
- "Change risk check karo, ye change kal deploy hona hai"
- "Policy v1 aur v2 ka diff aur impact batao"
- "Licence leakage calculate karo, 200 seats, 140 active"

The skill triggers on ServiceNow topics in English or Hinglish, routes
the request to its 36 named specialist agents, and asks for approval
before any write action.
