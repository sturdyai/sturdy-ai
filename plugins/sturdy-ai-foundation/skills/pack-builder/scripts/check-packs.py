#!/usr/bin/env python3
"""check-packs.py: check a Sturdy Ai marketplace against the pack rules.
Used by the pack-builder skill: python3 check-packs.py <marketplace_root> [--local <skills_dir> ...]
Exit code 1 if any ERROR. Rules: ID, display name, tier prefix, dependencies, 3-5 skills, unique
skill names and trigger phrases (also against local skill folders), licence files, generic examples."""
import glob, json, os, re, sys

args = sys.argv[1:]
if not args:
    sys.exit("usage: check-packs.py <marketplace_root> [--local <skills_dir> ...]")
root = args[0]
local_dirs = [args[i + 1] for i, a in enumerate(args) if a == "--local" and i + 1 < len(args)]
errors, warns = [], []
def err(m): errors.append(m)
def warn(m): warns.append(m)

ALLOWED_EMAILS = {"team@sturdyai.uk", "noreply@anthropic.com"}
TIER_PREFIX = {"Business": "Business add-on:", "Work": "Work add-on:", "Personal": "Personal add-on:"}
AREAS = {"sturdy-ai-business": "Business", "sturdy-ai-work": "Work", "sturdy-ai-personal": "Personal"}
BANNED = [r"consultan", r"Personal OS", r"Life OS", r"sturdy-storage"]
SKIP_SCAN = ("LICENSE", "NOTICE", "TRADEMARKS.md", "CONTRIBUTING.md", "check-packs.py", "icon.png")

def front(path):
    s = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", s, re.S)
    d = {}
    if m:
        for line in m.group(1).split("\n"):
            if ":" in line:
                k, v = line.split(":", 1); d[k.strip()] = v.strip()
    return d, s

plugins = {}
for pj in sorted(glob.glob(os.path.join(root, "plugins/*/.claude-plugin/plugin.json"))):
    j = json.load(open(pj)); d = os.path.dirname(os.path.dirname(pj)); plugins[j["name"]] = (j, d)

mk = json.load(open(os.path.join(root, ".claude-plugin/marketplace.json")))
# Entries whose code lives in another (private) repo, such as Partner, have no folder here.
external = {p["name"] for p in mk["plugins"] if isinstance(p.get("source"), dict) and not str(p["source"].get("url", "")).rstrip("/").removesuffix(".git").endswith("sturdyai/sturdy-ai")}
# The test channel (channels/latest) lists every pack; the stable root catalog may hold back work in progress.
lp = os.path.join(root, "channels/latest/.claude-plugin/marketplace.json")
if os.path.exists(lp): mk["plugins"] = mk["plugins"] + [p for p in json.load(open(lp))["plugins"] if p["name"] not in {q["name"] for q in mk["plugins"]}]
external = {p["name"] for p in mk["plugins"] if isinstance(p.get("source"), dict) and not str(p["source"].get("url", "")).rstrip("/").removesuffix(".git").endswith("sturdyai/sturdy-ai")}
listed = {p["name"] for p in mk["plugins"]} - external
for n in plugins:
    if n not in listed: err(f"{n}: not listed in marketplace.json")
for n in listed:
    if n not in plugins: err(f"{n}: listed but no plugin folder")

