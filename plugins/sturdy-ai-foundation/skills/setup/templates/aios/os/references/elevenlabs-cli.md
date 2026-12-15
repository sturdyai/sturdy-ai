# ElevenLabs CLI reference

Command reference for the official **`@elevenlabs/cli`**: ElevenLabs agents as code. It keeps voice-agent configs as version-controlled files you push and pull like any other codebase. When a command fails and you work out why, fix it here so the same mistake never happens twice.

> **Checked against CLI 1.17.1 (10 Dec 2026).** The CLI was rewritten in November and December 2026: it is now generated from the API definition, so almost every API endpoint has a command. Old commands were removed: `auth whoami` (use `auth status`), `push --no-ui`, `pull --search`, `tools add-webhook` / `add-client` (use `tools add <name> --type webhook|client`). **Never trust a remembered flag**: run `elevenlabs <command> --help`, or `--schema` for the machine-readable version, before scripting anything.

> **Which route?** Three official routes reach the same agents. Pick by job:
> - **Hosted MCP** (`https://api.elevenlabs.io/v1/mcp`, OAuth, no key): conversational work from Claude. Comes with the official ElevenLabs plugin (`claude plugin marketplace add elevenlabs/plugin`, then `claude plugin install elevenlabs@elevenlabs`). Its `agents_update_*` tools commit a new live version straight away, on `main` unless you pass a branch.
> - **CLI** (this doc): agents in git, CI/CD, and one command per API endpoint for scripting.
> - **SDK** (Python or JavaScript, 2.80+): agents, tools and workflows as code with `agents.push()`.

Official docs: <https://elevenlabs.io/docs/eleven-agents/operate/cli> · Repo: <https://github.com/elevenlabs/cli> · Changelog: <https://elevenlabs.io/docs/changelog>

---

## Connection

| | |
|---|---|
| **Package** | `@elevenlabs/cli` (npm), also `brew install elevenlabs/tap/elevenlabs` |
| **Binary** | `elevenlabs` |
| **Install** | `npm i -g @elevenlabs/cli@latest` (or run any command as `npx -y @elevenlabs/cli@latest …`). Mac and cloud alike; in the cloud it goes in `os/cloud-env/setup.sh` |
| **Version check** | `elevenlabs --version` (want 1.17 or later) |
| **Auth** | `elevenlabs auth login` (browser OAuth, or paste a key) |
| **Check login** | `elevenlabs auth status` (every credential source it can see) |
| **Key precedence** | `ELEVENLABS_API_KEY` in the environment or a `.env` → OS keyring (macOS Keychain) → `~/.config/elevenlabs/auth-keyring.json` (perms `600`) |
| **Data residency** | `elevenlabs residency` shows or sets the region (EU, India, Singapore are separate workspaces) |

**Env var** (in `.env`, gitignored; never commit the real key):
```
ELEVENLABS_API_KEY=   # dashboard > Developers > API Keys. Wins over the keyring; use it for CI.
```

---

## 🔑 Get your key (plain English, for the setup wizard)

1. Go to **https://elevenlabs.io** and sign in.
2. Open **Developers** → **API Keys** (or the profile menu → **API Keys**).
3. Click **Create API Key**, give it a name, tick only the permissions it needs (agents read and write for agent work), and copy it.
4. Paste it into your `.env` yourself. Claude never reads or types the key.

---

## Project model

A CLI project is a folder of files you commit to git:

- **`agents.json`**: the registry. Maps each local agent config to its remote `agent_id`. Let `add` and `pull` maintain it.
- **`agent_configs/`**: one file per agent (and per branch, when pulled with `--all-branches`). JSON by default; YAML or TOML with `--config-format`.
- **`tool_configs/`**: webhook and client tool definitions.
- **`test_configs/`**: agent tests.

`pull` brings remote agents into files, you edit, `push` sends them back. Every push to a versioned agent makes a **new live version** on the branch it targets.

---

## Setup and auth

```bash
npm i -g @elevenlabs/cli@latest     # or brew install elevenlabs/tap/elevenlabs
elevenlabs --version                # 1.17 or later
elevenlabs auth login               # browser sign-in or paste a key
elevenlabs auth status              # confirm which credential is in use
elevenlabs auth logout              # clear the stored credential
elevenlabs agents init              # scaffold a project here (add a PATH to put it elsewhere)
elevenlabs generate-skills          # write a SKILL.md per command group into skills/ (offline, no key)
```

