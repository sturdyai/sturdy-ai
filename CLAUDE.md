# Sturdy Ai marketplace (maintainers)

- Work on `latest`: branch from `origin/latest` and open pull requests against `latest`. Never commit to `stable`, even though it is the default branch: it only moves through `plugin-release.sh promote` in the Sturdy Ai AIOS.
- Two catalogues: `.claude-plugin/marketplace.json` (`sturdyai-latest`, every pack) and `.claude-plugin/marketplace.stable.json` (`sturdyai-stable`, live packs only). Promote publishes the second as `stable`'s `marketplace.json`.
- Bump a plugin's `version` on every change. Check with `claude plugin validate .` and `python3 plugins/sturdy-ai-foundation/skills/pack-builder/scripts/check-packs.py .`.
