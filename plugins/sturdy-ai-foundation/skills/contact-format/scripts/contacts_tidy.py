#!/usr/bin/env python3
"""Bring a Google Contacts book in line with the contact template: relabel and reorder only.

Usage (run each step in order; nothing writes until `apply ... --run`):
  contacts_tidy.py backup  <out_dir>                         every card as JSON + vCard, and the groups, checked against each other
  contacts_tidy.py plan    <backup.json> <plan.json> [--answers answers.json]
                                                             what would change, plus a review list for the owner
  contacts_tidy.py show    <plan.json> [--batch N] [--size S] one batch as a table, to show the owner
  contacts_tidy.py apply   <plan.json> <backup.json> --batch N [--size S] [--run]
  contacts_tidy.py verify  <backup.json>                      re-read the book: same cards, same values in every field
  contacts_tidy.py restore <backup.json> <resourceName,...> [--run]   put cards back exactly as backed up

answers.json holds the owner's answers to the review list, then plan is run again:
  {"names": {"Long Business Name Limited": "Short Name"},   short label for a long business name
   "labels": {"+44 7700 900123": "Personal", "name@example.com": "Example Ltd"}}   label for one value
Options: --config-dir <dir> picks a gws login other than the default (sets GOOGLE_WORKSPACE_CLI_CONFIG_DIR).

What it may change: the label (`type`) of phones, emails, addresses and websites; the order of
entries inside those fields; and several Company entries that hold only a name, joined into one
"A | B" line. Nothing else. It never deletes a value, never touches names, notes, photos, birthdays
or group labels, and never writes values that come from a person's own Google profile.

Safety:
  * `backup` first. `apply` refuses to run without the backup file and checks every card it is about
    to write is still in it.
  * Each card is re-read just before it is written; if it changed since the plan, it is skipped.
  * A field sent to Google is always sent whole (a field missing from the body would be wiped).
  * Guard after every write: the card is read back; every value must still be there, the labels must
    be the planned ones and every field not in the plan must be byte-identical. Any mismatch stops the
    run (exit 2) and prints the restore command.
  * The backup, plan and log hold personal data: keep them outside any git repo.
"""
import json, os, re, subprocess, sys, time

FIELDS = ("names,nicknames,emailAddresses,phoneNumbers,urls,organizations,birthdays,addresses,"
          "userDefined,memberships,photos,biographies,relations,events,occupations,imClients,sipAddresses")
LABELLED = ("phoneNumbers", "emailAddresses", "addresses", "urls")
OUTPUT_ONLY = {"metadata", "formattedType", "canonicalForm"}
WRITE_GAP = 0.8  # seconds between writes; People API allows ~90 contact writes a minute

PLATFORMS = {
    "linkedin.com": "LinkedIn", "instagram.com": "Instagram", "x.com": "X", "twitter.com": "X",
    "tiktok.com": "TikTok", "youtube.com": "YouTube", "youtu.be": "YouTube", "facebook.com": "Facebook",
    "linktr.ee": "Linktree", "github.com": "GitHub", "threads.net": "Threads", "pinterest.com": "Pinterest",
    "pinterest.co.uk": "Pinterest", "behance.net": "Behance", "medium.com": "Medium", "substack.com": "Substack",
}
BOOKING_HOSTS = ("calendly.com", "cal.com", "savvycal.com", "zcal.co", "tidycal.com")
WEBMAIL = {"gmail.com", "googlemail.com", "outlook.com", "hotmail.com", "hotmail.co.uk", "live.com",
           "live.co.uk", "icloud.com", "me.com", "mac.com", "yahoo.com", "yahoo.co.uk", "aol.com",
           "btinternet.com", "sky.com", "virginmedia.com", "talktalk.net", "protonmail.com", "proton.me",
           "msn.com", "gmx.com", "gmx.co.uk", "mail.com", "ymail.com", "blueyonder.co.uk", "ntlworld.com"}
COUNTRIES = {"44": "UK", "1": "US", "41": "Swiss", "33": "French", "49": "German", "34": "Spanish",
             "39": "Italian", "353": "Irish", "61": "Australian", "64": "NZ", "31": "Dutch", "32": "Belgian",
             "351": "Portuguese", "971": "UAE", "256": "Ugandan", "27": "SA", "91": "Indian", "65": "Singapore",
             "852": "HK", "43": "Austrian", "45": "Danish", "46": "Swedish", "47": "Norwegian", "30": "Greek"}
