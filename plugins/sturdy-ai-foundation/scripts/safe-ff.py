#!/usr/bin/env python3
"""safe-ff.py — catch the live checkout up to origin/main without touching a file that has local changes.

WHY THIS EXISTS
push-paths.sh lands work on origin/main from a throwaway worktree, so local `main` never
moves and every file it pushed still reads as "modified" or "untracked" here. The old catch-up
(`git pull --rebase --autostash`) stashes all of your work in progress on every session start and
then dies on exactly those files, so the checkout falls further behind each time.

HOW IT WORKS
A plain fast-forward — git's own two-way merge (`read-tree -m -u`), the engine behind `git checkout`
— preceded by ONE index-only step. For every path that changed on main AND is not pristine here
(edited, deleted, untracked, ignored, staged), the index entry is pointed at main's version first.
Git's rule for "index already equals the target" is *keep it, write nothing*, so the file on disk
is left byte-for-byte as it was:
  - a copy identical to main's (the push-paths echo) comes out clean
  - a real local edit stays, as an ordinary diff against the new HEAD
Pristine files are updated by git exactly as any pull would. It never stashes, rebases, resets,
merges or checks out, and it is idempotent: any interrupted run is finished by the next one.

OLD COPIES OF MAIN'S OWN VERSIONS
A left-alone file that is byte-for-byte a version main held on the way to the target carries no
local content: it is what an interrupted run wrote, or a push from before the checkout caught up.
Left as "yours", it would be frozen at that version for good. So the run goes via the commit where
main held it — there the file is an identical copy and comes out clean, and the next hop updates
it like any pristine file. Still git's own rules, just applied in two steps.

WHAT A LEFT-ALONE EDIT WAS BUILT ON
When an edited file is left alone while main moves past it, the version it was edited from is
noted in .git/aios-safe-ff/bases (`<blob>\\t<path>`). push-paths.sh reads that to merge main's
newer edits with the local ones instead of overwriting them.

BLOCKERS — exit 3, nothing changed, each one named
  - main deleted a file that has local changes (git has no "keep it" rule for that)
  - a file is staged with content that exists nowhere else (index != disk != main)
  - a path is a file on one side and a folder on the other, or a submodule moved
  - local main has commits origin/main lacks

Staging state on an overlapping file is not preserved (a staged add becomes an unstaged edit);
file CONTENT always is, and the run re-hashes every such file afterwards to prove it.

Usage:  safe-ff.py [--check] [--quiet] [--no-fetch] [--branch main] [REPO]
        REPO defaults to $AIOS_REPO, else the repository this script lives in.
Prints: UP-TO-DATE | FAST-FORWARDED | WOULD-FAST-FORWARD | BLOCKED | SKIP | ERROR as the first word.
Exit:   0 done / nothing to do / skipped · 3 blocked · 1 error
"""
import argparse
import json
import os
import shutil
import stat
import subprocess
import sys
import time
import unicodedata

EXIT_OK, EXIT_ERR, EXIT_BLOCKED = 0, 1, 3
FETCH_TIMEOUT_SECS = 45
STALE_LOCK_SECS = 600
# An operation git itself has left half-done. Fast-forwarding underneath one is how the
# stranded-checkout mess started, so any of these means: do nothing, say why.
IN_PROGRESS = ("rebase-merge", "rebase-apply", "MERGE_HEAD", "CHERRY_PICK_HEAD",
               "REVERT_HEAD", "BISECT_LOG", "index.lock")
SCRUB_ENV = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_COMMON_DIR",
             "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE")


class GitError(Exception):
    def __init__(self, args, proc):
        self.proc = proc
        err = proc.stderr.decode("utf-8", "replace").strip()
        shown = " ".join(a if isinstance(a, str) else show(a) for a in args)
        super().__init__("git %s -> exit %d: %s" % (shown, proc.returncode, err))


class Stop(Exception):
    """A deliberate early exit: one status line, optional detail lines, an exit code."""

    def __init__(self, word, message, code=EXIT_OK, details=()):
        self.word, self.message, self.code, self.details = word, message, code, list(details)


class Refused(Exception):
    """One fast-forward step cannot be done. Raised before anything is changed."""

    def __init__(self, message, details=()):
        self.message, self.details = message, list(details)


