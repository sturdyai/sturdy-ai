---
name: browser-pick
description: Use before any browser step to pick Claude in Chrome or the built-in browser, and to prove which Chrome profile is live from its signed-in Google email before acting. Use on "which browser should you use", "use Chrome for this", "which profile is that", "are you in the right profile", or any task that signs in, changes an account setting or may ask for a passkey. NOT for driving the browser itself (→ Anthropic's chrome-browser or built-in-browser skills) or for choosing an API, CLI or MCP route (→ connect).
---

# Browser pick

Outcome: browser work runs in the right browser and as the right identity, first time. A browser is the last route, after the script, CLI and MCP (see `/sturdy-ai-foundation:connect`).

## 1. Pick the browser

| The job | Use |
|---|---|
| Anything signed in: account or admin settings, billing, OAuth consent, or any site that may ask for a passkey, security key or "confirm it's you" | **Claude in Chrome**, in that identity's profile (step 2) |
| Public pages, docs, research, read-only look-ups, or the owner's own site on localhost | **Built-in browser** |
| Chrome is offline (no browser listed) | Built-in browser only if no sign-in or passkey is likely; otherwise ask the owner to open that Chrome profile and carry on with other work |
| claude.ai Settings, Customize, connectors, plugins or billing | Neither can act there: give the owner a short numbered click list with the direct link |

**Claude in Chrome.** For: the owner's real sign-ins, passkeys and device checks; one profile per identity. Against: profile labels ("Browser 1") and device IDs can swap, so every task needs the step 2 check; blocked on claude.ai settings pages; needs the owner's computer and that profile open.

**Built-in browser.** For: always there in the Claude app; the owner can watch and take over; no profile mix-ups; fine for public pages. Against: can't answer passkey or "verify it's you" prompts; its sign-ins come from a cookie import that holds one identity at a time and replaces the last, so import the right identity's cookies before each signed-in job.

If a passkey or "verify it's you" prompt appears in the built-in browser, switch to Chrome in the matching profile. Don't retry.

## 2. Prove the Chrome profile (every Chrome task, no exceptions)

Labels and device IDs are not a map: both have swapped between sessions. The only proof is the signed-in Google email, because each profile is signed in to one identity's account only (`os/references/accounts-and-sign-in.md`).

1. List the connected browsers.
2. For each one: select it, open a new tab at `https://myaccount.google.com/`, read the page text (the email sits under the name), close the tab. A sign-in page instead means that profile has no Google account: don't use it.
3. Map each device to its identity by that email. Any identity with no matching device is offline: say which, and never guess it from a label or an old note.
4. Select the device for the job's identity. Check myaccount again straight before the first step that changes anything, as a selection can drop. A wrong email means stop.
5. Say in the reply which email the work ran as.

Never save a label or device ID as the mapping in memory or notes: save the rule, not the map.

## Hard rules

- Never type a password, passkey or code: the owner does that in the browser.
- One identity per task. Work for two identities is two checks, one per profile.