HOLIDAY_WORDS = ("Chalet", "Villa", "Cottage", "Cabin", "Lodge", "Apartment", "Flat", "Boat", "Barn")
FIXED = {"personal": "Personal", "home address": "Home Address", "home landline": "Home Landline",
         "family home": "Family Home", **{v.lower(): v for v in PLATFORMS.values()}}
SUFFIXES = ("limited", "ltd", "llp", "plc", "inc", "llc", "group", "co", "uk", "the")


# ---------------------------------------------------------------- gws

def gws(*args, cfg=None):
    env = dict(os.environ)
    if cfg:
        env["GOOGLE_WORKSPACE_CLI_CONFIG_DIR"] = cfg
    r = subprocess.run(["gws", *args], capture_output=True, text=True, env=env)
    out = "\n".join(l for l in r.stdout.splitlines() if not l.startswith("Using keyring backend"))
    return r.returncode, out, r.stderr.strip()[:500]


def dump(cfg):
    code, out, err = gws("people", "people", "connections", "list", "--page-all", "--page-limit", "100",
                         "--params", json.dumps({"resourceName": "people/me", "pageSize": 1000,
                                                 "personFields": FIELDS, "sortOrder": "LAST_NAME_ASCENDING"}),
                         cfg=cfg)
    people = {}
    for line in out.splitlines():
        try:
            page = json.loads(line)
        except json.JSONDecodeError:
            continue
        if "error" in page:
            sys.exit(f"Google refused the read: {page['error'].get('message')}")
        for p in page.get("connections", []):
            people[p["resourceName"]] = p
    if code or not people:
        sys.exit(f"Could not read the contacts (login or scope?): {err}")
    return people


def get_one(rn, cfg):
    code, out, err = gws("people", "people", "get", "--params",
                         json.dumps({"resourceName": rn, "personFields": FIELDS}), cfg=cfg)
    p = json.loads(out) if out.strip().startswith("{") else {}
    if code or "error" in p or "resourceName" not in p:
        raise RuntimeError(f"read failed for {rn}: {p.get('error', {}).get('message') or err}")
    return p


def update(rn, body, fields, cfg):
    code, out, err = gws("people", "people", "updateContact", "--params",
                         json.dumps({"resourceName": rn, "updatePersonFields": ",".join(fields),
                                     "personFields": FIELDS}),
                         "--json", json.dumps(body), cfg=cfg)
    p = json.loads(out) if out.strip().startswith("{") else {}
    if code or "error" in p:
        raise RuntimeError(f"write failed for {rn}: {p.get('error', {}).get('message') or err}")
    return p


# ---------------------------------------------------------------- helpers

def own(items):
    """Values saved on the card itself. Values from the person's own Google profile show in reads
    but cannot be edited, and writing them back would copy them onto the card."""
    return [x for x in items or [] if x.get("metadata", {}).get("source", {}).get("type", "CONTACT") == "CONTACT"]


def clean(x):
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items() if k not in OUTPUT_ONLY}
    if isinstance(x, list):
        return [clean(v) for v in x]
    return x


def value_key(field, item):
    """The data of an entry without its label, for 'nothing was lost' checks."""
    c = clean(item)
    c.pop("type", None)
    if field == "addresses":
        c.pop("formattedValue", None)  # rebuilt by Google from the parts
    return json.dumps(c, sort_keys=True)


def display(field, item):
    if field == "addresses":
        return item.get("formattedValue") or ", ".join(
            item.get(k, "") for k in ("streetAddress", "city", "postalCode") if item.get(k))
    return item.get("value", "")


def name_of(p):
    n = (p.get("names") or [{}])[0]
    if n.get("displayName"):
        return n["displayName"]
    orgs = p.get("organizations") or [{}]
    return orgs[0].get("name") or (p.get("emailAddresses") or [{}])[0].get("value") or p["resourceName"]


def words_of(s):
    words = re.sub(r"[^a-z0-9 ]", " ", (s or "").lower().replace("&", " and ")).split()
    return [w for w in words if w not in SUFFIXES]


