---
name: pack-builder
description: Use when the owner says "build a new pack", "make a plugin for a sector", "add a pack for this kind of business", "new Sturdy Ai pack", or "check my packs against the rules". Starts from Anthropic's plugin creator, then enforces the naming, layer and generic-examples rules and runs the saved checker. NOT for editing one skill inside an existing pack (edit the file) or for installing a pack (use update).
---

# Pack builder

Builds a new Sturdy Ai pack so it fits the architecture. Anthropic's plugin creator does the generic scaffolding; this skill adds the house rules on top.

1. Decide the tier with the owner: **Business** add-on (for people who run a business), **Work** add-on (by job type, for employees) or **Personal** add-on (by life situation). Ask which one and which sector, job or situation. A new Area is rare: confirm it is not an add-on.
2. Run a buy-versus-build scan first: what do existing tools in this field already do well? Keep only what they do not: usually the owner's own voice, judgement and paperwork. Write the findings in the pack README under "What it does not replace".
3. Start the scaffold with the plugin creator (`/plugin-dev:create-plugin`) if it is installed. Then apply these rules:
   - **ID** `sturdy-ai-<word>`; **displayName** `Sturdy Ai · <Word>`; never change an ID once shipped.
   - **Description** begins with the tier: `Business add-on:`, `Work add-on:` or `Personal add-on:`, then who it is for and what it does.
   - **Dependencies:** `sturdy-ai-foundation` and the Area for its tier (Business, Work or Personal), written out in full.
   - **Three to five skills**, each with a distinct name and distinct trigger phrases: no phrase may appear in any other skill in any pack or in the owner's own local skills. Every description has "Use when" and "NOT for (→ other-skill)".
   - **Generic examples only:** `name@example.com`, "Example Ltd", `+44 7700 900123`, `020 7946 0123`, `/Users/you/...`, `<your-api-key>`. No real client names, no personal data. Never use the terms the checker bans (retired product names and one banned word).
   - **Guards:** a Work pack carries the employer-data guard (healthcare adds the patient-data guard). A pack that holds a third party's data (a child, a person cared for, guests) keeps it under `.local/` and checks `.gitignore`.
   - **Licence:** `"license": "PolyForm-Shield-1.0.0"`, with LICENSE and NOTICE copied into the plugin folder, an icon and a README with a plain one-paragraph summary and a "Needs" section.
4. Register the plugin in `.claude-plugin/marketplace.json` and bump the version of anything changed.
5. Run the checker: `python3 "${CLAUDE_SKILL_DIR}/scripts/check-packs.py" <marketplace_root> --local <path to your own skills folder>`, then `claude plugin validate` on the marketplace and the new plugin. Fix every ERROR and read every WARN.
6. Add a line to the architecture page and the log. Push to the test channel only; promotion to the client channel is the owner's own decision.

## Verify before returning
The checker prints PASS, `claude plugin validate` passes, and no skill name or trigger phrase is shared with another pack or the owner's local skills.
