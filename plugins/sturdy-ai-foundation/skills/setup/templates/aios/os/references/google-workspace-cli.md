# Google Workspace CLI (`gws`) reference

Connection reference for the **Google Workspace CLI** — the `gws` command-line tool. This is the *connection doc* for the entire Google side of the Sturdy Ai stack: one CLI covering **Gmail, Calendar, Drive, Docs, Sheets, Slides, Chat, Meet** and every other Workspace API. When a call fails and you work out why, fix it here so the same mistake never bites twice.

> **Why this is the single biggest unlock for a Google-based stack:** `gws` is built dynamically from Google's Discovery Service, so it exposes *every* Workspace API method through one consistent grammar. Every response is structured JSON — agent-friendly out of the box. One auth flow, one tool, the whole of Workspace. Replace a drawer full of bespoke API scripts with this.
>
> Official docs: **https://github.com/googleworkspace/cli** (cite this; it is the source of truth for command shape and auth).

---

## Connection

| | |
|---|---|
| **Tool** | `gws` (npm package `@googleworkspace/cli`, written in Rust) |
| **Install** | `npm install -g @googleworkspace/cli` (Node 18+) — or `brew install googleworkspace-cli`, or a pre-built binary from GitHub Releases |
| **Auth model** | **OAuth 2.0** (no static API key in `.env`). One-time `gws auth setup`, then `gws auth login` |
| **Backing project** | A **Google Cloud project** supplies the OAuth client. `gws auth setup` can create it for you (needs `gcloud`), or set it up manually in the Cloud Console |
| **Output** | Structured **JSON** on stdout — pipe to `jq`. Errors go to stderr; exit code `1` on API error |
| **Config dir** | `~/.config/gws` (override with `GOOGLE_WORKSPACE_CLI_CONFIG_DIR`) |

**Where credentials live** (this is the answer to "no API key — so where's the secret?"):
- Tokens are **encrypted at rest (AES-256-GCM)**. The encryption key sits in your **OS keyring** (macOS Keychain on a Mac), *not* in a plaintext file.
- File-backed fallback: set `GOOGLE_WORKSPACE_CLI_KEYRING_BACKEND=file` and the key lands at `~/.config/gws/.encryption_key`.
- **Nothing goes in `.env` by default** and nothing goes in any brain. `connections.md` records *that* Google is wired — never the token.

**Optional env vars** (only when you need to override the default keyring flow — e.g. CI, servers, service accounts):
```
GOOGLE_WORKSPACE_CLI_TOKEN=            # pre-obtained OAuth2 access token (highest priority; e.g. from gcloud)
GOOGLE_WORKSPACE_CLI_CREDENTIALS_FILE= # path to OAuth credentials JSON (user OR service account)
GOOGLE_WORKSPACE_CLI_CLIENT_ID=        # OAuth client id (alternative to client_secret.json)
GOOGLE_WORKSPACE_CLI_CLIENT_SECRET=    # paired with CLIENT_ID
GOOGLE_WORKSPACE_CLI_CONFIG_DIR=       # override config dir (default ~/.config/gws)
GOOGLE_WORKSPACE_PROJECT_ID=           # GCP project id for quota/billing
GOOGLE_WORKSPACE_CLI_LOG=gws=debug     # stderr log level (off by default)
```
These belong in this AIOS only (gitignored) — never in a brain.

---

## 🔑 Connect (plain English — for the setup wizard)

Google needs **no key to paste** — it's a secure browser sign-in (OAuth).

1. When I prompt you, run the login — a browser opens.
2. Sign in to your Google account and approve access (Drive, Gmail, Calendar).
3. Done — I'll confirm it works.