def norm(s):
    return "".join(words_of(s))


def built_from(lab, words):
    """True if `lab` is the business's words in order, each whole or as its first letter, with any
    words left off the end: somersetwm = Somerset Wealth Management, mbe = Mail Boxes Etc Bath."""
    if not lab:
        return True
    if not words:
        return False
    w = words[0]
    rest = words[1:]
    if w == "and":
        return built_from(lab, rest) or (lab.startswith("and") and built_from(lab[3:], rest))
    return ((lab.startswith(w) and built_from(lab[len(w):], rest)) or
            (lab[0] == w[0] and built_from(lab[1:], rest)))


def host(url):
    h = re.sub(r"^[a-z]+://", "", (url or "").strip().lower()).split("/")[0].split("?")[0]
    return h[4:] if h.startswith("www.") else h


def domain_label(h):
    parts = h.split(".")
    if len(parts) >= 3 and parts[-2] in ("co", "org", "ac", "gov", "com", "net") and len(parts[-1]) == 2:
        return parts[-3]
    return parts[-2] if len(parts) >= 2 else h


def match_business(h, businesses):
    """The business whose name matches a web or email domain (haldendental.co.uk -> Halden Dental)."""
    if not h:
        return None
    lab = re.sub(r"[^a-z0-9]", "", domain_label(h))
    hits = [b for b in businesses if norm(b) and len(norm(b)) >= 3 and len(lab) >= 3 and
            (norm(b) == lab or (len(lab) >= 4 and (lab in norm(b) or norm(b) in lab))
             or built_from(lab, words_of(b)))]
    return hits[0] if len(hits) == 1 else None


def platform(h):
    for d, name in PLATFORMS.items():
        if h == d or h.endswith("." + d):
            return name
    return None


def digits(phone):
    d = re.sub(r"[^\d+]", "", phone or "")
    if d.startswith("00"):
        d = "+" + d[2:]
    if d.startswith("0"):
        d = "+44" + d[1:]  # a national number with no country code is taken as UK
    return d


def uk_mobile(phone):
    return digits(phone).startswith("+447")


def country(phone):
    d = digits(phone)
    if not d.startswith("+"):
        return None
    for n in (3, 2, 1):
        if d[1:1 + n] in COUNTRIES:
            return COUNTRIES[d[1:1 + n]]
    return None


LEGAL = re.compile(r"[ ,]+(limited|ltd\.?|llp|plc|inc\.?|llc)$", re.I)


def fit(label):
    """A label must fit an iPhone row (25 characters). A business name that is too long loses its
    legal ending (Ltd, Limited, LLP, plc) for the label only; the Company field keeps it."""
    if label in ANSWERS["names"]:
        return ANSWERS["names"][label]
    if label is None or len(label) <= 25:
        return label
    short = LEGAL.sub("", label).strip()
    return short if len(short) <= 25 else None


def businesses_of(p):
    names = []
    for o in own(p.get("organizations")):
        for part in (o.get("name") or "").split("|"):
            if part.strip() and part.strip() not in names:
                names.append(part.strip())
    return names


def tidy_custom(label, businesses):
    """A label someone typed: fix its case, or say why it needs the owner."""
    low = label.strip().lower()
    if low in FIXED:
        return FIXED[low], None
    for b in businesses:
        if norm(b) and norm(label) == norm(b):
            return b, None
    if re.search(r"[^A-Za-z0-9 ·&\-]", label):
        return None, "symbol, apostrophe or emoji in label"
    if len(label) > 25:
        return None, "label longer than 25 characters"
    if "·" in label:
        return label, None
    if label == label.upper() and len(label) > 3:
        label = label.lower()
    return " ".join(w[:1].upper() + w[1:] if w[:1].islower() else w for w in label.split()), None


# ---------------------------------------------------------------- label rules

GENERIC = ("", "home", "work", "other", "mobile", "main", "pref", "homepage", "profile", "blog", "personal")


