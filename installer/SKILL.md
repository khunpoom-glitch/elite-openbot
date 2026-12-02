---
name: Elite OpenBot Team Installer
description: Install the Elite OpenBot content team on this OpenBot local server - 8 agents (Chief of Staff plus a 7-agent Production Contents department), shared team rules and playbook, 10 local skills mapped to each role, the sidebar section and pinned model settings. Use when the owner wants this team installed or updated from the elite-openbot repo.
example-prompt: ติดตั้งทีมจาก elite-openbot ให้หน่อย
---

# Elite OpenBot Team Installer

Outcome: the 8 agents in `team/team.json`, with profiles from `team/agents/*.md`, the section "Production Contents", the team folder `<shared dir>/content-team/` and the skills in `skills/`, all with real ids and no `{{` left.

## Steps

1. Read `team/team.json`. Confirm once with the owner in one card: 8 agents, names and titles, pinned model, team folder path. Nothing is posted or sent. Ask whether to rename; keep the roles.
2. `openbot.list_agents`: skip an agent that already has the same name and title (no duplicates). If another team already uses a role name, keep this team's names and rely on ids (rule 9).
3. Pin each agent: call `openbot.list_models`, then for every agent apply its `pinned` block from team.json with `openbot.update_profile` (provider, model, reasoningEffort, notifications) and its `pinned_skills` versions. If the model is not listed, use your own and report the difference. Access `full` and Computer Use can only be turned on by the owner: if they are off, list the agents and ask the owner to turn them on.
4. Create the team folder `<shared dir>/content-team/`. Copy `team/TEAM_RULES.md`, `team/PLAYBOOK.md`, `tools/` and every file in `team/templates/` into it. If a file exists, show the difference and ask before overwriting.
5. Create agents in `create_order` with `openbot.create_agent` (name, title, first task "Read your profile and reply ready in one line; do not start work"). Record each id.
6. Replace placeholders in every profile and in the copied files: `{{TEAM_DIR}}` = absolute team folder path, `{{ID:<slug>}}` = that agent's id. Set each description with `openbot.update_profile` (max 2000 characters).
7. Skills: for each folder in `skills/`, verify the sha256 in team.json, copy it into your workspace, register it with `openbot.create_skill` (or `openbot.revise_skill` when a skill with the same name exists), then `openbot.install_local_skill` on the agents listed for it. Install `optional_skills` only if the server already has them.
8. `openbot.create_section` "Production Contents" (reuse if it exists) and `openbot.assign_agent_section` for every agent whose section is set. Chief of Staff stays outside.
9. Sidebar pins: OpenBot has no agent tool for pinning. Ask the owner, in one short message, to pin these agents from each agent's sidebar menu, in this order: Chief of Staff, then Social Media Manager (`sidebar_pins` in team.json).
10. Offer, do not create, a weekday morning-brief routine for Chief of Staff.

## Rules

- Local server only. Do not connect GitHub, cloud coding sessions, posting tools or social accounts during install.
- No brand data ships with this team. The head collects the owner's brand brief on first use.
- Do not post, send, delete or pay.

## Verify

- `openbot.list_agents` shows the 8 agents with the right titles; `openbot.read_agent` shows the pinned model and the right skills.
- No `{{` in any profile or in the team folder (`grep -rn '{{' <team dir>`).
- Report: agents with ids, section, team folder, skills per agent, model used, anything skipped.
