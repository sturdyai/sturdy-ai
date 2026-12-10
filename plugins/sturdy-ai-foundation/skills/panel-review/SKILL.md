---
name: panel-review
description: Review a draft with a panel of persona sub-agents before you see it, fix what two or more raise, then rerun once. Use on "review this with the panel", "would a buyer believe this", "run the personas on it", "panel review", "does this land", or before any copy, script, post, outreach message or proposal goes out. NOT for code or plans.
---
# Panel review — persona sub-agents before you see it

## Inputs
- Draft path or inline text
- Audience descriptor (who this is actually for; if not given, ask once)
- Acceptance criteria, if any

## Steps

1. **Dispatch the core panel in parallel.** With the Agent tool, launch `reviewer-beginner`, `reviewer-skeptic` and `reviewer-audience` in one batch (`subagent_type` = the agent name, `model: sonnet`, `effort: medium`), each given the same draft, audience and criteria. Add `evidence-checker` whenever the draft cites sources, statistics or numbers.
2. **Cluster the issues.** An issue raised by two or more reviewers, or any factual issue from `evidence-checker`, is a **MUST**. A note from one reviewer is a **MAY** (a taste call).
3. **Apply the fixes.** Fix every MUST and the strongest MAYs. Fixing stays in the main chat; never delegate it.
4. **Rerun the panel once** on the revised draft.
5. **Return** the revised draft plus two short lists: **What changed**, and **What the panel still flags (your call)**.

## Verify before returning
Every MUST from pass 1 is either resolved or listed under "your call", and pass 2 has fewer MUSTs than pass 1. Keep both sets of panel output as evidence.

## Never
- Accept every note: taking all of it makes the draft worse.
- Let the panel rewrite the draft: reviewers flag, the main chat fixes.
- Skip the second pass: one pass is not verification.
- Run this on code or a plan.
