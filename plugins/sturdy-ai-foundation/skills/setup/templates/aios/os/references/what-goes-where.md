---
created: 2026-12-13
type: reference
tags: [aios, claude, instructions, memory]
status: live
---
# What goes where: one home for every rule and fact

Every instruction and every fact has exactly one home. The wrong home either loads into every session for nothing (bloat) or never loads when it matters (a missed rule). Plugin-owned: the weekly AIOS check refreshes this file, so edit it in the Foundation plugin, never in a repo.

**The hire test:** a new hire with only an area's repo and its plugins, on their own Claude account, must be able to work. So every rule for an area lives in that repo; account instructions and Claude Desktop settings hold only one person's own preferences. Team rollout: `os/references/team-rollout.md`.

## The test: first yes wins

1. **Must it hold even when Claude forgets?** (secrets, deletes, a blocked command) → a **hook** or a **deny rule** in `.claude/settings.json`. CLAUDE.md and every other text layer is a request, not enforcement.
2. **Is it a fact, an outcome or a task status?** → the right **brain**: `/sturdy-ai-foundation:save` to `wiki/`, live tasks in `wiki/active-work.md`. One fact, one brain.
3. **Does it have steps, or would every client need it too?** → a **skill in the plugin**. Fix it once there; it reaches every AIOS by update.
4. **Is it about one person, in every chat on their account?** (who they are, how they like replies, an accessibility need) → **Instructions for Claude**. Never an area's rule: a colleague never sees another person's account.
5. **Is it true for every session in one repo?** → that repo's **`CLAUDE.md`**. True only for some files → the folder's own `CLAUDE.md` (a brain's) or `.claude/rules/` with `paths:`.
6. **Is it true only in one Claude project?** → that **project's instructions** (a rule) or its **project memory** (context Claude keeps).
7. **Long, and only needed sometimes?** → `os/references/<topic>.md`, with one pointer line where it's used.

## The homes

| Home | Loads | Holds | Keep it lean |
|---|---|---|---|
| Hooks, `.claude/settings.json` deny rules | Every matching action, enforced | Must-hold rules | Never weaken one to get a job done |
| Brain `wiki/`, `active-work.md`, `log.md` | When read | Facts, findings, decisions' outcomes, task status | `lint`, then `brain-compact` |
| Plugin skill | Description always; body on demand | Procedures, anything clients share | One skill per job |
| Instructions for Claude (claude.ai, Settings › Your Claude) | Every conversation on the account; Cowork's old Global instructions now live here | Who this one person is, their reply style and personal rules; never an area's rule | One line per rule, detail in a skill; full concise rewrite past about 5,000 characters (Anthropic sets no limit) |
| Repo `CLAUDE.md` | Every Claude Code session in that repo: Mac, desktop, cloud, scheduled tasks | Everything a new hire needs to work in this area: the area, brains, tools, environment and keys, tasks, rules, shipping, § New here | Under 200 lines (Anthropic's guide). A rule every session must obey goes here too, even if Instructions for Claude say it |
| Folder `CLAUDE.md`, `.claude/rules/*.md` with `paths:` | Only when Claude touches matching files | Rules for one brain or one kind of file | |
| Claude project instructions | That project's chats and threads only | Which repos, what belongs in this project. A copy of `os/context/claude-project-instructions.md` that everyone in the area pastes | |
| Project memory | That project only (it can also see account memory) | What the project's sessions must remember; Claude writes it, the owner can view and edit it | Short index, detail in topic files |
| `os/references/<topic>.md` | When a skill or `CLAUDE.md` points to it | Tool notes, frameworks, long reference | One pointer line where used |
| `os/decisions/log.md` | When read | Decisions about how the owner works | |
| `os/handoff.md` | Each new session | Open work, where the last session stopped | `session-handoff` rewrites it |
| `os/connections.md` | When wiring or picking a route | Which tools are connected and how (never the credential) | `/sturdy-ai-foundation:connect` |

## Homes we don't use for rules

- **Styles** (claude.ai): Anthropic's help article is gone and the unified Claude docs send tone to Instructions for Claude and task formats to skills. Don't build on them.
- **`~/.claude/CLAUDE.md`, `~/.claude/rules/`, `CLAUDE.local.md`, auto memory:** one machine only. Cloud sessions and scheduled tasks never see them. Fine for scratch notes, never for a rule.
- **Cowork projects on the desktop** (local folders, instructions, links, memory): stored on that computer, not synced. Use one only to reach Mac-only folders; the rule itself still lives in the repo.
- **`@imports` in `CLAUDE.md`:** tidier, but imported files load in full, so they save no context. Use a pointer line instead.
- **`AGENTS.md`:** Claude Code reads it only when no `CLAUDE.md` exists. Ours just sends other engines to `CLAUDE.md`.
- **Output styles** (Claude Code): a session-wide tone or format you can switch off. Reply style belongs in Instructions for Claude.
- **Managed `CLAUDE.md` and managed settings:** set by an organisation's IT on Team or Enterprise plans, not by us.

## Keeping it lean and self-improving

- **A correction that repeats is a home that's missing.** Claude gets the same thing wrong twice: fix it in its one home by the test above, then rerun. A lesson that is about a skill goes in that skill, in the plugin.
- **Move, don't copy.** When a home outgrows its size rule, move detail to a narrower home and leave one pointer line. Two copies of one rule drift; the only allowed repeat is a one-line `CLAUDE.md` copy of a personal account rule that every session in that repo must obey, so the repo still stands alone.
- **Missing is a gap, not a pass.** If a rule doesn't fit any row, ask the owner before inventing a new home.

Sources (checked 13 Dec 2026): code.claude.com/docs/en/memory, code.claude.com/docs/en/features-overview, claude.com/docs/cowork/overview, claude.com/docs/cowork/guide/projects, support.claude.com/en/articles/10185728, support.claude.com/en/articles/11817273.