*(First-time setup may need a one-off Google Cloud project; I'll walk you through it if so.)*

---

## OAuth setup flow (do this once)

### Fast path — `gcloud` is installed
```bash
gws auth setup     # one-time: creates a Cloud project, enables the APIs, runs first login
gws auth login     # subsequent scope selection + login
gws drive files list --params '{"pageSize": 5}'   # smoke test
```

### Manual path — no `gcloud`, or you want explicit control
1. **Create / pick a Google Cloud project** at https://console.cloud.google.com/.
2. **Configure the OAuth consent screen** (Credentials → OAuth consent screen):
   - App type: **External** (testing mode is fine).
   - **Add yourself under Test users → Add users.** This is the step everyone forgets — see gotchas.
3. **Create an OAuth client** (Credentials → Create credentials → OAuth client ID, Desktop app). Download the `client_secret.json`, or feed it via `GOOGLE_WORKSPACE_CLI_CLIENT_ID` / `GOOGLE_WORKSPACE_CLI_CLIENT_SECRET`.
4. **Enable the APIs** you'll use (Drive, Gmail, Calendar, Sheets, Slides, Docs, Meet) for that project.
5. Run `gws auth login`. It opens a browser, you consent, encrypted credentials are saved.

### Standard scope set: every profile, same list
Every `gws` profile in this AIOS (one per Google account: the business, personal life, any other company) carries **the same standard set**. Always pass it with `--scopes`: a bare `gws auth login` silently drops Contacts, Meet and Gmail settings.
```bash
STANDARD="https://mail.google.com/,https://www.googleapis.com/auth/gmail.settings.basic,https://www.googleapis.com/auth/gmail.settings.sharing,https://www.googleapis.com/auth/calendar,https://www.googleapis.com/auth/drive,https://www.googleapis.com/auth/documents,https://www.googleapis.com/auth/spreadsheets,https://www.googleapis.com/auth/presentations,https://www.googleapis.com/auth/forms.body,https://www.googleapis.com/auth/contacts,https://www.googleapis.com/auth/tasks,https://www.googleapis.com/auth/meetings.space.created,https://www.googleapis.com/auth/meetings.space.readonly,https://www.googleapis.com/auth/meetings.space.settings,https://www.googleapis.com/auth/analytics,https://www.googleapis.com/auth/analytics.edit,https://www.googleapis.com/auth/webmasters,https://www.googleapis.com/auth/tagmanager.edit.containers,https://www.googleapis.com/auth/tagmanager.edit.containerversions,https://www.googleapis.com/auth/tagmanager.publish,openid,https://www.googleapis.com/auth/userinfo.email"
gws auth login --scopes "$STANDARD"
```
22 scopes: Gmail with settings (signatures, filters), Calendar, Drive, Docs, Sheets, Slides, Forms, Contacts, Tasks, Meet, Analytics, Search Console and Tag Manager. That sits just under the ~24 where Google starts refusing a bundle (see gotchas); if a grant dies with "Something went wrong", drop the Meet trio first. The owner may trim the set at setup (least access); whatever they pick becomes the set for **every** profile, so the profiles never drift apart. Never the `recommended` preset: it pulls 85+ scopes and fails.

**Extras, per profile, only where needed.** An API outside the set (for example the Places API for a lead-finding job) goes on the one profile whose job calls it: enable it on that profile's existing Google Cloud project and add only its scope there, or, if it takes an API key, restrict that project's one key to it. Never a second project, OAuth client or login for it (reuse before you add). Record each extra in `os/connections.md` against that profile, with the job that needs it.

---

## The command model (the mental model)

`gws` has **two layers**, both worth knowing:

**1. Discovery methods — the full API surface.** Every Workspace API method maps to:
```
gws <service> <resource> <method> --params '{<URL/query params>}' --json '{<request body>}'
```
- `--params` carries path + query parameters (ids, ranges, page sizes) as JSON.
- `--json` carries the request body for creates/updates.
- Mirrors Google's REST API 1:1, so the official API docs tell you exactly which fields go where.

**2. `+helper` commands — ergonomic shortcuts** for the common stuff, so you don't hand-build request bodies:
```
gws gmail +send --to name@example.com --subject "Hi" --body "..."
```

Useful global flags:
| Flag | Does |
|---|---|
| `--page-all` | Auto-paginate, stream results as NDJSON (pipe to `jq`) |
| `--dry-run` | Print the request that *would* be sent — preview before you mutate |
| `--upload ./file` | Attach a local file to an upload method |
| `gws schema <method>` | Introspect a method's request/response schema, e.g. `gws schema drive.files.list` |
| `gws <service> --help` | List that service's Discovery methods **and** `+helpers` together |

---

## Common commands per service (copy-paste)

### Drive — search & read
```bash
# 10 most recent files
gws drive files list --params '{"pageSize": 10}'

# Search by name + type (Drive query syntax in q)
gws drive files list --params '{"q": "name contains '\''Q2'\'' and mimeType='\''application/pdf'\''", "pageSize": 25}'

# Stream every match as NDJSON, pull just the names
gws drive files list --params '{"pageSize": 100}' --page-all | jq -r '.files[].name'

# Upload a local file (helper handles metadata)
gws drive +upload --file ./report.pdf
```

### Gmail — triage, read & send
```bash
# Unread inbox summary (sender, subject, date)
gws gmail +triage

# Search threads (standard Gmail search operators)
gws gmail users messages list --params '{"userId": "me", "q": "is:unread newer_than:2d"}'

# Read one message
gws gmail users messages get --params '{"userId": "me", "id": "<MESSAGE_ID>"}'

# Send / reply (reply handles threading automatically); add --draft to save instead of sending
gws gmail +send  --to alice@example.com --subject "Hello" --body "<p>Hi there</p>$SIG" --html
gws gmail +reply --message-id <MESSAGE_ID> --body "<p>On it, sending the deck over.</p>$SIG" --html
```
**Signature:** `gws` never adds the Gmail signature. Read it once per send-as address and append it to an HTML body, as above: `SIG="<br>$(gws gmail users settings sendAs get --params '{"userId":"me","sendAsEmail":"<from address>"}' | jq -r .signature)"`. Empty means no signature is set: tell the owner. The voice skill holds the rule.

### Calendar — create an event **with a Google Meet link**
```bash
# Quick create via helper
gws calendar +insert --summary "Discovery call" --start "2026-06-20T15:00:00+01:00" --end "2026-06-20T15:30:00+01:00"

# Show upcoming events (uses your Google account timezone)
gws calendar +agenda

# Create an event that auto-generates a Meet link.
# Meet links come from the Calendar API: set conferenceData.createRequest in the
# body AND pass conferenceDataVersion=1 in params, or Google ignores it.
gws calendar events insert \
  --params '{"calendarId": "primary", "conferenceDataVersion": 1}' \
  --json '{
    "summary": "Sturdy Ai intro",
    "start": {"dateTime": "2026-06-20T15:00:00+01:00", "timeZone": "Europe/London"},
    "end":   {"dateTime": "2026-06-20T15:30:00+01:00", "timeZone": "Europe/London"},
    "attendees": [{"email": "client@example.com"}],
    "conferenceData": {
      "createRequest": {
        "requestId": "sturdy-20260620-1500",
        "conferenceSolutionKey": {"type": "hangoutsMeet"}
      }
    }
  }'
# The Meet URL comes back in the response under conferenceData.entryPoints[].uri
```

### Sheets — build & read
```bash
# Create a spreadsheet
gws sheets spreadsheets create --json '{"properties": {"title": "Q1 Budget"}}'

# Read a range
gws sheets +read --spreadsheet <SPREADSHEET_ID> --range "Sheet1!A1:C10"
# (Discovery form: gws sheets spreadsheets values get --params '{"spreadsheetId":"<ID>","range":"Sheet1!A1:C10"}')

# Append a row
gws sheets +append --spreadsheet <SPREADSHEET_ID> --values "Alice,95"
```

### Slides — create a deck
```bash
# Create a presentation
gws slides presentations create --json '{"title": "Sturdy Ai — Q2 Review"}'

# Add a slide / content via batchUpdate (build requests in the body)
gws slides presentations batchUpdate \
  --params '{"presentationId": "<PRESENTATION_ID>"}' \
  --json '{"requests": [{"createSlide": {"slideLayoutReference": {"predefinedLayout": "TITLE_AND_BODY"}}}]}'
```

### Docs — append text
```bash
gws docs +write --document <DOCUMENT_ID> --text "Appended by the AIOS morning routine."
```

### Chat — post a message
```bash
gws chat +send --space spaces/<SPACE_ID> --text "Deploy complete."
```

---

## Gotchas (the stuff that wastes an hour)

- **"Access blocked" on login →** you didn't add yourself as a **Test user** on the OAuth consent screen. Add your Google account under Test users and retry. This is the single most common first-run failure.
- **`recommended` scope preset fails on personal/unverified apps.** Google caps an unverified (testing-mode) app at ~25 scopes; the `recommended` preset asks for 85+ and is rejected, especially for `@gmail.com` accounts. **Fix:** request services explicitly — `gws auth login -s drive,gmail,calendar`.
- **Meet link silently absent →** you set `conferenceData.createRequest` but forgot `"conferenceDataVersion": 1` in `--params`. Both are required.
- **`auth login` looping →** usually a stale/partial credential or the test-user step. Re-run `gws auth setup`, confirm test user, retry. (Known issue thread on the repo.)
- **`--params` vs `--json` mix-up.** Ids, ranges, page sizes, `conferenceDataVersion` → `--params`. The thing being created/updated (event body, sheet properties, slide requests) → `--json`. When unsure, run `gws schema <service>.<resource>.<method>`.
- **Quoting `q` filters in zsh** is fiddly — single-quote the whole JSON and escape inner single quotes as `'\''` (see the Drive search example), or write the JSON to a file and pass it.
- **`gws auth setup` needs `gcloud`.** No `gcloud` → use the manual Cloud Console path above.
- **A large scope bundle fails on Allow with a generic "Something went wrong", naming nothing.** Measured on an **Internal**, verification-exempt Workspace app — so this is not the documented testing-mode cap: a **51-scope** `auth login` rendered the whole consent screen, then died at `accounts.google.com/info/unknownerror`. The *same* scope requested **alone granted first try**, and a trimmed **24-scope** bundle granted first try. It's the bundle size — not the scope, not app verification, not any admin policy. Google publishes no figure for this; [OAuth rate limits](https://support.google.com/cloud/answer/9028764) documents only 100 refresh tokens per account/client and authorization *rate* caps. **Diagnose with a single-scope control grant before you touch a single console setting** — consent-screen propagation, Workspace API controls, Internal-vs-External and app verification are all plausible-looking dead ends that cost about an hour. **Fix: request only the scopes you actually call.**
- **After a successful re-grant every call still returns 403 `insufficientPermissions` — `gws` is serving a cached access token minted before the grant.** `gws auth status` will show the new scope while nothing works. **Fix:** `rm ~/.config/gws/token_cache.json` and retry — instant. Treat clearing the cache as a mandatory step of every re-auth, not a troubleshooting move.
- **Re-auth silently drops any scope you don't name.** A bare `gws auth login` re-grants only the default set. Always read the current list with `gws auth status` first and pin it in full via `--scopes`.

---

## Limits & quotas

- **Not an officially supported Google product** — it's a wrapper over the public Workspace APIs, so **per-API quotas apply** (Gmail, Drive, Sheets etc. each have their own per-minute / per-user limits set in your Cloud project). Heavy loops can hit `429`/`rate limit exceeded` — back off and batch.
- **Scope ceiling, two kinds.** *Documented:* ~25 scopes in External/testing mode until the app is verified. *Undocumented, and it bites Internal apps too:* somewhere between 24 and 51 scopes a grant starts failing with a generic "Something went wrong". Google publishes no figure. **Keep every profile lean and re-auth when you need a new surface** — it's a 3-click round trip, and a bloated profile is the thing that breaks.
- **Audit before you re-auth.** Grep the repo for real call paths and drop any scope with none — e.g. `command grep -rhoE "gws [a-z]+ [a-z]+" --include="*.md" --include="*.py" --include="*.sh" . | sort | uniq -c | sort -rn`. Watch for read-only scopes that are subsets of a read/write scope you already hold (`contacts.readonly` under `contacts`), and for whole service families pulled in by a preset and never called.
- **Pagination:** prefer `--page-all` (streams NDJSON) over fetching huge `pageSize` values in one shot.
- Bill/quota is charged against the Cloud project behind `GOOGLE_WORKSPACE_PROJECT_ID`.

---

## Debugging notes

- **Preview before you mutate:** append `--dry-run` to any write to see the exact request without sending it.
- **Inspect a method's shape:** `gws schema drive.files.list` (or any `service.resource.method`) prints request/response schema — faster than digging through REST docs.
- **Turn on logs:** `export GOOGLE_WORKSPACE_CLI_LOG=gws=debug` for stderr debug output; set `GOOGLE_WORKSPACE_CLI_LOG_FILE` for rotating JSON log files.
- **Exit codes:** `0` success, `1` on API error. Check `echo $?` in scripts; the human-readable error is on stderr while JSON data stays on stdout.
- **Re-auth cleanly — the full safe sequence.** Never run a bare `gws auth login`; it drops every scope you don't name.
  ```bash
  cp ~/.config/gws/credentials.enc ~/.config/gws/token_cache.json /tmp/gws-backup/  # 1. back up
  gws auth status                          # 2. read the CURRENT scope list, pin it in full
  gws auth login --scopes "<full list>"    # 3. re-grant, adding only what's genuinely new
  rm ~/.config/gws/token_cache.json        # 4. MANDATORY — else calls still 403
  ```
  Prefix every line with `GOOGLE_WORKSPACE_CLI_CONFIG_DIR=<dir>` when driving a non-default profile. If the browser can't be pointed at the very long auth URL, serve a 302 to it from a short `http://localhost:PORT` address and open that instead.

<!-- Append fixes here as you hit and solve real errors. This doc should get smarter every time the AIOS stumbles. -->
