---
name: save
description: Use the moment something worth keeping happens: "save this", "note that", "log this decision", "remember this outcome". Writes one interpreted fact to the right brain's wiki page and log.md, then pushes only those files. NOT for processing a file from raw/ (use ingest) or ending the session (use session-handoff).
---

# Save: capture this into the right brain

1. **Pick the brain** with the routing rule in `CLAUDE.md` and `BRAINS.md`: one fact, one brain. Ambiguous: ask which before writing. An instruction for Claude (a rule, steps, a reply style) is not a save: route it by `os/references/what-goes-where.md`.
2. **Write the interpreted fact** to the right `wiki/` page (`entity-*`, `concept-*`, `source-*`); create the page if missing and link related pages with `[[wikilinks]]`. Frontmatter on every page (`created`, `type`, `tags`, `status`). If the fact supersedes an old one, mark the old one stale with the date; never delete it.
3. **Append one line to the brain's `log.md`:** `## [YYYY-MM-DD] save | <summary>`.
4. **Update the brain's `index.md`** if you created a page.
5. A decision about how the owner works (not a stream fact) also goes in `os/decisions/log.md` using the format at the top of that file.
6. **Land the files** with the `push` skill, for that brain's repo (`AIOS_REPO=brains/<name>`), naming only the files you touched. Confirm the commit hash.

Never save a secret. Never paste raw emails or transcripts into `wiki/`.