def propose(field, item, businesses, card):
    """(new_label, reason_for_review). new_label None with a reason = ask the owner."""
    t = item.get("type") or ""
    v = item.get("value", "")
    one = businesses[0] if len(businesses) == 1 else None
    tl = t.lower()

    if field == "urls":
        h = host(v)
        plat = platform(h)
        if plat:
            return plat, None
        if any(h == b or h.endswith("." + b) for b in BOOKING_HOSTS):
            return (t, None) if "·" in t else (None, "booking link: label it '<Action> · <Who>'")
        biz = match_business(h, businesses)
        if tl in ("home", "homepage", "blog"):
            return ("Personal", None) if not biz else (biz, None)
        if tl == "work":
            return (biz, None) if biz else (None, "work site that doesn't match the company's domain")
        if tl in ("", "other", "profile"):
            return (biz, None) if biz else (None, "unlabelled website")
    elif field == "emailAddresses":
        h = v.split("@")[-1].lower()
        if tl in GENERIC and h in WEBMAIL:
            return "Personal", None  # a free-mail address is personal whatever it was labelled
        if tl == "home":
            return "Personal", None
        if tl in ("work", "", "other"):
            biz = match_business(h, businesses)
            return (biz, None) if biz else (None, "email domain doesn't match a company on the card")
    elif field == "phoneNumbers":
        if tl in ("mobile", "pref"):
            return "Personal", None
        if tl == "home":
            return ("Personal", None) if uk_mobile(v) else ("Home Landline", None)
        if tl in ("work", "workmobile", "main"):
            return (one, None) if one else (None, "work number but no single company on the card")
        if tl in ("homefax", "workfax", "otherfax", "pager", "workpager"):
            return None, "fax or pager: relabel or keep, owner's call (never deleted)"
        if tl == "":
            others = [x for x in own(card.get("phoneNumbers")) if x is not item]
            has_personal = any((x.get("type") or "").lower() in ("mobile", "pref", "personal") for x in others)
            if uk_mobile(v) and not has_personal and not any(uk_mobile(x.get("value")) for x in others):
                return "Personal", None
            return None, "unlabelled number"
        if tl in ("other", "googlevoice"):
            return None, "number labelled 'other'"
    elif field == "addresses":
        if tl == "home":
            homes = [x for x in own(card.get("addresses")) if (x.get("type") or "").lower() == "home"]
            return ("Home Address", None) if len(homes) == 1 else (None, "two home addresses: name each by place")
        if tl == "work":
            return (one, None) if one else (None, "work address but no single company on the card")
        if tl in ("", "other"):
            return None, "unlabelled address"

    if tl in ("home", "work", "other", "mobile", "main", "homepage", "profile", "blog", ""):
        return None, f"generic label '{t or 'none'}'"
    return tidy_custom(t, businesses)


def rank(field, label, businesses):
    """Personal (Personal, Home Landline/Address, personal booking link), then Work and Business in
    Company order (employer first, then own companies), each followed by its booking link, then
    Family Home, holiday homes, socials."""
    if label is None:
        return 50
    if label.startswith("Personal"):
        return 0
    if label == "Home Landline" or (label == "Home Address" or label.endswith(" Home")) and label != "Family Home":
        return 1
    if "·" in label and label.split("·")[-1].strip() == "Personal":
        return 2
    for i, b in enumerate(businesses):
        names = {b, fit(b)} - {None}
        if "·" in label and label.split("·")[-1].strip() in names:
            return 11 + 2 * i  # its booking link straight after the business
        if label in names or any(label.startswith(n + " ") for n in names):
            return 10 + 2 * i
    if "·" in label:
        return 45
    if label == "Family Home":
        return 70
    if any(label.endswith(" " + w) for w in HOLIDAY_WORDS):
        return 80
    if label in PLATFORMS.values():
        return 90  # socials last, in their own order
    return 50


# ---------------------------------------------------------------- backup copies and checks

def vesc(x):
    return str(x).replace("\\", "\\\\").replace("\n", "\\n").replace(",", "\\,").replace(";", "\\;")


