---
name: guest-handover-notes
description: Write a short handover note between hosts or for the next week's arrivals: who is coming, what worked, what needs fixing and what is in stock. Use when the host says "handover notes", "what to tell the next host", "weekly changeover summary", "note for the incoming guests' welcome", "end of week handover". NOT for menus (→ chalet-menu-plan), allergies (→ allergy-sheet) or the season CV (→ season-cv-pack).
---

# Guest handover notes

1. Ask what happened this week: arrivals and departures, what guests loved, anything broken, stock low, requests for next time. Use first names or initials only in the note and delete them after the stay.
2. Write one page: this week in three lines, what to restock, what to fix, house tips (boiler, hot tub, ski room), and one thing to repeat. Keep the tone friendly and practical.
3. Offer a short welcome message for the next group built from the same facts, with no private details.
4. Save under `.local/chalet/handover/`, not in a brain.

## Guest data stays local
Guest names, allergies and dietary needs are personal and often health data. Never write them to a brain or any folder that syncs to GitHub. Keep them only in `.local/chalet/` inside the AIOS folder, and before writing check `.gitignore` lists `.local/`; add it if not. Delete a guest's details at the end of their stay unless the user asks to keep them.

## Verify before returning
No guest surname or health detail in the note; stock and fixes each have an owner or date.
