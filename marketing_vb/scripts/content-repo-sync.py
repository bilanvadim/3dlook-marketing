#!/usr/bin/env python3
"""content-repo-sync.py — sync between 3dlook-marketing (ours) and Asel's content repo.

Her repo (asselya-sekerova/3dlook-content) is a copy of marketing_vb/ with the same
relative paths. She works there; we take CONTENT from it and give CANON back.

  status                 what differs, in both directions (read-only)
  pull <slug> [--push]   hers -> ours: only that article's or page's files, then gates, then commit
  push [--dry-run]       ours -> hers: canon + content she already has, one commit, pushed

Rules
- pull copies only whitelisted paths of one slug. Scripts, guardrails, agents and
  brand-assets never travel from her repo to ours.
- pull commits only if the article gates pass (article_package checklist). On a failed
  gate the copied files are reverted and nothing is committed.
- push never overwrites a file she changed since the last "Sync with 3dlook-marketing"
  commit in her repo. Those files are listed and skipped: pull them first.
- push never deletes anything in her repo.
- Outbound never goes to her: its files are in PUSH_NEVER, and the lines that point to
  them are dropped from the files in DROP_LINES (Vadim 2026-12-28).
"""
import argparse
import filecmp
import fnmatch
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

OURS_ROOT = Path(__file__).resolve().parents[2]          # 3dlook-marketing
OURS = OURS_ROOT / "marketing_vb"
HERS = Path(os.environ.get("CONTENT_REPO", Path.home() / "3dlook-content"))
SYNC_PREFIX = "Sync with 3dlook-marketing"

# New files of ours are added to her repo only under these roots. Elsewhere only files
# she already tracks are updated: her copy deliberately leaves out outbound, social and infra,
# and brand-assets/ and docs/ hold social files too. A new canon file there is added by hand.
PUSH_NEW_ROOTS = (
    "workspace/seo/",
    "workspace/pages/",
    "workspace/_quality/seo/",
)
PUSH_NEVER = (
    "SOURCE.md", "README.md", "QUICKSTART.md", ".gitignore",
    # outbound: she does not work on it
    "brand-assets/product-info/outbound-message1-template.md",
    "brand-assets/product-info/outbound-message2-template.md",
    "brand-assets/product-info/outbound-reply-kit.md",
    ".claude/plugins/mvb-core/0.2.0/commands/outbound.md",
    # log of our system, mostly outbound and infra
    "docs/changelog.md",
)
# Lines that start like this are left out of her copy of the file.
DROP_LINES = {"brand-assets/product-info/INDEX.md": "| `outbound-"}


def git(repo, *args, check=True):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed in {repo}:\n{r.stderr.strip()}")
    return r.stdout


def tracked(repo, sub=None):
    out = git(repo, "ls-files", "-z", *([sub] if sub else []))
    return [p for p in out.split("\0") if p]


def ours_files():
    pre = "marketing_vb/"
    return {p[len(pre):] for p in tracked(OURS_ROOT, "marketing_vb") if p.startswith(pre)}


def ensure_clean(repo):
    if git(repo, "status", "--porcelain").strip():
        sys.exit(f"{repo} has uncommitted changes; commit or stash them first.")


def refresh_hers():
    if not (HERS / ".git").is_dir():
        sys.exit(f"{HERS} is not a checkout. Clone asselya-sekerova/3dlook-content there.")
    ensure_clean(HERS)
    git(HERS, "pull", "--ff-only", "-q")


def last_sync_commit():
    return git(HERS, "log", "-1", "--format=%H", f"--grep=^{SYNC_PREFIX}").strip()


def her_changes_since_sync():
    base = last_sync_commit()
    if not base:
        return set()
    out = git(HERS, "log", f"{base}..HEAD", "--name-only", "--format=")
    return {p for p in out.split("\n") if p}


def same(a, b):
    return a.is_file() and b.is_file() and filecmp.cmp(a, b, shallow=False)


