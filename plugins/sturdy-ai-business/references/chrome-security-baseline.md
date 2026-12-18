# Chrome security baseline for a Google Workspace

Claude follows this page when it sets up or reviews a business's Google Workspace, when the owner asks to harden Chrome, and in the quarterly access review. It is one short set of Chrome settings, applied once in the Admin console, that every browser signed in with a work account then picks up on every computer and phone.

**What this page is not:** it does not make the business certified, and nothing Claude writes may say so. These settings line up with the Cyber Essentials controls and ISO 27001 habits (§ 7). A certificate only comes from an assessor.

Plugin-owned: this page ships inside the Business plugin and changes with it. Google Workspace only for now; a Microsoft 365 business needs the same settings as Edge policies and is not covered here yet.

## 1. Where and how wide

- **Admin console › Devices › Chrome › Settings › User and browser settings**, on the **top organisational unit**, so every person in the business gets it and nobody is missed.
- **Identical in every Workspace the owner runs.** An owner with two businesses applies the same table to both, so a browser behaves the same whichever work profile is open.
- It reaches only Chrome profiles signed in with a work account on that domain. A person's personal profile is untouched, which is right: each identity keeps its own Chrome profile.
- Labels in the console shift over time. If a name below isn't where you expect, type it into the settings search box at the top of the page.

## 2. The baseline

| Setting | Value | Why |
|---|---|---|
| Chrome management for signed-in users | Apply all user policies when users sign into Chrome | Without this, nothing below reaches a browser |
| Chrome on iOS | Apply supported policies to users signed in on iOS | Phones get the same protection |
| Safe Browsing protection | **Enhanced protection**, users can't override | Blocks phishing and malware sites in real time |
| Download restrictions | Block malicious downloads | Stops known-bad files before they land |
| Password leak detection | Enable | Warns when a saved password shows up in a breach |
| Third-party cookie blocking | Disallow third-party cookies (first-party cookies stay) | Cuts cross-site tracking. **Never "block all cookies"**: it breaks Google sign-in and any site's own cookies (§ 5) |
| HTTPS-Only Mode | Force enable | Every page loads over an encrypted connection, or Chrome warns first |
| HTTP allowlist | `localhost`, `127.0.0.1`, `[::1]`, `[*.]localhost`, `[*.]local`, `[*.]test` | Local development servers still load (§ 3) |
| DNS-over-HTTPS | Enable, with insecure fallback | Encrypted lookups where the network allows, never a broken connection where it doesn't |
| Privacy Sandbox prompt | Don't show | No consent prompt to click through |
| Ad topics | Disable | No interest profile built from browsing |
| Site-suggested ads | Disable | Same |
| Ad measurement | Disable | Same |
| Fingerprinting protection | On in Incognito | Harder to track in private windows |
| Metrics reporting | Disable | Less browsing data sent to Google (data minimisation) |
| URL-keyed anonymised data collection | Never | Same |
| Relaunch notification | Force relaunch, period **7 days** | Chrome updates itself but only applies an update on restart; this keeps every browser inside Cyber Essentials' 14-day patching window |

**Left unset on purpose:** Do Not Track. Sites ignore it, and turning it on makes a browser easier to fingerprint. Anything not in the table stays at Google's default.

## 3. Developer exemptions

HTTPS-Only Mode would block local development servers, so the HTTP allowlist above exempts the loopback addresses and the reserved local names (`.localhost`, `.local`, `.test`). Nothing public goes on that list. Cloudflare preview sites (`*.workers.dev`, `*.pages.dev`) are already served over HTTPS and need no exemption.

## 4. Who applies it, and how

- **By hand, in the Admin console, by a super admin signing in with a passkey.** Where the business has a separate admin-only login, use that one: admin accounts are for admin work only (Cyber Essentials).
- Claude may open the pages and fill the settings in Claude in Chrome, in the business's Chrome profile, after reading the signed-in email on myaccount.google.com. The owner is present for the passkey and says yes before each **Save**. If Chrome can't do a step, Claude hands the owner the exact click list instead.
- **No admin-scoped tokens in any cloud environment or repo.** Chrome policy is not automated today. If it ever is, it gets one key scoped to the Chrome Policy API only, held in that business's own environment secrets, created with the owner's OK.

## 5. Site analytics and cookies

Third-party cookies are blocked, first-party cookies are not. A business that keeps its own visits out of its website analytics should do it with a first-party cookie set on its own site (for example by visiting the site once with a flag such as `?internal=on`, once per browser profile per device). That cookie survives this baseline; anything that depends on a third-party cookie does not.

## 6. Check it worked, and keep the evidence

1. On a computer signed in to a work profile, the owner opens `chrome://policy`, presses **Reload policies** and checks the settings above show with status OK. `chrome://management` should say the browser is managed. (Claude in Chrome can't open `chrome://` pages and computer use sees browsers read-only, so this step is the owner's, and every change goes through the Admin console, never the browser's own settings.)
2. Google sign-in still works, a local development server on `http://localhost` still loads, and a plain `http://` public site is upgraded or warns.
3. Take a dated screenshot of each Admin console settings page and keep it in the business brain's compliance evidence folder (for example `brains/<business>/outputs/compliance/`). Log the date applied in the brain.
4. At each quarterly access review, recheck the page against this table and take fresh screenshots.

## 7. How it maps to the frameworks

| Framework | Control | Settings that serve it |
|---|---|---|
| Cyber Essentials | Secure configuration | The whole table, applied centrally |
| Cyber Essentials | Malware protection | Enhanced Safe Browsing, download restrictions |
| Cyber Essentials | Security update management | Forced relaunch within 7 days |
| Cyber Essentials | User access control | Super admin with a passkey; admin login for admin only |
| ISO 27001 (Annex A) | 8.9 Configuration management | One baseline, recorded, with dated evidence |
| ISO 27001 (Annex A) | 8.7 Protection against malware, 8.23 Web filtering | Safe Browsing, download restrictions, HTTPS-Only |
| UK GDPR | Data minimisation | Metrics, URL-keyed collection and ad features off |

Saying "we follow Cyber Essentials controls" is fine when it's true. Saying "certified" is not, until an assessor says so.
