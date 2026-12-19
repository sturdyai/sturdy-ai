# Accounts and sign-in: keep everything separate

Two rules sit under every Sturdy Ai AIOS. Claude follows them whenever a tool, account or login comes up, and setup reads them to you once.

## 0. Before setup: get your accounts ready

Do these first. Everything else depends on them.

**Personal use only** (no business of your own, whether you have a job, are between jobs or not working): you don't need a company domain or Google Workspace. Use your own personal Google account (Gmail is fine) for everything, sign up to Claude with that same personal email on your own paid plan, and have one Chrome profile, **Personal** (plus one per employer if you have a job). Skip steps 1 and 4. If you start a business later, it gets its own accounts then, and your Claude account stays as it is. Checklist page with ticks: https://claude.ai/artifact/5mpphhC8UXRvwXuZQNXKZD ("Get your accounts ready · Sturdy Ai").

1. **One work Google account per person** on the company's own domain (Google Workspace: Directory → Users), never a shared login. A shared address like `hello@` or `info@` becomes a **Google Group** (Directory → Groups) that delivers to everyone who needs it; nobody signs in to it.
   Then a super admin applies the Chrome security baseline once at the top of the Admin console (Devices › Chrome › Settings), behind a passkey: the Sturdy Ai · Business plugin's `references/chrome-security-baseline.md`.
2. **A Claude account on each person's work email**, on their own paid plan. Claude can't change an account's email address later, so anyone signed up with a personal or shared address starts a fresh account (export the old one's data first, then cancel its plan).
3. **One Chrome profile per identity**: Personal (their own Google account), one per business they run, and one per employer if they have a job (a job plus two businesses is four profiles). Each profile is named plainly after its identity (`Personal`, the company name, the employer's name), shows the person's own name and photo underneath, has its own theme colour (the brand colour for a business or employer, their own pick for Personal), is signed in to that identity's Google account only, has Claude in Chrome added, and is where that identity's sites are signed in. Tick **Show on startup** in Chrome's profile picker so it asks which identity each time. Claude in Chrome then always acts as the right identity, and tabs never mix. Profile labels and device IDs can swap, so before every Chrome task Claude reads the signed-in email on myaccount.google.com (`browser-pick`).
4. **The standard stack's accounts:** sign up to each tool the business needs from `recommended-stack.md` (Core, plus Business for a company), on the business's own Google account, with billing and a passkey or 2FA set. Accounts only: connecting them to Claude happens in setup.
5. **Plugins:** in the Claude app, Customize → Plugins → Add marketplace → the plain `sturdyai/sturdy-ai` with **Sync automatically** on. That one install also serves the desktop app's Code tab. Claude Code in a terminal uses `sturdyai/sturdy-ai#stable` (setup handles it). The tools' own plugins (Cloudflare, ElevenLabs and the rest) come in setup, by one rule: Anthropic's store first, the maker's own repo only if the store hasn't got it (`recommended-stack.md`, "Adding a tool to Claude"). Claude can't press Install on your account for you: setup names each plugin and connector, and you press **Install** or **Connect** on the Plugins page and sign in. That's usually 3 or 4 Install clicks plus the sign-ins. Claude never installs them on your Mac alone, because a local copy doesn't reach claude.ai or cloud sessions.

## 1. One account per business, and per person

**Each business gets its own account on every platform, and so does your personal life.** That covers Google Workspace (or Microsoft 365), Cloudflare, ElevenLabs, Stripe, the domain registrar, the CRM and everything else. A second business means a second set of accounts, even on a platform you already use.

**Each person gets their own login and their own AIOS.** Co-founders and colleagues never share a Claude account, an email login or a password.
- Each person pays for their own Claude plan, and has their own personal AIOS repo and their own Claude projects.
- The company AIOS repo is shared through the company's GitHub organisation: each person is a member there with their own GitHub login.
- In business tools, invite each person as their own user, with their own role. Don't share one login.

**Why:** if one account is lost, hacked or sold, the damage stops there. Billing, data and access follow the business, so a company can be sold, wound down or handed over without untangling your personal life from it. Each person's history, memory and settings stay their own. It is also how the AIOS routes facts: one repo per area, one register of accounts per repo (`os/connections.md`).

**Already mixed?** Don't fix it all at once. When a tool comes up, Claude flags it ("this business runs on your personal Cloudflare") and offers to move it once you have the right account.

## 2. How to sign in

1. **Use "Sign in with Google" every time**, with that area's own Google account (the business one for business tools). Don't mix Apple and Google logins on one site. If you do use Apple, choose **Share My Email**, never **Hide My Email**: a hidden relay address means signing in with Google later, or on another device, creates a second, empty account.
2. **Turn on passkeys** (Face ID or Touch ID) wherever a site offers them, then remove weaker two-step options such as text-message codes if the site lets you. Passkeys can't be phished, and an account is only as strong as its weakest way in.
3. **Password plus a 2FA code only as a last resort**, when Google sign-in isn't offered. Save both in Apple Passwords (or your password manager), which holds passwords, 2FA codes and passkeys in one place.
4. **Moving an old account over to Google:** sign in the old way, open Account settings, check your real Google email is listed, choose "Connect Google" if offered, test it, then remove the old Apple sign-in.
5. **Protect the Google account itself with a passkey** (g.co/passkeys) instead of a password or text codes: everything else signs in through it.

Claude never types a password, code or card, and never signs up for you. You do the clicks; Claude tells you which account to use and records the result (account, sign-in method) in `os/connections.md`.