def for_hers(f):
    """Our file as it should look in her repo."""
    data = (OURS / f).read_bytes()
    if f in DROP_LINES:
        drop = DROP_LINES[f].encode()
        data = b"".join(x for x in data.splitlines(keepends=True) if not x.startswith(drop))
    return data


def in_sync(f):
    if f not in DROP_LINES:
        return same(OURS / f, HERS / f)
    return (HERS / f).is_file() and (HERS / f).read_bytes() == for_hers(f)


def slug_patterns(slug):
    return [
        f"workspace/seo/articles/{slug}/*",
        f"workspace/pages/{slug}/*",
        f"workspace/_quality/seo/*{slug}*",
        f"workspace/seo/_aeo/*{slug}*",
        f"workspace/seo/_keywords/*{slug}*",
        f"workspace/seo/_context-packs/{slug}*",
    ]


def slug_files(slug, files):
    pats = slug_patterns(slug)
    return sorted(f for f in files if any(fnmatch.fnmatch(f, p) for p in pats))


def content_slug(path):
    parts = path.split("/")
    if path.startswith("workspace/seo/articles/") and len(parts) > 4:
        return parts[3]
    if path.startswith("workspace/pages/") and len(parts) > 3:
        return parts[2]
    return None


# ---------------------------------------------------------------- status
def cmd_status(_):
    refresh_hers()
    ours, hers = ours_files(), set(tracked(HERS))
    changed = her_changes_since_sync()
    her_new, her_edit, our_new, our_edit = [], [], [], []
    for f in sorted(hers - set(PUSH_NEVER)):
        if f not in ours:
            if f.startswith(PUSH_NEW_ROOTS):      # her own files elsewhere never travel
                her_new.append(f)
        elif not in_sync(f):
            (her_edit if f in changed else our_edit).append(f)
    for f in sorted(ours - hers):
        if f.startswith(PUSH_NEW_ROOTS):
            our_new.append(f)

    def group(files):
        g = {}
        for f in files:
            g.setdefault(content_slug(f) or f, []).append(f)
        return g

    print(f"her repo: {HERS} @ {git(HERS, 'rev-parse', '--short', 'HEAD').strip()}, "
          f"last sync commit {last_sync_commit()[:8] or 'none'}")
    print(f"\nHERS -> OURS (pull): {len(her_new) + len(her_edit)} file(s)")
    for k, v in group(her_new + her_edit).items():
        print(f"  {k}  ({len(v)} file(s))")
    print(f"\nOURS -> HERS (push): {len(our_new)} new, {len(our_edit)} updated")
    for k, v in group(our_new + our_edit).items():
        print(f"  {k}  ({len(v)} file(s))")


