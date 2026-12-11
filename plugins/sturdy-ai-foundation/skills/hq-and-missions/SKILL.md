---
name: hq-and-missions
description: Use to organise the day in the Claude desktop app as one HQ chat plus one Mission chat per task: "start my day", "open an HQ", "start a mission for X", "how are we doing", "rename my chats", or when several tasks arrive at once. Names, starts, tracks and closes the chats; the end-of-day HQ report is run through session-handoff. NOT for work in a Claude project (the default, set up in setup Step 8) or sub-agents inside one chat.
---

# HQ and Missions

**HQ** = the orchestrating chat for the day. **Mission** = one task chat started from it. **HQ report** = the end-of-day handoff, run in the HQ. Sub-agents (Agent tool, `agents/*.md`) are not Missions: they run inside a chat and vanish.

Works in the Claude desktop app (Code tab), where Claude can start and rename sessions. In plain terminal Claude Code there are no sessions to start: use sub-agents instead and keep only the naming habit.

## The routine

1. The owner opens one HQ and gives it the day's tasks.
2. File the HQ in its company's sidebar section (see Sidebar sections). For **each independent task that ends in something of its own** (a branch, a document, a change in another repo), start a Mission. Quick things (a question, one edit) stay in the HQ. Pieces of one change run as sub-agents, not Missions.
3. Before each start, pick the Mission's **model and effort** with `/sturdy-ai-foundation:model-picker`'s table and pass both. Omitted, the Mission inherits the HQ's tier and can drain the usage limit. One line says the pick. File the new Mission in the HQ's section.
4. The owner orchestrates from the HQ, dips into any Mission, and asks the HQ "how are we doing?" (answer from the linked-sessions list, then check results, never from a Mission's say-so alone).
5. Missions report back to the HQ when each turn ends. Check the result or diff before telling the owner it is done.

## Titles

- HQ: `🏢 HQ · <summary of its Missions>`, e.g. `🏢 HQ · Launch week`. No date, no company (the sidebar already sorts and groups).
- Mission (and any standalone chat): `🎯 Mission · <task> · <company>`, e.g. `🎯 Mission · Invoice · Acme`. Task is 1 to 3 short words. Company is the shortest name the owner recognises, "Personal" for their own life.
- Icon first so the role shows at a glance. The sidebar cuts around 25 characters; the company may be cut. That is accepted.
- A Mission that starts its own first Mission becomes an HQ: rename it straight away.
- Scheduled task runs are not Missions: leave their names alone.

## Sidebar sections

The Code-tab sidebar is laid out in sections, so each company's chats sit together.

- **One section per company the owner runs**, named with the company's **full registered name** (as on Companies House or the local register: `Jane Smith Limited`, `Sturdy Ai Ltd`), so a business named after its owner never reads like the person, and the business section is never confused with `Personal`. A company that is not registered uses its trading name. Mission titles keep the short name. Sections follow companies, not brains: three brains for one company is one section. A client or employer gets a section only if it has its own work brain.
- **Plus two:** `Personal` (their own life: the personal brain) and `AIOS` (work on the system itself: setup, connecting tools, plugin updates, audits).
- **Order:** main company first, then other companies, then `Personal`, then `AIOS`. Each section groups by state, newest first; collapse all but the main company.
- **Filing:** every HQ goes into its company's section as soon as it starts, and every Mission it starts goes into the same section (move the new session id straight after the start). Work for another company opens that company's own HQ in that company's section. A new company or brain later gets its section at the same time.
- **Tools:** ToolSearch `select:mcp__ccd_sidebar__list_sections,mcp__ccd_sidebar__create_section,mcp__ccd_sidebar__move_sessions,mcp__ccd_sidebar__set_view`. Run `list_sections` first and reuse a section that already exists; never make a near-duplicate, and never rename or delete a section the owner made without asking. A company section still on a short name: offer to rename it to the full registered name (ask first). Moving another session asks the owner the first time: that is expected.
- Terminal Claude Code has no sidebar: skip this there.

## Rename at the end, not the start

The app auto-names a chat from its first message; only at the end do you know what was done. At every HQ report and whenever a task finishes, rename this chat, the HQ and each Mission so each title matches what was actually done. Load the tool first: ToolSearch `select:mcp__ccd_session_mgmt__set_session_title`, then `set_session_title` (`session_id: "self"` for this chat; use `list_sessions` with `linked: true` for Mission ids).

## When an HQ closes

An HQ stays open until every Mission it started is done or parked, then it gets its HQ report (`/sturdy-ai-foundation:session-handoff`). A Mission stalled for days is parked as a task in its brain's `wiki/active-work.md` so it cannot hold the HQ open. New work for another company opens that company's own HQ.

## Rules

- A Mission never exceeds the HQ's model tier. If the right pick is higher, use the HQ's tier one effort level up and say the job wants a bigger model.
- A rejected setting (model, effort, permission mode) is dropped to the nearest allowed one; the job still starts, with one clause saying so. Do not retry the same call.
- After every start, compare the child's actual model and effort (`get_session`) with the pick and report a mismatch in a clause.
- Archive a Mission only after the owner has read its result, except a superseded duplicate.
- Nothing outward-facing (send, post, pay, delete) is done by a Mission without the owner's yes.
