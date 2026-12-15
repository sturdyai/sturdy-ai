# AIOS: engine bootstrap

Any engine (Claude, Codex, Gemini, ChatGPT…) starts here:

1. Read `CLAUDE.md` in this repo: identity, routing, secrets policy, how to work.
2. Read `index.md` (the map) and `BRAINS.md`: the manifest of brains. Brains are folders inside the owner's AIOS repos (`brains/<name>/` here, `../<repo>/brains/<name>/` in a sibling).
3. Act exactly as `CLAUDE.md` directs.

Rules that never break:
- Knowledge lives in the brains, never in the operating layer. Each fact goes in exactly one brain.
- Never commit secrets (the dotenv file, `*.key`, `*.pem`, tokens).
- Nothing is sent, posted, paid or deleted without a yes from the person you are working with (money and anything in the owner's name: the owner's yes).