# ---------------------------------------------------------------- pull
def cmd_pull(a):
    refresh_hers()
    ensure_clean(OURS_ROOT)
    src = slug_files(a.slug, tracked(HERS))
    if not src:
        sys.exit(f"nothing for slug '{a.slug}' in her repo (looked for: {slug_patterns(a.slug)})")
    copied = []
    for f in src:
        if not same(HERS / f, OURS / f):
            (OURS / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(HERS / f, OURS / f)
            copied.append(f)
    gone = [f for f in slug_files(a.slug, ours_files()) if f not in src]
    if not copied:
        print(f"'{a.slug}': already identical ({len(src)} file(s)).")
        return
    print(f"'{a.slug}': {len(copied)} of {len(src)} file(s) differ, copied.")
    if gone:
        print("  in ours but not in hers (kept, check by hand):")
        for f in gone:
            print(f"    {f}")

    ok, note = True, "page, no article gates"
    if (OURS / "workspace/seo/articles" / a.slug / "final.md").is_file():
        r = subprocess.run([sys.executable, "scripts/article_package.py", "checklist", a.slug, "--json"],
                           cwd=OURS, capture_output=True, text=True)
        try:
            items = json.loads(r.stdout)["items"]
            failed = [i for i in items if not i["ok"]]
            ok = r.returncode == 0 and not failed
            note = f"checklist {len(items) - len(failed)}/{len(items)}"
            for i in failed:
                print(f"  FAIL {i['key']}: {i['note']}")
        except (ValueError, KeyError):
            ok, note = False, "checklist did not run"
            print(r.stdout[-800:], r.stderr[-800:])
    if not ok and not a.force:
        git(OURS_ROOT, "checkout", "--", ".")
        git(OURS_ROOT, "clean", "-fdq", "--", *[f"marketing_vb/{f}" for f in copied])
        sys.exit(f"gates failed ({note}); nothing committed, working tree restored.")

    her_sha = git(HERS, "rev-parse", "--short", "HEAD").strip()
    git(OURS_ROOT, "add", "--", *[f"marketing_vb/{f}" for f in copied])
    git(OURS_ROOT, "commit", "-q", "-m",
        f"{a.slug}: sync from 3dlook-content {her_sha} ({len(copied)} file(s), {note})")
    print(f"committed {git(OURS_ROOT, 'rev-parse', '--short', 'HEAD').strip()} ({note}).")
    if a.push:
        git(OURS_ROOT, "push", "-q", "origin", "HEAD")
        print("pushed to origin.")


# ---------------------------------------------------------------- push
def cmd_push(a):
    refresh_hers()
    ensure_clean(OURS_ROOT)
    ours, hers = ours_files(), set(tracked(HERS))
    changed = her_changes_since_sync()
    todo, skipped = [], []
    for f in sorted(ours):
        if f in PUSH_NEVER:
            continue
        if f in hers:
            if in_sync(f):
                continue
        elif not f.startswith(PUSH_NEW_ROOTS):
            continue
        (skipped if f in changed else todo).append(f)
    only_hers = sorted(f for f in hers - ours if f not in PUSH_NEVER)

    print(f"to her repo: {len(todo)} file(s)")
    seen = {}
    for f in todo:
        seen.setdefault(content_slug(f) or f, 0)
        seen[content_slug(f) or f] += 1
    for k, n in seen.items():
        print(f"  {k}  ({n})")
    if skipped:
        print(f"SKIPPED, she changed them since the last sync ({len(skipped)}); pull first:")
        for f in skipped:
            print(f"  {f}")
    if only_hers:
        print(f"only in her repo ({len(only_hers)} file(s)), left alone.")
    if a.dry_run or not todo:
        return

    for f in todo:
        (HERS / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(OURS / f, HERS / f)
        if f in DROP_LINES:
            (HERS / f).write_bytes(for_hers(f))
    our_sha = git(OURS_ROOT, "rev-parse", "--short", "HEAD").strip()
    our_date = git(OURS_ROOT, "log", "-1", "--format=%cs").strip()
    src = HERS / "SOURCE.md"
    if src.is_file():
        import re
        text = src.read_text()
        text = re.sub(r"last synced at commit \w+ \(\d{4}-\d{2}-\d{2}\)",
                      f"last synced at commit {our_sha} ({our_date})", text)
        src.write_text(text)
    git(HERS, "add", "-A")
    git(HERS, "commit", "-q", "-m", f"{SYNC_PREFIX} {our_sha}")
    git(HERS, "push", "-q", "origin", "HEAD")
    print(f"pushed {git(HERS, 'rev-parse', '--short', 'HEAD').strip()} to her repo.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("status").set_defaults(fn=cmd_status)
    pl = s.add_parser("pull")
    pl.add_argument("slug")
    pl.add_argument("--push", action="store_true", help="push our repo after the commit")
    pl.add_argument("--force", action="store_true", help="commit even if gates fail")
    pl.set_defaults(fn=cmd_pull)
    ps = s.add_parser("push")
    ps.add_argument("--dry-run", action="store_true")
    ps.set_defaults(fn=cmd_push)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
