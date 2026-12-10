---
name: ingest
description: Use when a new source needs turning into brain knowledge: "ingest this", "process my raw", "file the in-tray", "add this to the brain". Routes each item from raw/ into the right brain, writes interpreted wiki pages with [[links]], updates index.md and log.md, and pushes. NOT for a one-line fact (use save).
---

# Ingest: raw in, knowledge out

Raw goes in at the front door (`raw/` at the AIOS root, local only). Interpreted, interlinked pages come out in the right brain's `wiki/`.

1. **Locate the source.** Usually `raw/`. If the owner pasted content, save it as `raw/<YYYY-MM-DD>-<slug>.<ext>` first.
2. **Route it** with `BRAINS.md`: each fact goes in exactly one brain. Ambiguous: ask before writing. Private life goes to the personal brain, never a company brain.
3. **Move the original** to that brain's own `raw/` (`brains/<name>/raw/<YYYY-MM-DD>-<slug>.<ext>`): the immutable evidence trail. Root `raw/` ends empty. Move, never delete.
4. **Read it in full.** Discuss the takeaways with the owner before writing: what is new, surprising, worth keeping.
5. **Write or update wiki pages** in `brains/<name>/wiki/`. One source usually touches several pages: a `source-<date>-<slug>.md` summary (interpret, don't transcribe), each affected `entity-` and `concept-` page, `[[wikilinks]]`, frontmatter.
6. **Flag contradictions** with existing pages. Supersede, don't delete: mark the old fact stale with the date.
7. **Update `index.md`** and append `## [<date>] ingest | <source title>` to `log.md`.
8. **Push each brain you touched** with the `push` skill (`AIOS_REPO=brains/<name>`), listing the changed files, including the moved raw file. Confirm the hash.

**Rules:** interpreted facts only in `wiki/`; stay in stream; no secrets, ever. Large media (over 100 MB) stays local and gitignored.

**Output:** a one-paragraph summary of what changed and any contradictions found.