def to_vcard(p):
    """A vCard 3.0 copy of one card, custom labels kept as X-ABLabel (what Apple and Google read)."""
    out, n = ["BEGIN:VCARD", "VERSION:3.0"], 0
    nm = (p.get("names") or [{}])[0]
    out.append("N:" + ";".join(vesc(nm.get(k, "")) for k in ("familyName", "givenName", "middleName", "honorificPrefix", "honorificSuffix")))
    out.append("FN:" + vesc(name_of(p)))
    for o in own(p.get("organizations")):
        out.append("ORG:" + vesc(o.get("name", "")))
        if o.get("title"):
            out.append("TITLE:" + vesc(o["title"]))
    for field, tag in (("phoneNumbers", "TEL"), ("emailAddresses", "EMAIL"), ("urls", "URL"), ("addresses", "ADR")):
        for it in own(p.get(field)):
            n += 1
            if field == "addresses":
                val = ";".join(vesc(it.get(k, "")) for k in ("poBox", "extendedAddress", "streetAddress", "city", "region", "postalCode", "country"))
                if not val.strip(";"):
                    val = ";;" + vesc(it.get("formattedValue", "")) + ";;;;"
            else:
                val = vesc(it.get("value", ""))
            out += [f"item{n}.{tag}:{val}", f"item{n}.X-ABLabel:{vesc(it.get('type', ''))}"]
    for b in own(p.get("birthdays")):
        d = b.get("date") or {}
        if d.get("month") and d.get("day"):
            out.append(f"BDAY:{d.get('year', 1604):04d}-{d['month']:02d}-{d['day']:02d}")
    for b in own(p.get("biographies")):
        out.append("NOTE:" + vesc(b.get("value", "")))
    out += ["X-GOOGLE-RESOURCE:" + p["resourceName"], "END:VCARD"]
    return "\r\n".join(out)


def values(p):
    """Every value on a card, per field, without labels: what must survive a clean-up untouched."""
    v = {f: sorted(value_key(f, x) for x in own(p.get(f))) for f in LABELLED}
    v["company"] = sorted(part.strip() for o in own(p.get("organizations")) for part in (o.get("name") or "").split("|") if part.strip())
    return v


def plain(field, item):
    if field == "addresses":
        return " ".join(str(item.get(k, "")) for k in ("streetAddress", "city", "postalCode") if item.get(k)) or item.get("formattedValue", "")
    return item.get("value", "")


def check_vcard(people, vcf):
    """Every card, phone, email, address and URL from the JSON is in the vCard file."""
    text = vcf.replace("\\,", ",").replace("\\;", ";").replace("\\n", "\n").replace("\\\\", "\\")
    if text.count("BEGIN:VCARD") != len(people):
        return [f"vCard has {text.count('BEGIN:VCARD')} cards, JSON has {len(people)}"]
    missing = []
    for p in people.values():
        for f in LABELLED:
            for it in own(p.get(f)):
                for word in plain(f, it).split():
                    if word not in text:
                        missing.append(f"{name_of(p)}: {f} '{plain(f, it)}'")
                        break
    return missing


def cmd_backup(out_dir, cfg):
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o700)
    people = dump(cfg)
    code, out, err = gws("people", "contactGroups", "list", "--params", json.dumps({"pageSize": 1000, "groupFields": "name,groupType,memberCount"}), cfg=cfg)
    groups = json.loads(out).get("contactGroups", []) if out.strip().startswith("{") else []
    if code or not groups:
        sys.exit(f"Could not read the contact groups: {err}")
    stamp = time.strftime("%Y%m%d-%H%M%S")
    base = os.path.join(out_dir, f"contacts-backup-{stamp}")
    vcf = "\r\n".join(to_vcard(p) for p in people.values()) + "\r\n"
    json.dump({"taken": time.strftime("%Y-%m-%dT%H:%M:%S"), "count": len(people), "people": people, "groups": groups},
              open(base + ".json", "w"), ensure_ascii=False)
    open(base + ".vcf", "w").write(vcf)
    for f in (base + ".json", base + ".vcf"):
        os.chmod(f, 0o600)
    problems = check_vcard(people, vcf)
    if problems:
        print("BACKUP CHECK FAILED:\n  " + "\n  ".join(problems[:20]))
        sys.exit(2)
    print(f"Backed up {len(people)} cards and {len(groups)} groups: {base}.json and .vcf. "
          f"Check: same {len(people)} cards in both, every phone, email, address and URL in both.")


