---
name: brain-compact
description: Use to rewrite and tighten a brain that has grown messy: "compact the brain", "dedupe the wiki", "digest old log entries", or after a big ingest. Merges duplicates, supersedes stale facts and digests old history in one brain (or all). The fix for what lint finds; for diagnosis only, use lint.
---

# Brain-compact — keep the brain sharp

`/lint` *finds* problems (read-only). `/brain-compact` *fixes* them (rewrites). Run lint first if you want to review before compacting.

## Steps
1. Pick the target brain (`brains/{name}/`), or every folder under `brains/` if asked. Skip `brains/_template/`.
2. Read every page in the brain's `wiki/`, plus its `index.md` and `log.md`.
3. Merge duplicate facts; when two conflict, keep the newest and **note the supersession** (date) — don't delete the trail.
4. Tighten each page: one fact per line, absolute dates, `[[wikilinks]]` to related pages, frontmatter intact.
5. `log.md` is append-only history — summarise old entries into a digest section, **never delete the record**.
6. Update the brain's `index.md` so it matches the compacted pages.
7. Land the changed files with the `push` skill for that brain (`AIOS_REPO=brains/<name>`), message `brain(<name>): compact`. Never `git add -A`.

**Never** drop an in-scope fact just because it's old — supersede or digest, don't erase.
