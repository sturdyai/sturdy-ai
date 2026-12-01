---
name: collector-reply
description: Use when an email, DM or message comes in from a collector, gallery, interior designer or buyer asking about a work, and the artist says "draft a reply", "reply to this enquiry", "someone's asked about a painting", "collector email", "answer this collector", or pastes an enquiry. Drafts a reply in the artist's voice from the works catalogue, asks for any missing detail, and saves it as a Gmail draft when Gmail is connected. Never sends. NOT for social captions (→ make-post).
---

# Collector reply

A collector writes. This drafts a first reply for the artist to read, change and send themselves.

**Never send anything. Never mention AI, automation, an assistant or software in a reply.** It must read as the artist, writing personally.

**First read `os/context/artist.md`** (run `/sturdy-ai-artist:artist-setup` if missing), then `<voice>`.

## Steps
1. **Read the enquiry.** Who is asking (private collector, interior designer, gallery), which work, and what they want (availability, size, medium, price, a studio visit, a commission, provenance).
2. **Find the work** in `<catalogue>`. Unclear match: ask which work before drafting.
3. **Facts you may state:** title, year, medium, size, status as published, and a line or two of the story in their own words. Anything marked `[ask the artist]` is unknown.
4. **Questions for the artist first**, only for what the reply needs and the catalogue lacks. For availability or price, always ask: is it available, and via whom (direct or a gallery)? What price or range may be quoted (they decide, every time)? Size and medium if unknown. Anything to add (framing, viewing, a studio visit)?
5. **Draft the reply:**
   - Thank them by name, warmly and specifically.
   - Answer only with known facts. Unknown: a visible bracket such as `[<first_name>: size and medium]`; never write around it.
   - Where it helps, one line of the story in their own words.
   - **Price and availability** only if given in this conversation; otherwise say they will come back personally, bracketed. Never quote a price from memory.
   - Offer a next step they can actually do (a call, a viewing, more photographs); unsure → bracket it.
   - Sign off with `sign_off`, then `first_name`. Match the sender's formality; 80 to 160 words is usual.
   - British English, no em dashes, no hype words ("stunning", "investment", "rare opportunity"), no emoji.
6. **Save the draft:** Gmail connected (`os/connections.md`): a Gmail **draft** reply in the same thread, subject "Re: <their subject>", brackets left in: "Saved as a draft in Gmail. I have not sent it." Not connected: save to `<brains.business>/outputs/drafts/collector-replies/YYYY-MM-DD-<sender>.md` and show the text.
7. **Two lines to the artist:** what the draft says, and what to fill in before sending. Never call it ready while brackets remain.

## Sensitive works
For anything in `sensitive_works`, or where the subject is a real, vulnerable person: no sales reply. Draft a short, courteous holding reply and ask how they want to handle it.

## Rules
- Never send, forward, schedule or archive. Drafts only.
- Never reveal another collector's name, a price paid, or private commission terms.
- Never copy anything commercial from Sturdy Ai into a reply.
- Never promise delivery dates, framing, shipping, certificates or loans they have not stated.
- Keep the thread's recipients as they are.
- Spam, a request for money or phishing: no draft; say why.