def cmd_verify(backup_path, cfg):
    old = json.load(open(backup_path))["people"]
    live = dump(cfg)
    diffs = []
    for rn in sorted(set(old) | set(live)):
        if rn not in live:
            diffs.append(f"{name_of(old[rn])}: card missing")
        elif rn not in old:
            diffs.append(f"{name_of(live[rn])}: new card since the backup (not a problem, just new)")
        else:
            a, b = values(old[rn]), values(live[rn])
            for f in a:
                if a[f] != b[f]:
                    diffs.append(f"{name_of(old[rn])}: {f} values differ")
    real = [d for d in diffs if "new card" not in d]
    print(f"Backup {len(old)} cards, live {len(live)} cards. {len(real)} differences.")
    for d in diffs:
        print("  " + d)
    sys.exit(2 if real else 0)


# ---------------------------------------------------------------- plan

ANSWERS = {"names": {}, "labels": {}}


def plan_card(p):
    businesses = businesses_of(p)
    changes, review = {}, []

    # Company: several entries that hold only a name become one "A | B" line on the first entry.
    orgs = own(p.get("organizations"))
    company = None
    if len(orgs) > 1:
        extra_only_name = all(set(clean(o)) <= {"name", "type"} for o in orgs[1:])
        if extra_only_name:
            company = {"from": [o.get("name") for o in orgs], "to": " | ".join(businesses)}
        else:
            review.append({"field": "organizations", "value": " / ".join(o.get("name", "") for o in orgs),
                           "label": "", "why": "several Company entries with job titles: merge by hand"})

    for field in LABELLED:
        items = own(p.get(field))
        if not items:
            continue
        new_labels, rows = [], []
        for it in items:
            lab, why = propose(field, it, businesses, p)
            given = ANSWERS["labels"].get(display(field, it)) or ANSWERS["labels"].get(it.get("value", ""))
            if given:
                lab, why = given, None
            if lab is not None and fit(lab) is None:
                lab, why = None, f"'{lab}' is longer than 25 characters: pick a short name"
            lab = fit(lab)
            if lab is None:
                review.append({"field": field, "value": display(field, it), "label": it.get("type", ""), "why": why})
                lab = it.get("type") or ""
            new_labels.append(lab)
        # two personal phones in different countries -> Personal UK, Personal Swiss
        if field == "phoneNumbers":
            pers = [i for i, l in enumerate(new_labels) if l == "Personal"]
            if len(pers) > 1:
                cs = [country(items[i].get("value")) for i in pers]
                if all(cs) and len(set(cs)) == len(cs):
                    for i, c in zip(pers, cs):
                        new_labels[i] = f"Personal {c}"
                else:
                    review.append({"field": field, "value": ", ".join(items[i].get("value", "") for i in pers),
                                   "label": "Personal", "why": "two personal numbers: add the country"})
        order = sorted(range(len(items)), key=lambda i: (rank(field, new_labels[i], businesses), i))
        relabels = [{"value": display(field, items[i]), "from": items[i].get("type", ""), "to": new_labels[i]}
                    for i in range(len(items)) if (items[i].get("type") or "") != new_labels[i]]
        reordered = order != list(range(len(items)))
        if relabels or reordered:
            changes[field] = {"relabel": relabels, "labels": new_labels, "order": order,
                              "reordered": reordered,
                              "before": [display(field, x) for x in items],
                              "after": [f"{new_labels[i]}: {display(field, items[i])}" for i in order]}
    return changes, company, review


def cmd_plan(backup, out, answers=None):
    if answers:
        a = json.load(open(answers))
        ANSWERS["names"].update(a.get("names", {}))
        ANSWERS["labels"].update(a.get("labels", {}))
    people = json.load(open(backup))["people"]
    plan, review = [], []
    for rn, p in people.items():
        changes, company, rev = plan_card(p)
        name = name_of(p)
        for r in rev:
            review.append({"resourceName": rn, "name": name, **r})
        if changes or company:
            plan.append({"resourceName": rn, "name": name, "etag": p.get("etag"),
                         "changes": changes, "company": company})
    plan.sort(key=lambda x: x["name"].lower())
    notes_missing = sum(1 for p in people.values()
                        if not any("Met:" in (b.get("value") or "") for b in own(p.get("biographies"))))
    json.dump({"backup": os.path.abspath(backup), "cards": len(people), "plan": plan, "review": review,
               "notes_without_met": notes_missing}, open(out, "w"), indent=1, ensure_ascii=False)
    relabels = sum(len(c["relabel"]) for x in plan for c in x["changes"].values())
    print(f"{len(people)} cards read. {len(plan)} to change: {relabels} labels, "
          f"{sum(1 for x in plan if any(c['reordered'] for c in x['changes'].values()))} reorders, "
          f"{sum(1 for x in plan if x['company'])} company lines. {len(review)} items for the owner to decide. "
          f"{notes_missing} cards have no 'Met:' note (left as they are).")


