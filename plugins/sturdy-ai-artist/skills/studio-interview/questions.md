# Studio interview: the questions

One at a time, in this order. Soften the wording to what they have already told you. Skip any they have answered elsewhere. Each line: `id | question | where the answer goes`.

Destinations are wiki pages inside a brain (`studio` = `brains/studio/wiki/`, `business` = `brains/business/wiki/`, `content` = `brains/content/wiki/`, `personal` = `brains/personal/wiki/`). Create a page from that brain's `_page-template.md` if it does not exist yet.

## Progress file header (create `os/context/interview-progress.md` with this if missing)
```
---
type: progress
---
# Interview progress
Which questions are finished. Never put answers here.
id | status | date | filed in
```

## 1. You and your practice
- `p1` | "Tell me in your own words: what do you do, and for whom?" | studio `practice.md` (heading: In their words), and the "Who they are" lines of `CLAUDE.md`
- `p2` | "How did you come to painting? What's the short version of the story?" | studio `practice.md` (heading: How they came to it)
- `p3` | "What draws you to portraits, and what draws you to landscapes? Do they feel different to paint?" | studio `practice.md` (heading: Portraits and landscapes)
- `p4` | "Walk me through how a painting gets made, from first idea to finished. What do you do first, and what do you use?" | studio `process-and-materials.md`
- `p5` | "Which painters or places do you keep coming back to for inspiration?" | studio `influences.md`
- `p6` | "Which painting are you proudest of so far, and why?" | studio, that work's page, plus a line in `practice.md`

## 2. The works
- `w1` | "Is there a series or a body of work you think of as belonging together?" | studio `series.md`
- `w2` | "Is anything half-finished, or planned and not yet started, that you are excited about?" | studio `active-work.md`
- `w3` | "Which works are in a collection or on loan right now, and which are still with you?" | business `where-the-works-are.md` (do not guess; mark gaps `[ask the artist]`)
- `w4` | "Are there titles, sizes or dates on your works you'd like me to keep exactly as you say them?" | studio `naming-and-sizes.md`

## 3. Collectors
- `c1` | "Who tends to buy your work? Tell me about a typical collector, without names if you prefer." | business `collectors.md`
- `c2` | "How do people usually find you?" | business `how-people-find-me.md`
- `c3` | "What do collectors most often ask you?" | business `collectors.md` (heading: Common questions)
- `c4` | "Is there a collector relationship you're particularly happy with? What made it work?" | business `collectors.md`

## 4. Galleries, shows and commissions
- `g1` | "Which galleries or dealers do you work with now, and what is each relationship like?" | business `galleries-and-shows.md`
- `g2` | "Is there a gallery, show or prize you would love to have next?" | business `galleries-and-shows.md` (heading: Wishes)
- `g3` | "How do commissions usually start, and how do you like them to go?" | business `commissions.md`

## 5. Pricing (remember only; never quote)
- `m1` | "How do you decide what a painting costs? A formula, a feel, the gallery's call?" | business `pricing-approach.md`
- `m2` | "Do you ever give discounts, or take payment in stages? What are your rules?" | business `pricing-approach.md`
- `m3` | "What would you never want me to say about price in a message?" | business `pricing-approach.md` (heading: Never say)

## 6. The next year
- `n1` | "Picture a really good year from now. What has happened?" | business `goals.md`
- `n2` | "What is the one thing you most want to get done in the next three months?" | business `goals.md` and `active-work.md`
- `n3` | "Is there a number, such as sales or shows, you'd like to hit?" | business `goals.md`

## 7. What you hate doing
- `d1` | "What jobs around the painting do you put off or dislike most?" | business `what-i-dislike-doing.md`
- `d2` | "If a helper took one job off you tomorrow, which would you pick?" | business `what-i-dislike-doing.md` (and the "Candidate to automate" line in `os/decisions/log.md`)
- `d3` | "How much time do you reckon admin takes in a normal week?" | business `what-i-dislike-doing.md`

## 8. Voice and social
- `v1` | "When you write about your work, what does it sound like? Any words you'd never use?" | content `voice-notes.md`
- `v2` | "Which accounts or posts do you like, or wish you'd written?" | content `voice-notes.md`
- `v3` | "What would you like people to feel when they see your Instagram?" | content `social-aims.md`
- `v4` | "Is there anything you'd rather not post about?" | content `social-aims.md` (heading: Off limits)

## 9. Working with this assistant
- `a1` | "How do you like to be helped? Short answers, or more detail? Morning or evening?" | `CLAUDE.md` "Who they are" (one line), and content `voice-notes.md` if it is about tone
- `a2` | "Is there anything you'd like me to keep strictly private, on your Mac only?" | personal `privacy-notes.md` (if `brains/personal/` exists; otherwise hold it back)
- `a3` | "Last one for now: is there anything I should know about you that I haven't asked?" | wherever it belongs; ask them if unsure