class Git:
    def __init__(self, repo):
        self.repo = repo
        env = dict(os.environ)
        for key in SCRUB_ENV:          # a caller inside a git hook must not redirect us
            env.pop(key, None)
        # No prompts (hooks have no terminal), and read-only commands take no optional locks.
        env.update(GIT_TERMINAL_PROMPT="0", GIT_OPTIONAL_LOCKS="0", LC_ALL="C")
        self.env = env

    def run(self, *args, stdin=None, ok=(0,), index=None, timeout=None):
        env = self.env if index is None else dict(self.env, GIT_INDEX_FILE=index)
        proc = subprocess.run(["git", "-C", self.repo, *args], input=stdin, env=env,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
        if proc.returncode not in ok:
            raise GitError(args, proc)
        return proc

    def out(self, *args, **kw):
        return self.run(*args, **kw).stdout

    def text(self, *args, **kw):
        return self.out(*args, **kw).decode("utf-8", "replace").strip()

    def succeeds(self, *args):
        return self.run(*args, ok=(0, 1)).returncode == 0


def show(path):
    return path.decode("utf-8", "replace")


def tree_entries(git, commit):
    """path -> (mode, sha, type) for every blob/link/gitlink in a commit."""
    entries = {}
    for rec in git.out("ls-tree", "-r", "-z", commit).split(b"\0"):
        if rec:
            meta, path = rec.split(b"\t", 1)
            mode, kind, sha = meta.split(b" ")
            entries[path] = (mode, sha, kind)
    return entries


def index_entries(git, index=None):
    """path -> (mode, sha) for stage-0 index entries."""
    entries = {}
    for rec in git.out("ls-files", "-s", "-z", index=index).split(b"\0"):
        if rec:
            meta, path = rec.split(b"\t", 1)
            mode, sha, stage = meta.split(b" ")
            if stage == b"0":
                entries[path] = (mode, sha)
    return entries


class Worktree:
    """What is physically on disk at a repo-relative path — the ground truth git status summarises."""

    def __init__(self, git, root, ignorecase, filemode, symlinks=True):
        self.git, self.root = git, os.fsencode(root)
        self.ignorecase, self.filemode, self.symlinks = ignorecase, filemode, symlinks
        self._lstat, self._names = {}, {}

    def lstat(self, rel):
        if rel not in self._lstat:
            try:
                self._lstat[rel] = os.lstat(os.path.join(self.root, rel))
            except OSError:
                self._lstat[rel] = None
        return self._lstat[rel]

    def _exact(self, parent, name):
        # On a case-insensitive disk `File.md` answers for `file.md`. A case-only rename on main
        # must not make the old file look like an untracked copy of the new one.
        if parent not in self._names:
            try:
                listing = os.listdir(os.path.join(self.root, parent) if parent else self.root)
            except OSError:
                listing = []
            self._names[parent] = {unicodedata.normalize("NFC", os.fsdecode(n)) for n in listing}
        return unicodedata.normalize("NFC", os.fsdecode(name)) in self._names[parent]

    def probe(self, rel):
        """-> (kind, mode). kind is one of:
        missing · file · link · dir · other
        under-file — a parent of this path is not a real folder, so nothing can live here
        case-clash — only a differently-cased name exists on this case-insensitive disk"""
        parts = rel.split(b"/")
        for i in range(1, len(parts)):
            st = self.lstat(b"/".join(parts[:i]))
            if st is None:
                return ("missing", None)
            if not stat.S_ISDIR(st.st_mode):
                return ("under-file", None)
        st = self.lstat(rel)
        if st is None:
            return ("missing", None)
        if self.ignorecase:
            for i in range(len(parts)):
                if not self._exact(b"/".join(parts[:i]), parts[i]):
                    return ("case-clash", None)
        if stat.S_ISLNK(st.st_mode):
            return ("link", b"120000")
        if stat.S_ISDIR(st.st_mode):
            return ("dir", None)
        if stat.S_ISREG(st.st_mode):
            return ("file", b"100755" if st.st_mode & 0o100 else b"100644")
        return ("other", None)

    def files_under(self, rel):
        """Every non-directory physically inside a folder, repo-relative."""
        found = []
        for base, dirs, names in os.walk(os.path.join(self.root, rel)):
            for name in names:
                found.append(os.path.relpath(os.path.join(base, name), self.root))
            found.extend(os.path.relpath(os.path.join(base, d), self.root)
                         for d in dirs if os.path.islink(os.path.join(base, d)))
        return found

    def rehash(self, paths):
        """Current blob ids for paths, probed afresh (None where no longer a file or link)."""
        self._lstat.clear()
        self._names.clear()
        kinds = {p: self.probe(p)[0] for p in paths}
        got = self.hashes([p for p in paths if kinds[p] == "file"], [p for p in paths if kinds[p] == "link"])
        return {p: got.get(p) for p in paths}

    def hashes(self, files, links):
        """Blob ids git would store for these paths, honouring the repo's clean filters."""
        result = {}
        # --stdin-paths reads one path per line and C-unquotes any line that starts with a double
        # quote, so names with a line break or a leading quote are hashed one at a time instead.
        awkward = [f for f in files if b"\n" in f or f.startswith(b'"')]
        batch = [f for f in files if f not in set(awkward)]
        if batch:
            out = self.git.out("hash-object", "--stdin-paths", stdin=b"\n".join(batch) + b"\n")
            shas = out.split(b"\n")[:len(batch)]
            if len(shas) != len(batch) or not all(shas):
                raise RuntimeError("hash-object returned %d ids for %d files" % (len(shas), len(batch)))
            result.update(zip(batch, shas))
        for rel in awkward:
            result[rel] = self.git.out("hash-object", "--", b"./" + rel).strip()
        for rel in links:
            target = os.readlink(os.path.join(self.root, rel))
            result[rel] = self.git.out("hash-object", "-t", "blob", "--stdin", stdin=target).strip()
        return result


def same(a, b, filemode):
    """Two (mode, sha) entries match — ignoring the exec bit when the repo does."""
    if a is None or b is None:
        return a is b
    if a[1] != b[1]:
        return False
    if a[0] == b[0]:
        return True
    return (not filemode) and {a[0], b[0]} <= {b"100644", b"100755"}


def fold(path):
    return unicodedata.normalize("NFC", os.fsdecode(path)).casefold()


def classify(git, wt, head, target):
    """Sort every path that differs between HEAD and the target.

    update  — pristine here; git writes main's version (or removes it)
    echo    — not pristine, but already identical to main; index-only, comes out clean
    kept    — not pristine and different from main; index-only, file left as it is
    blockers — (reason, path) pairs; any one stops the run
    """
    changed = [p for p in git.out("diff-tree", "-r", "-z", "--no-renames", "--name-only",
                                  head, target).split(b"\0") if p]
    base, theirs, index = tree_entries(git, head), tree_entries(git, target), index_entries(git)
    plan = {"update": [], "echo": [], "kept": [], "blockers": [], "preseed": {}, "absent": []}
    # Sparse-checkout paths are deliberately not on disk; re-seeding one would drop its
    # skip-worktree bit and make it read as deleted. Leave those entirely to git.
    sparse = {rec[2:] for rec in git.out("ls-files", "-t", "-z").split(b"\0") if rec[:2] == b"S "}
    block = lambda reason, path: plan["blockers"].append((reason, path))

    probes, files, links = {}, [], []
    folded = {}

    def twins(path):
        """Tracked paths that differ from this one only by letter-case or unicode form."""
        if not folded:
            for p in index:
                folded.setdefault(fold(p), []).append(p)
        return [p for p in folded.get(fold(path), ()) if p != path]

    def same_file(a, b):
        sa, sb = wt.lstat(a), wt.lstat(b)
        return bool(sa and sb) and (sa.st_dev, sa.st_ino) == (sb.st_dev, sb.st_ino)

    for path in changed:
        kind, mode = wt.probe(path)
        if kind == "case-clash":
            # File.md -> file.md on main: the old name answers for the new one on this disk.
            # Fine when the on-disk file is the tracked one being renamed; a clash otherwise.
            kind = "missing" if (path not in index and twins(path)) else "case-untracked"
        elif kind in ("file", "link", "dir") and path not in index and path not in base:
            # Same trap, asked of the disk rather than of core.ignorecase (which can be wrong, and
            # says nothing about café vs café): if this new name is physically the very file a
            # tracked twin owns, nothing of its own exists here yet.
            if any(same_file(path, twin) for twin in twins(path)):
                kind, mode = "missing", None
        probes[path] = (kind, mode)
        if kind == "file":
            files.append(path)
        elif kind == "link":
            links.append(path)
    hashes = wt.hashes(files, links)
    plan["hashes"] = hashes

    # Pass 1 — what is on disk, and is it exactly what HEAD and the index say it should be?
    facts = {}
    for path in changed:
        b, t, i = base.get(path), theirs.get(path), index.get(path)
        kind, mode = probes[path]
        gitlink = bool((b and b[2] == b"commit") or (t and t[2] == b"commit"))
        b2, t2 = (b[:2] if b else None), (t[:2] if t else None)
        disk = None
        if kind in ("file", "link"):
            if not wt.filemode and kind == "file" and i and i[0] in (b"100644", b"100755"):
                mode = i[0]          # core.fileMode=false: git trusts the index's exec bit
            disk = (mode, hashes[path])
        if not wt.symlinks and kind == "file" and i and i[0] == b"120000":
            disk = (b"120000", disk[1])   # core.symlinks=false: a link is checked out as a small file
        pristine = (not gitlink and kind in ("file", "link", "missing")
                    and same(i, b2, wt.filemode) and same(disk, i, wt.filemode)) or path in sparse
        facts[path] = (b2, t2, i, kind, disk, pristine, gitlink)
    plan["facts"] = facts
    going = {p for p, f in facts.items() if f[5] and f[1] is None}   # pristine, removed on main

    # Pass 2 — decide.
    for path in changed:
        b2, t2, i, kind, disk, pristine, gitlink = facts[path]
        if gitlink:
            block("submodule pointer changed on main", path)
        elif pristine:
            plan["update"].append(path)
        elif kind == "case-untracked":
            block("differs only by letter-case from an untracked file here", path)
        elif kind == "other":
            block("not a regular file here", path)
        elif kind == "under-file":
            # A parent is a file. Fine only if main is turning that file into this folder.
            parts = path.split(b"/")
            parent_going = any(b"/".join(parts[:n]) in going for n in range(1, len(parts)))
            if t2 is None and i is None:
                plan["update"].append(path)       # main removed it and it is already gone here
            elif t2 is not None and i is None and parent_going:
                plan["update"].append(path)
            else:
                block("a parent folder is a file here", path)
        elif kind == "dir":
            # A folder sits where main wants a file. Fine only if main is removing everything in
            # it — git overwrites IGNORED files without asking, so never leave that call to git.
            if t2 is not None and i is None and all(os.fsencode(f) in going for f in wt.files_under(path)):
                plan["update"].append(path)
            else:
                block("a folder here, a file on main", path)
        elif t2 is None:
            if disk is not None:
                block("deleted on main, but changed here", path)
            elif i is not None and not same(i, b2, wt.filemode):
                block("staged content exists nowhere else (deleted on disk and on main)", path)
            else:
                plan["echo"].append(path)         # deleted on both sides
                plan["absent"].append(path)
                if i is not None:
                    plan["preseed"][path] = (i, None)
        elif (i is not None and not same(i, b2, wt.filemode)
              and not same(i, t2, wt.filemode) and not same(i, disk, wt.filemode)):
            block("staged content differs from the file on disk and from main (if you did not stage it: git restore --staged)", path)
        else:
            (plan["echo"] if same(disk, t2, wt.filemode) else plan["kept"]).append(path)
            if disk is None:
                plan["absent"].append(path)
            if i != t2:
                plan["preseed"][path] = (i, t2)
    return plan


def index_info(entries, zero):
    """`update-index --index-info` input: point each path at an entry, or remove it (None)."""
    out = []
    for path, entry in entries:
        mode, sha = entry if entry else (b"0", zero)
        out.append(mode + b" " + sha + b"\t" + path + b"\0")
    return b"".join(out)


def restore_preseed(git, preseed, zero):
    """Put pre-seeded index entries back, but only where they are still what we set."""
    current = index_entries(git)
    back = [(p, old) for p, (old, new) in preseed.items() if current.get(p) == new]
    if back:
        git.run("update-index", "-z", "--index-info", stdin=index_info(back, zero))
    return len(back)


def recover_pending(git, pending_path, head, zero):
    """Finish tidying after a run that was killed between its two index steps."""
    try:
        with open(pending_path) as fh:
            saved = json.load(fh)
    except FileNotFoundError:
        return
    except (OSError, ValueError):
        saved = None
    try:
        if saved and saved.get("head") == head:
            unhex = lambda e: None if e is None else (bytes.fromhex(e[0]), bytes.fromhex(e[1]))
            preseed = {bytes.fromhex(p): (unhex(old), unhex(new)) for p, old, new in saved["entries"]}
            restore_preseed(git, preseed, zero)
    except (TypeError, ValueError, KeyError, AttributeError, GitError):
        pass            # unreadable marker: drop it rather than wedge every future run
    _unlink(pending_path)


def write_pending(pending_path, head, target, preseed):
    hexed = lambda e: None if e is None else [e[0].hex(), e[1].hex()]
    with open(pending_path + ".tmp", "w") as fh:
        json.dump({"head": head, "target": target,
                   "entries": [[p.hex(), hexed(old), hexed(new)] for p, (old, new) in preseed.items()]}, fh)
    os.replace(pending_path + ".tmp", pending_path)


def lock_is_dead(lock_dir):
    """The run that took this lock is gone (killed), or the lock is too old to believe."""
    try:
        with open(os.path.join(lock_dir, "pid")) as fh:
            os.kill(int(fh.read().strip()), 0)
    except ProcessLookupError:
        return True
    except (OSError, ValueError):
        pass                            # no pid yet, or not ours to signal: fall back to its age
    try:
        return time.time() - os.stat(lock_dir).st_mtime >= STALE_LOCK_SECS
    except OSError:
        return False


def take_lock(lock_dir):
    for attempt in (1, 2):
        try:
            os.mkdir(lock_dir)
            with open(os.path.join(lock_dir, "pid"), "w") as fh:
                fh.write(str(os.getpid()))
            return
        except FileExistsError:
            if attempt == 2 or not lock_is_dead(lock_dir):
                raise Stop("SKIP", "another safe-ff run is in progress")
            release_lock(lock_dir)      # a killed run left it behind


def release_lock(lock_dir):
    _unlink(os.path.join(lock_dir, "pid"))
    try:
        os.rmdir(lock_dir)
    except OSError:
        pass


def load_bases(path):
    """path -> blob id of the version a left-alone local edit was built on."""
    bases = {}
    try:
        with open(path, "rb") as fh:
            for line in fh.read().split(b"\n"):
                sha, tab, name = line.partition(b"\t")
                if tab and sha and name:
                    bases[name] = sha
    except OSError:
        pass
    return bases


def save_bases(path, bases):
    if not bases:
        return _unlink(path)
    with open(path + ".tmp", "wb") as fh:
        fh.write(b"".join(sha + b"\t" + name + b"\n" for name, sha in sorted(bases.items())))
    os.replace(path + ".tmp", path)


def tidy_bases(git, wt, bases, head):
    """Forget a base once its file is back in step with HEAD (pushed, merged, or reverted)."""
    if not bases:
        return bases
    kinds = {p: wt.probe(p)[0] for p in bases}
    hashes = wt.hashes([p for p in bases if kinds[p] == "file"], [])
    tracked = {}
    for rec in git.out("--literal-pathspecs", "ls-tree", "-r", "-z", head, "--", *bases).split(b"\0"):
        if rec:
            meta, name = rec.split(b"\t", 1)
            tracked[name] = meta.split(b" ")[2]
    return {p: sha for p, sha in bases.items() if p in hashes and hashes[p] != tracked.get(p)}


def note_bases(plan, bases, filemode):
    """A tracked file edited here, left alone while main moved past it: remember what it was
    edited from. The oldest note wins — that is the version both sides have in common."""
    for path in plan["kept"]:
        b2, t2, i, kind, disk, pristine, gitlink = plan["facts"][path]
        if (kind == "file" and b2 and b2[0] != b"120000" and same(i, b2, filemode)
                and b"\t" not in path and b"\n" not in path):
            bases.setdefault(path, b2[1])


def landed_at(git, wt, head, target, plan):
    """For each left-alone file that is byte-for-byte a version main held between head and target:
    the first commit where main held it. Such a file has no local content to protect."""
    found = {}
    span = "%s..%s" % (head, target)
    for path in plan["kept"]:
        disk = plan["facts"][path][4]
        if disk is None:
            continue
        touching = git.out("--literal-pathspecs", "rev-list", "--first-parent", "--ancestry-path",
                           "--reverse", span, "--", path).split()
        for commit in touching:
            rec = git.out("--literal-pathspecs", "ls-tree", "-z", commit, "--", path)
            if rec and commit.decode() != target:
                mode, kind, sha = rec.split(b"\t", 1)[0].split(b" ")
                if same((mode, sha), disk, wt.filemode):
                    found[path] = commit.decode()
                    break
    return found


def prepare(git, wt, root, head, target, zero, tmp_index):
    """Plan one fast-forward and rehearse it on a copy of the index. Changes nothing.

    git checks every path before it writes any, so a refusal in the rehearsal means the real run
    would refuse too — and nothing has been touched yet."""
    plan = classify(git, wt, head, target)
    if plan["blockers"]:
        raise Refused("%d file(s) in the way" % len(plan["blockers"]),
                      ["%s: %s" % (reason, show(path)) for reason, path in plan["blockers"]])
    plan["seed"] = index_info([(p, new) for p, (old, new) in plan["preseed"].items()], zero)
    shutil.copyfile(os.path.join(root, git.text("rev-parse", "--git-path", "index")), tmp_index)
    git.run("update-index", "-q", "--refresh", index=tmp_index, ok=(0, 1))
    if plan["seed"]:
        git.run("update-index", "-z", "--index-info", stdin=plan["seed"], index=tmp_index)
    rehearsal = git.run("read-tree", "-n", "-m", "-u", head, target, index=tmp_index, ok=tuple(range(256)))
    if rehearsal.returncode != 0:
        raise Refused("git refused the fast-forward",
                      rehearsal.stderr.decode("utf-8", "replace").strip().splitlines()[:12])
    return plan


def apply(git, wt, head, target, zero, plan, pending_path):
    """Carry out a rehearsed plan: index-only pre-seed, git's own two-way merge, move the branch."""
    span = "%s..%s" % (head[:8], target[:8])
    # Refresh is the stat-cache tidy `git status` does anyway; read-tree compares by stat alone
    # and would call a touched-but-identical file "modified" without it.
    git.run("update-index", "-q", "--refresh", ok=(0, 1))
    if plan["preseed"]:
        write_pending(pending_path, head, target, plan["preseed"])
        git.run("update-index", "-z", "--index-info", stdin=plan["seed"])
    try:
        git.run("read-tree", "-m", "-u", head, target)
    except GitError as exc:
        restore_preseed(git, plan["preseed"], zero)
        _unlink(pending_path)
        raise Stop("BLOCKED", "%s — git stopped part-way; none of your changed files were touched, "
                   "and the next run picks up where this one stopped" % span, EXIT_BLOCKED,
                   exc.proc.stderr.decode("utf-8", "replace").strip().splitlines()[:12])
    _unlink(pending_path)               # the index is final from here; nothing left to put back
    try:
        git.run("update-ref", "-m", "safe-ff: fast-forward to %s" % target[:8], "HEAD", target, head)
    except GitError as exc:
        raise Stop("ERROR", "%s — files are up to date but the branch pointer would not move; "
                   "the next run finishes it" % span, EXIT_ERR, [str(exc)])
    git.run("update-ref", "ORIG_HEAD", head)

    # The promise, checked rather than assumed: no file we left alone has changed by one byte.
    protected = [p for p in plan["echo"] + plan["kept"] if p in plan["hashes"]]
    after = wt.rehash(protected)
    altered = [p for p in protected if after[p] != plan["hashes"][p]]
    altered += [p for p in plan["absent"] if wt.probe(p)[0] not in ("missing", "case-clash", "under-file")]
    if altered:
        raise Stop("ERROR", "INTEGRITY — %d file(s) that should have been left alone differ from before "
                   "the run (changed by it, or edited while it ran)" % len(altered), EXIT_ERR,
                   [show(p) for p in altered[:20]])


def run(args):
    repo = args.repo or os.environ.get("AIOS_REPO")
    if not repo:
        here = os.path.dirname(os.path.abspath(__file__))
        probe = subprocess.run(["git", "-C", here, "rev-parse", "--show-toplevel"],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        repo = probe.stdout.decode().strip()
        if probe.returncode != 0 or not repo:
            raise Stop("ERROR", "no repository given and this script is not inside one", EXIT_ERR)
    git = Git(repo)
    try:
        root = git.text("rev-parse", "--show-toplevel")
        git_dir = git.text("rev-parse", "--absolute-git-dir")
    except GitError:
        raise Stop("ERROR", "%s is not a git checkout" % repo, EXIT_ERR)
    git = Git(root)

    branch = git.run("symbolic-ref", "-q", "--short", "HEAD", ok=(0, 1)).stdout.decode().strip()
    if branch != args.branch:
        raise Stop("SKIP", "checkout is on '%s', not '%s'" % (branch or "a detached HEAD", args.branch))
    # A ref lock would let the files be updated and then stop the branch pointer from moving.
    for name in IN_PROGRESS + ("HEAD.lock", "refs/heads/%s.lock" % args.branch):
        if os.path.exists(os.path.join(git_dir, name)):
            raise Stop("SKIP", "git is mid-operation here (%s)" % name)
    if git.out("ls-files", "-u", "-z"):
        raise Stop("BLOCKED", "the index has unresolved merge conflicts", EXIT_BLOCKED)

    state_dir = os.path.join(git_dir, "aios-safe-ff")
    lock_dir = os.path.join(git_dir, "aios-safe-ff.lock")
    tmp_index = os.path.join(state_dir, "index.tmp.%d" % os.getpid())
    os.makedirs(state_dir, exist_ok=True)
    take_lock(lock_dir)
    try:
        return locked(args, git, root, state_dir, tmp_index)
    finally:
        _unlink(tmp_index)
        _unlink(tmp_index + ".lock")
        release_lock(lock_dir)


def locked(args, git, root, state_dir, tmp_index):
    pending_path = os.path.join(state_dir, "pending.json")
    bases_path = os.path.join(state_dir, "bases")
    remote_ref = "refs/remotes/origin/%s" % args.branch
    if not args.no_fetch:
        try:
            git.run("fetch", "-q", "origin", args.branch, timeout=FETCH_TIMEOUT_SECS)
        except (GitError, subprocess.TimeoutExpired):
            raise Stop("SKIP", "can't reach origin — will catch up next run")
    try:
        head = git.text("rev-parse", "--verify", "-q", "HEAD^{commit}")
        target = git.text("rev-parse", "--verify", "-q", remote_ref + "^{commit}")
    except GitError:
        raise Stop("SKIP", "no %s to fast-forward to" % remote_ref)
    zero = b"0" * len(head)
    short = lambda sha: sha[:8]
    config = lambda key, default: (git.run("config", "--bool", key, ok=(0, 1)).stdout.decode().strip() or default)
    settings = (config("core.ignorecase", "false") == "true", config("core.filemode", "true") == "true",
                config("core.symlinks", "true") == "true")
    disk = lambda: Worktree(git, root, *settings)      # a fresh look at the disk for every step
    is_ancestor = lambda a, b: git.succeeds("merge-base", "--is-ancestor", a, b)

    bases = load_bases(bases_path)

    def settle_bases():
        """Runs on every exit path of a real run, so the notes never outlive their reason."""
        try:
            save_bases(bases_path, tidy_bases(git, disk(), bases, git.text("rev-parse", "HEAD")))
        except Exception:
            pass                        # a note-keeping hiccup must never fail the catch-up

    if not args.check:
        recover_pending(git, pending_path, head, zero)
    if head == target:
        if not args.check:
            settle_bases()
        raise Stop("UP-TO-DATE", short(head))
    if not is_ancestor(head, target):
        ahead = git.text("rev-list", "--count", "%s..%s" % (target, head))
        if is_ancestor(target, head):
            raise Stop("SKIP", "local %s is %s commit(s) ahead of origin — nothing to fast-forward" % (args.branch, ahead))
        raise Stop("BLOCKED", "local %s has %s commit(s) origin/%s lacks — needs a human, not a fast-forward"
                   % (args.branch, ahead, args.branch), EXIT_BLOCKED)

    commits = git.text("rev-list", "--count", "%s..%s" % (head, target))
    span = "%s..%s" % (short(head), short(target))
    try:
        first = prepare(git, disk(), root, head, target, zero, tmp_index)
    except Refused as no:
        raise Stop("BLOCKED", "%s — %s, nothing changed" % (span, no.message), EXIT_BLOCKED, no.details)
    old_copies = landed_at(git, disk(), head, target, first)

    def report(word, refreshed):
        differ = [p for p in first["kept"] if p not in refreshed]
        counts = "%s commit(s), %d file(s) updated, %d local file(s) left untouched (%d already match main, %d differ)" % (
            commits, len(first["update"]) + len(refreshed), len(first["echo"]) + len(differ),
            len(first["echo"]), len(differ))
        if refreshed:
            counts += "; %d of the updated were old copies of main's own earlier versions" % len(refreshed)
        return Stop(word, "%s — %s" % (span, counts), EXIT_OK, ["yours differs from main: %s" % show(p) for p in differ])

    if args.check:
        raise report("WOULD-FAST-FORWARD", set(old_copies))

    try:
        # Go via each commit where an old copy matches main, oldest first. Best effort: a hop
        # that cannot be made is skipped, and that file simply stays as it is.
        chain = git.text("rev-list", "--first-parent", "--ancestry-path", "--reverse", "%s..%s" % (head, target)).split()
        here, plan = head, first
        for hop in sorted(set(old_copies.values()), key=lambda c: chain.index(c) if c in chain else len(chain)):
            if hop in (here, target) or not (is_ancestor(here, hop) and is_ancestor(hop, target)):
                continue
            try:
                hop_plan = prepare(git, disk(), root, here, hop, zero, tmp_index)
            except Refused:
                continue
            apply(git, disk(), here, hop, zero, hop_plan, pending_path)
            note_bases(hop_plan, bases, settings[1])
            here, plan = hop, None
        if plan is None:
            try:
                plan = prepare(git, disk(), root, here, target, zero, tmp_index)
            except Refused as no:
                raise Stop("BLOCKED", "%s — caught up as far as %s, then: %s" % (span, short(here), no.message),
                           EXIT_BLOCKED, no.details)
        apply(git, disk(), here, target, zero, plan, pending_path)
        note_bases(plan, bases, settings[1])
    finally:
        settle_bases()

    # Which of the files first left alone were old copies that git has since brought up to date?
    watched = [p for p in first["kept"] if p in first["hashes"]]
    now = disk().rehash(watched)
    raise report("FAST-FORWARDED", {p for p in watched if now[p] != first["hashes"][p]})


def _unlink(path):
    try:
        os.remove(path)
    except OSError:
        pass


def main():
    parser = argparse.ArgumentParser(description="Fast-forward the live checkout to origin without touching local changes.")
    parser.add_argument("repo", nargs="?", help="checkout to fast-forward (default: $AIOS_REPO, else this script's repo)")
    parser.add_argument("--check", action="store_true", help="report what would happen; change nothing")
    parser.add_argument("--quiet", action="store_true", help="print the status line only")
    parser.add_argument("--no-fetch", action="store_true", help="use origin/<branch> as already fetched")
    parser.add_argument("--branch", default="main")
    args = parser.parse_args()
    try:
        run(args)
        stop = Stop("ERROR", "finished without a verdict", EXIT_ERR)
    except Stop as exc:
        stop = exc
    except Exception as exc:                 # never die silently inside a hook
        stop = Stop("ERROR", "%s: %s" % (type(exc).__name__, exc), EXIT_ERR)
    print("%s %s" % (stop.word, stop.message))
    if not args.quiet:
        for line in stop.details[:40]:
            print("  - %s" % line)
        if len(stop.details) > 40:
            print("  - … and %d more" % (len(stop.details) - 40))
    return stop.code


if __name__ == "__main__":
    sys.exit(main())
