---
name: allergy-sheet
description: Keep a one-page dietary and allergy sheet for the current guests, kept only on the host's machine. Use when the host says "add an allergy", "guest is coeliac", "dietary sheet for this week", "who can't eat what", "update the allergy list", "clear last week's guests". NOT for menu planning (→ chalet-menu-plan) or handover notes (→ guest-handover-notes).
---

# Allergy sheet

1. Maintain `.local/chalet/allergies.md`: one table of guest first name or initial, the need (allergy, intolerance or preference), severity (life-threatening or not) and what to avoid. Ask the guest or booking contact if severity is unclear; treat unknown as serious.
2. Print a one-page version for the kitchen wall with serious allergies in bold at the top and cross-contamination reminders.
3. On clear-out day, delete the previous group's rows after the host confirms.
4. This sheet is not medical advice: for any doubt, the host asks the guest.

## Guest data stays local
Guest names, allergies and dietary needs are personal and often health data. Never write them to a brain or any folder that syncs to GitHub. Keep them only in `.local/chalet/` inside the AIOS folder, and before writing check `.gitignore` lists `.local/`; add it if not. Delete a guest's details at the end of their stay unless the user asks to keep them.

## Verify before returning
Serious allergies are first and bold; the file sits under `.local/` and `.gitignore` lists it.