---

## Common commands

**Create an agent**
```bash
elevenlabs agents templates list                               # default, minimal, voice-only, text-only, customer-service, assistant
elevenlabs agents add "Support Bot" --template customer-service  # creates, uploads, saves the ID
elevenlabs agents add "Support Bot" --from-file config.json      # from an existing config
```

**Pull and push**
```bash
elevenlabs agents pull --all                        # everything, new and existing
elevenlabs agents pull --update                     # refresh existing agents only
elevenlabs agents pull --agent <agent_id> --branch <branch-name>
elevenlabs agents pull --all --all-branches         # each branch as its own file
elevenlabs agents push --agent <agent_id> --branch <branch-name> --version-description "what changed"
elevenlabs --dry-run agents push                    # validate locally, send nothing
elevenlabs agents status                            # local vs remote drift
```

**Branches** (the agent must have versioning on)
```bash
elevenlabs agents branches list --agent-id <agent_id>
elevenlabs agents branches create --agent-id <agent_id> --json '{"parent_version_id":"agtvrsn_…","name":"test","description":"…"}'
elevenlabs agents branches preview_merge --help     # always preview before a merge
elevenlabs agents branches merge --help
```

**Tools, tests and the map**
```bash
elevenlabs tools add "lookup_order" --type webhook
elevenlabs tools pull --all
elevenlabs tools push --tool <tool_id>
elevenlabs tests add "books a slot" --template tool # basic-llm, tool, conversation-flow, customer-service
elevenlabs tests push
elevenlabs agents test <agent_id_or_name>           # run the agent's attached tests (spends credits)
elevenlabs agents graph --uses <tool_id>            # which local agents use a tool (local files only)
elevenlabs agents tools get_dependent_agents --tool-id <tool_id> # which live agents use a tool
elevenlabs agents widget embed <agent_id>           # HTML widget snippet
```

**Delete** (removes it from ElevenLabs, not just your disk; confirm first)
```bash
elevenlabs agents delete --agent-id <agent_id>
```

---

## CI/CD

The env var wins over the keyring, so CI is: set the secret, run a scoped push. The new CLI never waits on a prompt for push; use `--yes` on `pull` and `init --override`.

```yaml
- name: Deploy ElevenLabs agents
  env:
    ELEVENLABS_API_KEY: ${{ secrets.ELEVENLABS_API_KEY }}
  run: |
    npm i -g @elevenlabs/cli@latest
    elevenlabs agents push --agent "$AGENT_ID" --branch "$BRANCH"
```

---

## Gotchas

- **Writes go live.** A push or an API/MCP update on a versioned agent creates a new version on that branch at once, `main` if no branch is given. Work on a test branch.
- **Tool definitions are not versioned.** Editing a webhook or client tool changes it for every agent and branch that uses it, `main` included. Duplicate the tool and attach the copy on a branch to test a change.
- **Versioning cannot be turned off** once enabled on an agent.
- **`--update` overwrites local files** on pull. Commit before you run it so you can diff.
- **`agents test` spends credits.** Price it first.
- **Server timeouts:** since 26 Nov 2026 the agents API can return HTTP 504 under load. Retry with backoff; never blind-retry a create.

---

## Debugging notes

- **`command not found: elevenlabs`** → global npm bin not on `PATH`. Run it through `npx -y @elevenlabs/cli@latest` instead.
- **`unrecognized subcommand 'whoami'` or `unexpected argument '--no-ui'`** → you are following a pre-1.17 guide. Use `auth status`, drop `--no-ui`.
- **401 or wrong workspace** → `elevenlabs auth status`. A stale `ELEVENLABS_API_KEY` in the shell beats the keyring: unset it, or load the right `.env` into the command.
- **400 on a command copied from the docs** → generated commands use underscores (`get_dependent_agents`, `preview_merge`), even where a docs page shows hyphens. Check `--help` one level up for the exact name.
- **Push "did nothing"** → the local file matches remote. `elevenlabs agents status` shows drift.

<!-- Append fixes here as you hit and solve real errors. This doc should get smarter every time the AIOS stumbles. -->
