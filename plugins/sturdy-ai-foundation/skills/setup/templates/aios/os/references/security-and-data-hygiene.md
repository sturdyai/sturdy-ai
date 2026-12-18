# Security and data hygiene: the habits behind UK GDPR, Cyber Essentials and ISO 27001

Claude follows this page whenever it sets up a tool, handles personal data, builds an agent or automation, or runs the weekly check. It turns the main UK frameworks into habits a small business can keep without paying for outside help.

**What this page is not:** it does not make you compliant or certified, and nothing Claude writes for you may say you are. A certificate (Cyber Essentials, ISO 27001, ISO 42001, SOC 2) only comes from an assessor or certification body. Following this page means that when you do apply, most of the work is already done. Never write "certified", "accredited" or "compliant with" about your business unless you hold the certificate; "we follow Cyber Essentials controls" is fine when it is true.

Plugin-owned: the weekly check replaces this file with the plugin's current copy. Your own policies and evidence live in your brain (for example `brains/<business>/outputs/compliance/`).

## 1. UK GDPR basics (every business that holds personal data)

- **Pay the ICO data protection fee** (most small firms: tier 1) unless an exemption applies, and keep the registration number in your brain.
- **Privacy notice** on your website: what you collect, why (the lawful basis), where it comes from (including public sources), who you share it with (your tools), how long you keep it, and people's rights.
- **A list of your suppliers that touch personal data** (your email, CRM, AI, call recording and payment tools) with each one's data processing agreement (DPA) and where it stores data. Claude keeps it in `os/connections.md`.
- **Personal data never goes in git.** No customer, contact or order records in any repo, private or not. If some lands there, tell the owner the same day and purge it from history with their OK. A business that holds customer data follows the Sturdy Ai · Business plugin's customer-data rule for where it may live.
- **Keep only what you need, only as long as you need it.** Set a retention period for recordings, transcripts and old leads, and delete on schedule.
- **Recording calls or screens:** tell people first and get written OK from the business owner; avoid capturing customers' personal data where you can.
- **Requests from people:** a subject access request is answered within one month; an objection to marketing means stop at once.
- **Breaches:** a personal data breach that risks people's rights is reported to the ICO within 72 hours. Write down what happened even if you decide not to report.
- **AI tools:** check the plan's data-use setting (business and team plans usually don't train on your data; confirm in the tool's settings) and never paste special category data (health, ethnicity, beliefs and the like) unless the setup was designed for it.

## 2. The five Cyber Essentials controls, as habits

| Control | The habit | Automatic fail if you don't |
|---|---|---|
| **User access control** | Every cloud tool on two-step sign-in, passkeys first. One named login per person, never shared. Admin accounts used only for admin, never for email or browsing. Remove leavers the same day | Any cloud service without MFA where it is offered; admin accounts used for email or browsing |
| **Security update management** | Automatic updates on for every Mac, PC, phone, browser and app. High and critical updates applied within 14 days. Unsupported software removed | High or critical updates older than 14 days |
| **Secure configuration** | Default passwords changed, unused apps and accounts removed, auto-run off, screens lock. Sharing and API scopes set to what the job needs, one key per platform account | |
| **Malware protection** | Built-in protection on (Microsoft Defender, macOS XProtect and Gatekeeper); apps only from trusted stores | |
| **Firewalls** | The built-in firewall on every computer; the router's admin password changed; nothing exposed to the internet that doesn't need to be | |

Cyber Essentials covers the whole organisation unless you scope it down, including staff phones that reach work email. The free NCSC Cyber Essentials Readiness Tool is the place to start before you pay for an assessment.

## 3. ISO 27001-style habits (cheap now, expensive to retrofit)

- **Asset register:** every device, account and tool, who owns it, and what data it holds (`os/connections.md` does most of this).
- **Access review every quarter:** who still has access to each tool, two-step on for all, leavers gone, keys rotated where due.
- **Secrets never in a repo, prompt or chat:** they live in the platform's secret store or the environment's secrets.
- **Supplier check:** before adding a tool, look for its security page, DPA and data location; prefer tools with SSO and audit logs.
- **Backups and recovery:** know where your data is backed up and test a restore once a year.
- **Evidence:** keep policies and registers in the brain (git history is the audit trail) and dated screenshots of key settings.

## 4. AI agents and automations (the light ISO 42001 habits)

For every agent or automation that speaks to people or makes a decision, keep a one-page **AI impact check** in the brain:

1. What it decides or says, and for whom.
2. The data it reads and writes, and where that data is kept.
3. How it says it is AI (voice agents say so in their first line).
4. When it hands over to a human, and who that is.
5. Who signed it off, and the date. Re-check it once a year, or when the agent changes.

Health, care, children's or financial data also needs a DPIA (data protection impact assessment) before go-live.

## 5. What Claude does

- When connecting a tool (`connect`), checks two-step sign-in, least-privilege scopes and the DPA, and notes them in `os/connections.md`.
- When a draft, page or pitch mentions security or certification, keeps it to what is true: habits followed, never a certificate you don't hold.
- In the weekly check, at the first run of each quarter, lists the section 3 access review as a suggestion in `os/maintenance-log.md`; it never changes an account itself.
- Flags any secret it sees in a file or chat, and never reads, prints or commits one.
