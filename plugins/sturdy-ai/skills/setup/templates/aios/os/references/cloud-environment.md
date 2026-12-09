# Cloud environment (claude.ai/code and cloud scheduled tasks)

Docs: https://code.claude.com/docs/en/cloud-environments (checked 18 Nov 2026).

A cloud session clones your AIOS repo from GitHub into a fresh Linux VM. What carries over:

| Yes, from the clone | No |
|---|---|
| `CLAUDE.md`, `.claude/settings.json` deny rules, `.claude/skills/` in this repo | Plugins on your Mac or enabled in the repo's settings (a cloud session does not install them) |
| Skills you turn on in your **claude.ai account** (Customize → Skills) | The brains: they are gitignored here, so a cloud session sees only the AIOS repo unless the brain repos are added to the session |
| The environment's setup script and its environment variables | Your Mac's keychain, CLI logins, MCP logins |

So in the cloud: the plugin's skills and hooks do **not** run. Put anything a cloud scheduled task needs in this repo's `.claude/skills/`, or turn the skill on in your claude.ai account.

## Setup

1. claude.ai/code → environment (gear) → **Setup script**: paste `os/cloud-env/setup.sh` from this repo. It installs the CLIs you chose and nothing secret.
2. Add secrets as environment variables in the environment dialog, never in the script (the script is plain text and the cache snapshots the disk).
3. For a scheduled task that needs a brain, add that brain's repo to the session (the scheduled task editor lets you attach repos) so it is cloned beside the AIOS repo.

Keep the setup script under about five minutes so the environment cache can build.
