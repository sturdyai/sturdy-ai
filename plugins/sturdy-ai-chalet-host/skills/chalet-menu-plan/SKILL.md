---
name: chalet-menu-plan
description: Plan a week of chalet meals and a matching shopping list for a given group size and dietary needs. Use when the host says "plan the week's menu", "dinner menu for eight guests", "shopping list for the week", "ideas for a vegetarian night", "breakfast and afternoon tea plan". NOT for the allergy record itself (→ allergy-sheet), handover notes (→ guest-handover-notes) or the CV (→ season-cv-pack).
---

# Chalet menu plan

1. Ask the group size, number of nights, who is vegetarian, vegan, gluten-free or allergic (counts and types only), the kitchen kit and the shop trip day. Read `.local/chalet/allergies.md` if it exists; never copy it elsewhere.
2. Plan breakfast, afternoon cake, a three-course dinner and an easy lunch for each day, varying cooking methods and keeping one prep-ahead dish per night. Flag every dish that contains a major allergen.
3. Produce the shopping list grouped by aisle with quantities scaled to the group, a prep timeline for each evening and the stock already on hand.
4. Save the plan under `.local/chalet/menus/`.

## Guest data stays local
Guest names, allergies and dietary needs are personal and often health data. Never write them to a brain or any folder that syncs to GitHub. Keep them only in `.local/chalet/` inside the AIOS folder, and before writing check `.gitignore` lists `.local/`; add it if not. Delete a guest's details at the end of their stay unless the user asks to keep them.

## Verify before returning
Every listed allergy is covered by a safe dish or a safe swap; quantities scale to the group; nothing synced to a brain.