def batch_of(plan, n, size):
    return plan["plan"][(n - 1) * size: n * size]


def cmd_show(plan_path, n, size):
    plan = json.load(open(plan_path))
    items = batch_of(plan, n, size)
    total = -(-len(plan["plan"]) // size)
    print(f"Batch {n} of {total} ({len(items)} cards)\n")
    print("| Card | Field | Before | After |\n|---|---|---|---|")
    for x in items:
        if x["company"]:
            print(f"| {x['name']} | Company | {' / '.join(x['company']['from'])} | {x['company']['to']} |")
        for f, c in x["changes"].items():
            label = {"phoneNumbers": "Phone", "emailAddresses": "Email", "addresses": "Address", "urls": "Website"}[f]
            for r in c["relabel"]:
                print(f"| {x['name']} | {label} | {r['from'] or '(none)'}: {r['value']} | {r['to']} |")
            if c["reordered"]:
                print(f"| {x['name']} | {label} order | {' · '.join(c['before'])} | {' · '.join(c['after'])} |")


# ---------------------------------------------------------------- apply

def body_for(card, entry):
    """Full field lists for every field this card's plan touches."""
    body, fields = {"etag": card["etag"]}, []
    for field, c in entry["changes"].items():
        items = own(card.get(field))
        out = []
        for pos, i in enumerate(c["order"]):
            it = clean(items[i])
            it["type"] = c["labels"][i]
            # Google always lists the primary entry first, so the flag moves with the order
            if pos == 0:
                it["metadata"] = {"sourcePrimary": True}
            out.append(it)
        body[field], fields = out, fields + [field]
    if entry["company"]:
        orgs = [clean(o) for o in own(card.get("organizations"))]
        first = dict(orgs[0], name=entry["company"]["to"])
        body["organizations"], fields = [first], fields + ["organizations"]
    return body, fields


def guard(before, after, entry):
    problems = []
    touched = set(entry["changes"]) | ({"organizations"} if entry["company"] else set())
    for field, c in entry["changes"].items():
        b, a = own(before.get(field)), own(after.get(field))
        if sorted(value_key(field, x) for x in b) != sorted(value_key(field, x) for x in a):
            problems.append(f"{field}: a value changed or went missing")
        want = [c["labels"][i] for i in c["order"]]
        if [x.get("type", "") for x in a] != want:
            problems.append(f"{field}: labels/order are {[x.get('type', '') for x in a]}, wanted {want}")
    if entry["company"]:
        names = [o.get("name") for o in own(after.get("organizations"))]
        if names[:1] != [entry["company"]["to"]]:
            problems.append(f"organizations: company is {names}")
    for field in FIELDS.split(","):
        if field in touched or field in ("photos", "memberships"):
            continue
        if json.dumps(clean(own(before.get(field))), sort_keys=True) != json.dumps(clean(own(after.get(field))), sort_keys=True):
            problems.append(f"{field}: changed although not in the plan")
    return problems


def cmd_apply(plan_path, backup_path, n, size, run, cfg):
    plan = json.load(open(plan_path))
    if not os.path.exists(backup_path):
        sys.exit("No backup file: run `backup` first.")
    backed = json.load(open(backup_path))["people"]
    items = batch_of(plan, n, size)
    if not items:
        sys.exit(f"Batch {n} is empty.")
    log_path = os.path.splitext(plan_path)[0] + "-applied.jsonl"
    done = set()
    if os.path.exists(log_path):
        done = {json.loads(l)["resourceName"] for l in open(log_path) if l.strip()}
    print(("APPLY" if run else "DRY RUN") + f": batch {n}, {len(items)} cards")
    applied = skipped = 0
    for entry in items:
        rn = entry["resourceName"]
        if rn in done:
            print(f"  = {entry['name']}: already done")
            continue
        if rn not in backed:
            print(f"  ! {entry['name']}: not in the backup, skipped")
            skipped += 1
            continue
        live = get_one(rn, cfg) if run else backed[rn]
        if live.get("etag") != entry["etag"]:
            # changed since the plan: only safe if the touched fields are unchanged
            same = all(json.dumps(clean(own(live.get(f))), sort_keys=True) ==
                       json.dumps(clean(own(backed[rn].get(f))), sort_keys=True)
                       for f in list(entry["changes"]) + ["organizations"])
            if not same:
                print(f"  ! {entry['name']}: edited since the plan, skipped (re-run backup and plan)")
                skipped += 1
                continue
        body, fields = body_for(live, entry)
        print(f"  {'~' if run else '-'} {entry['name']}: {', '.join(fields)}")
        if not run:
            continue
        update(rn, body, fields, cfg)
        time.sleep(WRITE_GAP)
        after = get_one(rn, cfg)
        problems = guard(live, after, entry)
        if problems:
            print(f"\nGUARD FAILED on {entry['name']} ({rn}):\n  " + "\n  ".join(problems))
            print(f"Put it back: contacts_tidy.py restore {backup_path} {rn} --run")
            sys.exit(2)
        with open(log_path, "a") as f:
            f.write(json.dumps({"resourceName": rn, "name": entry["name"], "at": time.strftime("%Y-%m-%dT%H:%M:%S")}) + "\n")
        applied += 1
    print(f"{'Applied' if run else 'Would apply'} {applied if run else len(items) - skipped - len(done & {e['resourceName'] for e in items})}, "
          f"skipped {skipped}. Guard: {'0 problems' if run else 'not run (dry run)'}.")


def cmd_restore(backup_path, ids, run, cfg):
    backed = json.load(open(backup_path))["people"]
    for rn in ids:
        if rn not in backed:
            print(f"  ! {rn}: not in the backup")
            continue
        old = backed[rn]
        live = get_one(rn, cfg) if run else old
        body, fields = {"etag": live["etag"]}, []
        for f in LABELLED + ("organizations",):
            if run and json.dumps(clean(own(old.get(f))), sort_keys=True) == json.dumps(clean(own(live.get(f))), sort_keys=True):
                continue  # only fields that differ from the backup are put back
            items = []
            for x in own(old.get(f)):
                it = clean(x)
                if x.get("metadata", {}).get("sourcePrimary") or x.get("metadata", {}).get("primary"):
                    it["metadata"] = {"sourcePrimary": True}
                items.append(it)
            body[f], fields = items, fields + [f]
        print(f"  {'~' if run else '-'} restore {name_of(old)}: {', '.join(fields) or 'nothing differs'}")
        if run and fields:
            update(rn, body, fields, cfg)
            time.sleep(WRITE_GAP)


# ---------------------------------------------------------------- main

def main(argv):
    cfg = None
    if "--config-dir" in argv:
        i = argv.index("--config-dir")
        cfg = os.path.expanduser(argv[i + 1])
        del argv[i:i + 2]
    run = "--run" in argv
    argv = [a for a in argv if a != "--run"]

    def opt(name, default):
        if name in argv:
            i = argv.index(name)
            val = int(argv[i + 1])
            del argv[i:i + 2]
            return val
        return default

    n, size = opt("--batch", 1), opt("--size", 10)
    answers = None
    if "--answers" in argv:
        i = argv.index("--answers")
        answers = argv[i + 1]
        del argv[i:i + 2]
    if len(argv) < 2:
        sys.exit(__doc__)
    cmd = argv[1]
    if cmd == "backup" and len(argv) == 3:
        cmd_backup(argv[2], cfg)
    elif cmd == "verify" and len(argv) == 3:
        cmd_verify(argv[2], cfg)
    elif cmd == "plan" and len(argv) == 4:
        cmd_plan(argv[2], argv[3], answers)
    elif cmd == "show" and len(argv) == 3:
        cmd_show(argv[2], n, size)
    elif cmd == "apply" and len(argv) == 4:
        cmd_apply(argv[2], argv[3], n, size, run, cfg)
    elif cmd == "restore" and len(argv) == 4:
        cmd_restore(argv[2], [x for x in argv[3].split(",") if x], run, cfg)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