skills = {}  # name -> (plugin, desc)
phrases = {}  # phrase -> [skill]
for pid, (j, d) in plugins.items():
    if not re.match(r"^sturdy-ai(-[a-z]+)+$", pid): err(f"{pid}: ID must be sturdy-ai-<word>")
    if pid.count("-") > 3: warn(f"{pid}: ID is longer than one word after sturdy-ai")
    word = j.get("displayName", "")
    if not word.startswith("Sturdy Ai"): err(f"{pid}: displayName must be 'Sturdy Ai · <Word>' (core: 'Sturdy Ai · Foundation')")
    elif pid != "sturdy-ai-foundation" and not word.startswith("Sturdy Ai · "): err(f"{pid}: displayName must use 'Sturdy Ai · <Word>'")
    if pid == "sturdy-ai-foundation" and word != "Sturdy Ai · Foundation": err("sturdy-ai-foundation: displayName must be 'Sturdy Ai · Foundation'")
    if not re.match(r"^\d+\.\d+\.\d+$", j.get("version", "")): err(f"{pid}: version missing or not semver")
    if j.get("license") != "PolyForm-Shield-1.0.0": err(f"{pid}: license must be PolyForm-Shield-1.0.0")
    for f in ("LICENSE", "NOTICE", "README.md"):
        if not os.path.exists(os.path.join(d, f)): err(f"{pid}: missing {f}")
    if not os.path.exists(os.path.join(d, "assets/icon.png")): err(f"{pid}: missing assets/icon.png")
    deps = [x if isinstance(x, str) else x.get("name") for x in j.get("dependencies", [])]
    deps = [x.split("@")[0] for x in deps]
    desc = j.get("description", "")
    if pid != "sturdy-ai-foundation":
        if "sturdy-ai-foundation" not in deps: err(f"{pid}: must depend on sturdy-ai-foundation")
        if pid not in AREAS and not any(desc.startswith(t) for t in TIER_PREFIX.values()):
            err(f"{pid}: add-on description must begin 'Business add-on:', 'Work add-on:' or 'Personal add-on:'")
        if pid not in AREAS:
            tier = next((k for k, v in TIER_PREFIX.items() if desc.startswith(v)), None)
            area = next((a for a, t in AREAS.items() if t == tier), None)
            if area and area not in deps: err(f"{pid}: a {tier} add-on must depend on {area}")
    sk = sorted(glob.glob(os.path.join(d, "skills/*/SKILL.md")))
    if pid != "sturdy-ai-foundation" and not (3 <= len(sk) <= 5):
        (warn if pid == "sturdy-ai-artist" else err)(f"{pid}: has {len(sk)} skills, want 3 to 5" + (" (legacy: live for one client)" if pid == "sturdy-ai-artist" else ""))
    for sp in sk:
        fm, body = front(sp); nm = fm.get("name", ""); dn = os.path.basename(os.path.dirname(sp))
        sd = fm.get("description", "")
        if nm != dn: err(f"{pid}/{dn}: name '{nm}' must match its folder")
        if len(sd) > 700: err(f"{pid}/{nm}: description is {len(sd)} chars (max 700)")
        if "<" in sd or ">" in sd: err(f"{pid}/{nm}: description has angle brackets")
        if "Use when" not in sd and "Use to" not in sd and "Use at" not in sd: warn(f"{pid}/{nm}: description has no 'Use when'")
        if "NOT for" not in sd and pid != "sturdy-ai-foundation": err(f"{pid}/{nm}: description has no 'NOT for' clause")
        if nm in skills: err(f"skill name '{nm}' used in both {skills[nm][0]} and {pid}")
        skills[nm] = (pid, sd)
        for ph in re.findall(r'"([^"]{6,60})"', sd.split("NOT for")[0]):
            phrases.setdefault(ph.lower().strip(" .,"), []).append(f"{pid}/{nm}")

for ph, who in phrases.items():
    if len(set(who)) > 1: err(f"shared trigger phrase \"{ph}\": {', '.join(sorted(set(who)))}")

for ld in local_dirs:  # the owner's own local skills must not clash either
    for sp in glob.glob(os.path.join(ld, "*/SKILL.md")) + glob.glob(os.path.join(ld, "**/.claude/skills/*/SKILL.md"), recursive=True):
        fm, _ = front(sp); nm = fm.get("name", os.path.basename(os.path.dirname(sp)))
        if nm in skills:
            (warn if skills[nm][0] == "sturdy-ai-foundation" else err)(f"skill name '{nm}' clashes with local skill {sp}" + (" (Foundation: known duplicate, the Foundation was built from local skills)" if skills[nm][0] == "sturdy-ai-foundation" else ""))
        for ph in re.findall(r'"([^"]{6,60})"', fm.get("description", "").split("NOT for")[0]):
            k = ph.lower().strip(" .,")
            if k in phrases:
                core = all(w.startswith("sturdy-ai-foundation/") for w in phrases[k])
                (warn if core else err)(f"trigger phrase \"{k}\" in {phrases[k][0]} also in local skill {nm}" + (" (Foundation: known duplicate)" if core else ""))

email_re = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
uk_mobile = re.compile(r"(?:\+44\s?7|\b07)\d[\d ]{8,10}")
for fp in glob.glob(os.path.join(root, "**/*"), recursive=True):
    if not os.path.isfile(fp) or ".git/" in fp or os.path.basename(fp) in SKIP_SCAN: continue
    try: txt = open(fp, encoding="utf-8").read()
    except Exception: continue
    rel = os.path.relpath(fp, root)
    for e in email_re.findall(txt):
        low = e.lower()
        if low in ALLOWED_EMAILS or low.endswith("@example.com") or low.endswith("@example.org") or low.endswith("@users.noreply.github.com"): continue
        if "@" in e and re.search(r"\.(png|jpg|js|svg)$", low): continue
        warn(f"{rel}: email-like text '{e}' (use name@example.com)")
    for m in uk_mobile.findall(txt):
        digits = re.sub(r"\D", "", m)
        if not (digits.startswith("447700900") or digits.startswith("07700900")): err(f"{rel}: phone number '{m.strip()}' (use +44 7700 900123)")
    for m in re.findall(r"/Users/[A-Za-z0-9._-]+", txt):
        if m != "/Users/you": err(f"{rel}: personal path '{m}' (use /Users/you/...)")
    if not rel.endswith((".sh", ".py", ".mjs", ".json", ".tsv")):
        for b in BANNED:
            if re.search(b, txt, re.I) and rel not in ("README.md",) and not rel.endswith("check-packs.py"):
                err(f"{rel}: banned term /{b}/")

print(f"{len(plugins)} plugins, {len(skills)} skills")
for w in warns: print("WARN ", w)
for e in errors: print("ERROR", e)
print("PASS" if not errors else f"FAIL ({len(errors)} errors)")
sys.exit(1 if errors else 0)
