#!/usr/bin/env python3
"""outbound_pack.py — compact inputs and mechanical gates for outbound steps 2-6.

WHY THIS EXISTS
---------------
Measured 2026-09-28 with `scripts/pack-cost.py` on two campaigns run the same day:

    2026-09-14-eu-erakulis-similar    56.2M tokens  ~$73   125 contacts
    2026-09-27-uk-bariatric-prequal   26.8M tokens  ~$35    74 contacts

Almost none of that was writing. A subagent started at ~20K tokens of context, climbed to
150-240K, and then held it for 34-72 requests, each of which re-reads the whole context.
What filled it:

  * `hypothesis.md` (49 KB) read by every agent, when message-sequencer needs ~3 KB of it;
  * `compliance.md`, `proof-points.md`, `accuracy-formulations.md`, another campaign's
    STATUS.md, read whole for a handful of lines each;
  * profile dumps every agent built for itself out of the 749 KB raw export (15-71 KB);
  * one Bash or Write round per person, plus detector loops;
  * four validation rounds, three of which only added people Vadim had named.

And the coordinator, one long session on the largest model, was 57% of the bill.

So the same split as `social_pack.py` and `article_package.py`: agents write and judge,
code does everything that has one right answer. Every command prints a summary of at most
~2 KB and writes the full report to a file, because whatever a script prints lands in the
caller's context and is re-billed on every later request of that session.

    next             where a campaign stands and the exact next command
    sales-nav-query  step 2 -> the Sales Navigator filter Vadim pastes (titles, not companies)
    compact          step 4 input: one row per person, ~70 chars each, with mechanical flags
    card             the campaign's rules for one stage, cut verbatim from hypothesis.md
    apply-decisions  step 4 output: decisions.csv -> people-validated.csv, identity kept
    skipped          who was left out, grouped by function, seniors first (goes in report 1)
    promote          add named people to SEND without an agent round
    profiles         step 5 input: batch plan + one compact profile card per person
    split-messages   step 5 output: one batch file -> per-person files, then the gate
    check-messages   the gate: completeness, limits, signature, bans, detector, repetition
    qc-prompt        what quality-controller is asked to read after a stage, and nothing more
    build-import     step 6: one closely.io CSV for everyone, check-import, import-log.md

Shared logic is imported from `outbound-pipeline.py` and `outbound-registry.py`, not copied.
Stdlib only: pandas is not installed anywhere on this box.

USAGE
    scripts/outbound_pack.py next            [--campaign <slug> | --find "<words>"]
    scripts/outbound_pack.py sales-nav-query --campaign <slug>
    scripts/outbound_pack.py compact         --campaign <slug>
    scripts/outbound_pack.py card            --campaign <slug> --for validate|messages [--check]
    scripts/outbound_pack.py apply-decisions --campaign <slug> [--in decisions.csv]
    scripts/outbound_pack.py skipped         --campaign <slug>
    scripts/outbound_pack.py promote         --campaign <slug> --names "A; B" | --file pool.csv
    scripts/outbound_pack.py profiles        --campaign <slug> [--max 35]
    scripts/outbound_pack.py split-messages  --campaign <slug> --in messages/_batch-<name>.md
    scripts/outbound_pack.py check-messages  --campaign <slug> [--batch <name>]
    scripts/outbound_pack.py qc-prompt       --campaign <slug> --stage hypothesis|validate|messages
    scripts/outbound_pack.py build-import    --campaign <slug> [--overwrite] [--out-dir D]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import difflib
import importlib.util
import json
import os
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


PIPE = _load("outbound_pipeline", HERE / "outbound-pipeline.py")
REG = PIPE.REG
norm_company = REG.norm_company
norm_linkedin = REG.norm_linkedin
pick = REG.pick
rel = PIPE.rel

OWNER = {"katerina": "Katerina", "nick": "Nick", "olena": "Olena",
         "katya": "Kateryna", "vadim": "Vadim", "hlib": "Hlib"}
CAPS = {1: 600, 2: 550}


def caps_of(fm: dict) -> dict[int, int]:
    """Message caps for one campaign. Default 600/550; a hypothesis may raise them with
    `message_max_chars: 900` (both) or `message_max_chars: 900/800` (Vadim's call,
    first used 2026-11-18 for the London GLP-1 campaigns)."""
    v = str((fm or {}).get("message_max_chars") or "").strip()
    nums = [int(x) for x in re.findall(r"\d+", v)]
    if not nums:
        return dict(CAPS)
    return {1: nums[0], 2: nums[1] if len(nums) > 1 else nums[0]}

# How Vadim names a profile in a request. "Лена" is olena, not a new person.
PROFILE_ALIASES = {
    "olena": ("olena", "lena", "elena", "олена", "лена", "лены", "лени", "елена"),
    "katerina": ("katerina", "катерина", "катерины", "катерини", "galich"),
    "katya": ("katya", "катя", "кати", "kateryna"),
    "nick": ("nick", "нік", "ник", "ніка", "ника"),
    "vadim": ("vadim", "вадим", "вадима"),
    "hlib": ("hlib", "гліб", "гліба", "глеб", "глеба", "gleb"),
}

_TRANSLIT = str.maketrans({
    "а": "a", "б": "b", "в": "v", "г": "g", "ґ": "g", "д": "d", "е": "e", "є": "e",
    "ё": "e", "ж": "zh", "з": "z", "и": "i", "і": "i", "ї": "i", "й": "i", "к": "k",
    "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
    "у": "u", "ф": "f", "х": "h", "ц": "c", "ч": "ch", "ш": "sh", "щ": "sch", "ы": "y",
    "э": "e", "ю": "yu", "я": "ya", "ь": "", "ъ": "", "'": "", "’": "",
})


def translit(s: str) -> str:
    return s.lower().translate(_TRANSLIT)


# ------------------------------------------------------------------ small helpers

def campaigns_root() -> Path:
    return ROOT / "workspace" / "outbound" / "campaigns"


def cdir_of(slug: str) -> Path:
    d = campaigns_root() / slug
    if not d.is_dir():
        have = sorted(p.name for p in campaigns_root().iterdir()
                      if p.is_dir() and not p.name.startswith("_"))
        print(f"✗ no campaign `{slug}`. Existing:\n  " + "\n  ".join(have), file=sys.stderr)
        sys.exit(2)
    return d


def read_csv(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return [dict(r) for r in csv.DictReader(fh)]


def write_csv(path: Path, rows: list[dict], cols: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def today() -> str:
    return dt.date.today().isoformat()


def frontmatter(text: str) -> dict:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    out: dict = {}
    if not m:
        return out
    for line in m.group(1).splitlines():
        if ":" not in line or line[:1] in (" ", "#", "-"):
            continue
        k, v = line.split(":", 1)
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            out[k.strip()] = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
        else:
            out[k.strip()] = v.strip("'\"")
    return out


def h2_sections(text: str) -> list[tuple[str, str]]:
    """[(heading, whole section incl. its ### children)], frontmatter dropped."""
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    out = []
    for part in re.split(r"(?m)^(?=## )", body):
        if part.startswith("## "):
            out.append((part.splitlines()[0][3:].strip(), part.rstrip() + "\n"))
    return out


def md_section(path: Path, *needles: str, level: str = "##") -> str:
    """Sections of a markdown file whose heading contains any needle (case-insensitive)."""
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8")
    # Cut at the next heading of the same OR a higher level: splitting on "### " alone let
    # "### Aggregate" run on through "## Pricing" and "## Funding" into the messages card.
    parts = re.split(rf"(?m)^(?=#{{1,{len(level)}}} )", text)
    keep = [p.rstrip() for p in parts
            if p.startswith(level + " ")
            and any(n.lower() in p.splitlines()[0].lower() for n in needles)]
    return "\n\n".join(keep)


def icp_segment(path: Path, product: str, number: str) -> str:
    """`## {number}. …` from the product's own part of icp-detail.md.

    Both products number their segments from 1, so a bare "1. " match handed the
    validator FitXpress §1 AND Mobile Tailor §1 ("MTM Brands & Tailors"), 2026-09-29.
    """
    h1 = "# Mobile Tailor ICP" if product.startswith("mobile") else "# FitXpress ICP"
    parts = re.split(r"(?m)^(?=# )", path.read_text(encoding="utf-8"))
    part = next((x for x in parts if x.startswith(h1)), "")
    secs = re.split(r"(?m)^(?=## )", part)
    return "\n\n".join(s.rstrip() for s in secs if s.startswith(f"## {number}. "))


def demote(md: str, by: int = 1) -> str:
    """Push every heading down, so quoted material nests under the card's own headings."""
    return re.sub(r"(?m)^(#+) ", lambda m: "#" * (len(m.group(1)) + by) + " ", md)


def pid_of(url: str) -> str:
    u = norm_linkedin(url or "")
    return (u.rsplit("/", 1)[-1] if u else "").lower()[:64]


def company_slug_of_url(url: str) -> str:
    m = re.search(r"linkedin\.com/company/([^/?#]+)", (url or "").lower())
    return m.group(1) if m else ""


def hypothesis_of(cdir: Path) -> tuple[str, dict]:
    p = cdir / "hypothesis.md"
    if not p.exists():
        print(f"✗ no hypothesis.md in {rel(cdir)}", file=sys.stderr)
        sys.exit(2)
    text = p.read_text(encoding="utf-8")
    return text, frontmatter(text)


def profile_of(cdir: Path, fm: dict | None = None) -> str:
    fm = fm if fm is not None else hypothesis_of(cdir)[1]
    return (fm.get("profile") or REG.infer_profile(cdir.name) or "").strip()


def calendar_link(profile: str, fm: dict | None = None) -> str:
    # A campaign can name its own booking page: `calendar_link:` in the hypothesis
    # frontmatter (2026-12-07, CES 2027 invitations book booth slots on 3dlook.ai/meet-us/,
    # not the sender's own calendar). Without it, the profile's calendar from the template.
    own = str((fm or {}).get("calendar_link") or "").strip()
    if own.startswith(("http://", "https://")):
        return own
    t = ROOT / "brand-assets" / "product-info" / "outbound-message2-template.md"
    if not t.exists():
        return ""
    m = re.search(rf"(?m)^\|\s*{re.escape(profile)}\s*\|\s*(https?://\S+)\s*\|", t.read_text())
    return m.group(1) if m else ""


def referral_call(fm: dict) -> bool:
    """Frontmatter `referral_call: yes`: referral people get context and a call offer too.

    Vadim, 2026-10-07 (`2026-10-07-eu-weight-loss-nutrition`): no bare "who owns X?".
    «в первом сообщении вопрос а во втором звонок»: Message 1 is context plus a question,
    with no call ask and no link; Message 2 is the call offer with the calendar link, in
    every lane. Vadim made it the default the same day («для всех»): a hypothesis created
    on or after 2026-10-07 gets it without the key. Older campaigns keep the older rule
    for referral people (a short ask, no pitch, link optional, no number) so a re-run of
    the gate on a sent campaign does not repaint it; `referral_call: no` opts out."""
    v = str(fm.get("referral_call", "")).strip().lower()
    if v:
        return v in ("yes", "true", "required")
    return str(fm.get("created", "")).strip()[:10] >= "2026-10-07"


# The stricter message gate, 2026-11-05 (us-insurance-underwriting, 277 people, QC 12/20
# twice; Vadim «роби все»). Writers left every soft note in place, so what QC kept finding
# became failures: the same sentence at one company, an M1 that never names the company, a
# shared hook word, a call line that is not the last line or offers no call. Hard for
# hypotheses created on or after this day, a note before it, so a re-run of the gate on a
# sent campaign does not repaint it; `strict_gate: yes|no` overrides the date.
STRICT_SINCE = "2026-11-05"


def strict_gate(fm: dict) -> bool:
    v = str(fm.get("strict_gate", "")).strip().lower()
    if v:
        return v in ("yes", "true")
    return str(fm.get("created", "")).strip()[:10] >= STRICT_SINCE


def account_facts_state(hyp_text: str) -> tuple[str, int]:
    """("missing" | "placeholder" | "ok", bullet count) for `### Account facts`.

    2026-11-05: the US insurance hypothesis still carried the template's "Not written yet"
    when step 5 began; the card was built from it without a word, and only the coordinator's
    memory of the LatAm lesson (writers given no company facts lean on the job title)
    stopped ten batches from starting on it."""
    m = re.search(r"(?ms)^### Account facts[^\n]*\n(.*?)(?=^#{2,3} |\Z)", hyp_text)
    if not m:
        return "missing", 0
    bullets = len(re.findall(r"(?m)^- \*\*[^*\n]+:\*\*", m.group(1)))
    return ("ok" if bullets else "placeholder"), bullets


def raw_index(cdir: Path) -> dict[str, dict]:
    """person_id -> raw Sales Navigator row, keys lower-cased."""
    out: dict[str, dict] = {}
    raw = cdir / "sales-nav-raw"
    for f in sorted(raw.glob("*.csv"), key=PIPE.raw_order) if raw.exists() else []:
        for r in read_csv(f):
            low = {(k or "").strip().lower(): (v or "") for k, v in r.items()}
            pid = pid_of(low.get("linkedin_url", ""))
            if pid and pid not in out:
                out[pid] = low
    return out


def clip(s: str, n: int) -> str:
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def snapshot(path: Path) -> Path | None:
    """Keep the previous version next to the file as <stem>-vN-<date>.<ext>."""
    if not path.exists():
        return None
    n = 1
    while True:
        dst = path.with_name(f"{path.stem}-v{n}-{today()}{path.suffix}")
        if not dst.exists() and not list(path.parent.glob(f"{path.stem}-v{n}-*{path.suffix}")):
            break
        n += 1
    shutil.copy2(path, dst)
    return dst


# ------------------------------------------------------------------ shortlist / groups

def shortlist(cdir: Path) -> list[dict]:
    for name in ("companies-verified.csv", "companies.csv"):
        p = cdir / name
        if p.exists():
            return read_csv(p)
    return []


def group_map(cdir: Path) -> dict[str, str]:
    """company slug -> group name.

    A multi-brand group is written in the shortlist as "FitCoach (Welltech)",
    "DoFasting (Kilo Health)". The parenthetical is a group only when two or more rows
    share it: "Activerse (Diet & Training by Ann)" is one company with a product name.
    """
    rows = shortlist(cdir)
    # A country or city in brackets is a disambiguator, not a holding: "Clinica Alemana
    # (Chile)", "RedSalud (Chile)" and three more were merged into one group "Chile"
    # (2026-12-15 latam-glp1-programs), which miscounts the per-group cap.
    places = {pick(r, k).strip().lower() for r in rows
              for k in ("hq_country", "hq_city") if pick(r, k).strip()}
    paren = Counter()
    for r in rows:
        for inner in re.findall(r"\(([^)]*)\)", pick(r, "company_name", "company")):
            if inner.strip().lower() in places:
                continue
            paren[inner.strip()] += 1
    out: dict[str, str] = {}
    for r in rows:
        name = pick(r, "company_name", "company")
        if not name:
            continue
        inner = [x.strip() for x in re.findall(r"\(([^)]*)\)", name)]
        grp = next((x for x in inner if paren[x] >= 2), None)
        base = re.sub(r"\([^)]*\)", " ", name).strip(" -,")
        out[norm_company(PIPE.clean_company(name))] = grp or base or name
        for k in PIPE.shortlist_keys(name):
            out.setdefault(k, grp or base or name)
    return out


def group_name_forms(cdir: Path) -> dict[str, set[str]]:
    """group name -> every name form of the shortlist rows in it, brackets included.

    group_map cuts "(FORME, CLMBR)" off "Interactive Strength (FORME, CLMBR)", so the gate
    only knew the holding name, which the account facts ban in copy (2026-11-20)."""
    gmap = group_map(cdir)
    out: dict[str, set[str]] = {}
    for r in shortlist(cdir):
        name = pick(r, "company_name", "company")
        if not name:
            continue
        grp = gmap.get(norm_company(PIPE.clean_company(name)))
        if grp:
            out.setdefault(grp, set()).update(company_names(name))
    return out


def group_of(row: dict, gmap: dict[str, str]) -> str:
    g = (row.get("group") or "").strip()
    if g:
        return g
    slug = (row.get("company_slug") or "").strip()
    if slug in gmap:
        return gmap[slug]
    for k in PIPE.company_keys(row.get("company_name", "")):
        if k in gmap:
            return gmap[k]
    return (row.get("company_name") or "?").strip()


def shortlist_company_urls(cdir: Path) -> dict[str, set[str]]:
    """group name -> LinkedIn company slugs the shortlist knows for it."""
    gmap = group_map(cdir)
    out: dict[str, set[str]] = defaultdict(set)
    for r in shortlist(cdir):
        name = pick(r, "company_name", "company")
        g = gmap.get(norm_company(PIPE.clean_company(name)), name)
        s = company_slug_of_url(pick(r, "linkedin_url", "company_linkedin_url"))
        if s:
            out[g].add(s)
    return out


# ------------------------------------------------------------------ who is being sent

def validated_rows(cdir: Path) -> list[dict]:
    p = cdir / "people-validated.csv"
    return read_csv(p) if p.exists() else []


def expected_people(cdir: Path) -> tuple[list[dict], str]:
    """The people messages are written for, and where that list came from.

    New flow: `send == SEND` in people-validated.csv (apply-decisions and promote fill it).
    Older campaigns: people-approved.csv if Vadim's checkpoint wrote one, else PASS rows.
    """
    rows = validated_rows(cdir)
    if any((r.get("send") or "").strip() for r in rows):
        return ([r for r in rows if (r.get("send") or "").strip().upper() == "SEND"],
                "people-validated.csv (send == SEND)")
    ap = cdir / "people-approved.csv"
    if ap.exists():
        return read_csv(ap), "people-approved.csv"
    keep = [r for r in rows
            if (r.get("decision") or "").strip().upper() == "PASS"
            or str(r.get("vadim_approved_weak", "")).lower() in ("true", "1", "yes")]
    return keep, "people-validated.csv (decision == PASS)"


def wave_of(row: dict) -> int:
    w = re.sub(r"\D", "", str(row.get("wave") or ""))
    return int(w) if w else 1


# ================================================================== next

def resolve_campaign(find: str) -> list[str]:
    words = [w for w in re.split(r"[\s,.;]+", find.lower()) if len(w) > 2]
    prof = None
    rest = []
    for w in words:
        hit = next((p for p, al in PROFILE_ALIASES.items() if w in al), None)
        if hit:
            prof = hit
        else:
            rest.append(translit(w))
    scored = []
    for d in sorted(campaigns_root().iterdir(), reverse=True):
        if not d.is_dir() or d.name.startswith("_"):
            continue
        tokens = d.name.split("-")[3:]
        score = 0.0
        if prof:
            p = REG.infer_profile(d.name)
            hp = d / "hypothesis.md"
            if hp.exists():
                p = frontmatter(hp.read_text(encoding="utf-8")).get("profile") or p
            if p != prof:
                continue
            score += 1
        for w in rest:
            best = max((difflib.SequenceMatcher(None, w, t).ratio() for t in tokens),
                       default=0)
            if best >= 0.72:
                score += best
        if score > 0:
            scored.append((score, d.name))
    scored.sort(key=lambda x: (-x[0], x[1]), reverse=False)
    top = scored[0][0] if scored else 0
    return [n for s, n in sorted(scored, key=lambda x: (-x[0], x[1])) if s >= top - 0.01]


NEXT_STEPS = {
    0: ["/outbound hypothesis"],
    1: ["Vadim approves the hypothesis (status: approved)", "/outbound research {slug}",
        "signal list (flow: signal): scripts/outbound_pack.py companies-from-list --campaign {slug}"],
    2: ["scripts/outbound_pack.py sales-nav-query --campaign {slug}",
        "VADIM: run that filter in Sales Navigator, export into sales-nav-raw/",
        "or Apollo: scripts/apollo-pull.py search --campaign {slug}   (free, prints credits)",
        "     then: scripts/apollo-pull.py enrich --campaign {slug} --max-credits N"],
    3: ["scripts/outbound-pipeline.py extract-people --campaign {slug} --dry-run   (then without)",
        "scripts/outbound-registry.py check --profile {profile} --input <campaign>/people-raw.csv --output <campaign>/people-checked.csv",
        "scripts/outbound_pack.py compact --campaign {slug}",
        "scripts/outbound_pack.py prefilter --campaign {slug}",
        "scripts/outbound_pack.py card --campaign {slug} --for validate",
        "/outbound validate {slug}"],
    4: ["CHECKPOINT: Vadim approves the list (icp-validation-summary.md + skipped pools)",
        "scripts/outbound_pack.py promote --campaign {slug} --names \"...\"   (if he adds people)",
        "scripts/outbound_pack.py facts --campaign {slug}   (then one company-researcher in facts mode if it lists any)",
        "scripts/outbound_pack.py card --campaign {slug} --for messages",
        "scripts/outbound_pack.py profiles --campaign {slug}",
        "/outbound messages {slug}"],
    5: ["scripts/outbound_pack.py check-messages --campaign {slug}",
        "CHECKPOINT: Vadim approves the texts",
        "scripts/outbound_pack.py build-import --campaign {slug}"],
    6: ["VADIM: import the CSVs into closely.io and start the campaign",
        "scripts/outbound-registry.py record --campaign {slug} --profile {profile}",
        "replies arrive by the nightly cron (closely-pull.py pull-all)"],
    7: ["/outbound responses {slug}   (the nightly job does this by itself)"],
    8: ["metrics-final.json, then /outbound analyze {slug}"],
    9: ["/outbound analyze {slug}"],
}


def cmd_next(args) -> int:
    if args.campaign:
        slugs = [args.campaign]
    elif args.find:
        slugs = resolve_campaign(args.find)
        if not slugs:
            print(f"✗ nothing matches «{args.find}». `outbound-registry.py status` lists all.",
                  file=sys.stderr)
            return 1
        if len(slugs) > 1:
            print(f"«{args.find}» matches {len(slugs)} campaigns, newest first:")
    else:
        print("✗ give --campaign or --find", file=sys.stderr)
        return 2

    for slug in slugs[:4]:
        cdir = cdir_of(slug)
        stage, blocked = REG.stage_of(cdir)
        idx = int(stage.split("·")[0].strip() or 0)
        fm = frontmatter((cdir / "hypothesis.md").read_text(encoding="utf-8")) \
            if (cdir / "hypothesis.md").exists() else {}
        profile = fm.get("profile") or REG.infer_profile(slug) or "?"
        print(f"\ncampaign   {slug}  ({profile} · {fm.get('product', '?')} · "
              f"hypothesis {fm.get('status', 'missing')})")
        print(f"stage      {stage}   blocked on: {blocked}")

        facts = []
        sl = shortlist(cdir)
        if sl:
            facts.append(f"companies {len(sl)}")
        raw = cdir / "sales-nav-raw"
        if raw.exists():
            n = sum(len(read_csv(f)) for f in raw.glob("*.csv"))
            facts.append(f"sales-nav-raw {n} rows")
        if (cdir / "people-raw.csv").exists():
            facts.append(f"people-raw {len(read_csv(cdir / 'people-raw.csv'))}")
        v = validated_rows(cdir)
        if v:
            exp, _ = expected_people(cdir)
            facts.append(f"validated {len(v)} (to send {len(exp)})")
            have = sum(1 for p in exp if (cdir / "messages" / f"{p.get('person_id')}.md").exists())
            if (cdir / "messages").exists():
                facts.append(f"messages {have}/{len(exp)}")
        imps = sorted(cdir.glob("closelyhq-import*.csv"))
        if imps:
            facts.append("import " + "+".join(str(len(read_csv(f))) for f in imps))
        print("files      " + " · ".join(facts))

        lock = cdir / PIPE.LOCK_NAME
        if lock.exists() and (cdir / "hypothesis.md").exists():
            cur, _ = PIPE.scope_hash((cdir / "hypothesis.md").read_text(encoding="utf-8"))
            was = json.loads(lock.read_text()).get("scope_hash")
            print("scope      " + ("unchanged since the list was built" if cur == was
                                   else "CHANGED since the list was built: hypothesis-gate --stamp"))
        print("next")
        for line in NEXT_STEPS.get(min(idx, 9), ["—"]):
            print("  " + line.format(slug=slug, profile=profile))
    return 0


# ================================================================== sales-nav-query

EXCLUDE_TITLES = ("Engineer", "Developer", "Designer", "Recruiter", "Accountant",
                  "Support", "Intern", "Assistant", "Scrum Master", "QA")


TITLE_WORD = re.compile(r"\b(officer|chief|c[etofpm]o|founder|director|head|vp|vice president|"
                        r"president|manager|lead|owner|gm|partner|staff)\b", re.I)


def expand_titles(text: str) -> list[str]:
    """The persona bullet is prose; Sales Navigator wants one title per term.

    "VP / Head / Director of Growth, Retention or Engagement" is nine titles: the heads
    carry over to the bare tails that follow them. A fenced ```titles block in the
    hypothesis skips all of this, and is what hypothesis-generator now writes.
    """
    out: list[str] = []
    for chunk in re.split(r";|\n", text):
        chunk = re.sub(r"\([^)]*\)", "", chunk)
        chunk = re.sub(r"\bsince \d{4}-\d{2}-\d{2}( also)?\b", "", chunk).strip(" .-*")
        heads: list[str] = []
        for item in chunk.split(","):
            for piece in re.split(r"\bor\b|\band\b", item):
                piece = piece.strip(" .")
                if not piece:
                    continue
                m = re.match(r"(.+?)\s+of\s+(.+)", piece)
                if m and "/" in m.group(1):
                    heads = [h.strip() for h in m.group(1).split("/") if h.strip()]
                    out += [f"{h} of {m.group(2).strip()}" for h in heads]
                elif m and "/" in m.group(2):
                    heads = [m.group(1).strip()]
                    out += [f"{heads[0]} of {t.strip()}" for t in m.group(2).split("/")
                            if t.strip()]
                elif "/" in piece:
                    out += [x.strip() for x in piece.split("/") if x.strip()]
                    heads = []
                elif heads and not TITLE_WORD.search(piece):
                    out += [f"{h} of {piece}" for h in heads]
                else:
                    out.append(piece)
                    heads = []
    seen, uniq = set(), []
    for t in out:
        t = re.sub(r"\s+", " ", t)
        if 2 < len(t) < 60 and t.lower() not in seen:
            seen.add(t.lower())
            uniq.append(t)
    return uniq


def titles_from_hypothesis(text: str) -> tuple[list[str], str]:
    m = re.search(r"```titles\n(.*?)```", text, re.S)
    if m:
        return [t.strip() for t in m.group(1).splitlines() if t.strip()], "```titles block"
    m = re.search(r"\*\*Titles to include:?\*\*:?\s*(.+)", text)
    if m:
        return expand_titles(m.group(1)), "«Titles to include» bullet"
    return [], ""


def cmd_sales_nav_query(args) -> int:
    cdir = cdir_of(args.campaign)
    text, fm = hypothesis_of(cdir)
    profile = profile_of(cdir, fm)
    rows = []
    for r in shortlist(cdir):
        owner = PIPE.geo_profile(pick(r, "hq_country", "country", "hq"))
        if profile and owner and owner != REG.market_profile(profile) and not PIPE.geo_waived(cdir):
            continue
        f = PIPE.fit_of(r)
        if f and f not in PIPE.FIT_OK:
            continue
        rows.append(r)
    if not rows:
        print("✗ no shortlisted companies: run step 2 first", file=sys.stderr)
        return 2
    titles, src = titles_from_hypothesis(text)
    if not titles:
        print("✗ the hypothesis names no titles. Add a fenced ```titles block (one title per\n"
              "  line) under «Target buyer persona», or a «**Titles to include:**» bullet.",
              file=sys.stderr)
        return 1

    boolean = " OR ".join(f'"{t}"' for t in titles)
    exclude = " OR ".join(f'"{t}"' for t in EXCLUDE_TITLES)
    out = [f"# Sales Navigator pull — {cdir.name}", "",
           f"Profile: **{profile}** · generated {today()} from the hypothesis ({src}).", "",
           "**Pull by TITLE inside the company list, never by company alone.** A company-only",
           "pull returns whole staff lists: 276 of 321 people (86%) on the 2026-09-28 EU export",
           "and 72 of 98 on the UK one were never candidates, and the real buyers (CPO, Head of",
           "Product, brand GMs) were missing from both.", "",
           f"## 1. Current company ({len(rows)})", ""]
    for r in rows:
        url = pick(r, "linkedin_url", "company_linkedin_url")
        out.append(f"- {pick(r, 'company_name', 'company')}" + (f" — {url}" if url else ""))
    out += ["", f"## 2. Current job title ({len(titles)} titles)", "",
            "Paste into «Current job title» (Boolean):", "", "```", boolean, "```", "",
            "Exclude:", "", "```", f"NOT ({exclude})", "```", "",
            "## 3. Export", "",
            f"Save the CSV into `{rel(cdir / 'sales-nav-raw')}/`, then:", "", "```",
            f"scripts/outbound_pack.py next --campaign {cdir.name}", "```", ""]
    dst = cdir / "sales-nav-query.md"
    dst.write_text("\n".join(out), encoding="utf-8")
    print(f"✓ {rel(dst)}: {len(rows)} companies × {len(titles)} titles")
    print("  titles: " + clip(", ".join(titles), 400))
    return 0


# ================================================================== compact (step 4 input)

COMPACT_COLS = ["person_id", "full_name", "title", "group", "location", "headline",
                "earlier_roles", "flags"]


def strip_employment(s: str) -> str:
    return re.sub(r"\s*[.·]\s*(full-?time|part-?time|self-?employed|contract|freelance|"
                  r"internship|temporary|seasonal|apprenticeship|permanent|undefined)\b",
                  "", s or "", flags=re.I)


LEGAL_TAIL = re.compile(r"^(inc|llc|ltd|limited|plc|corp|co|gmbh|ag|pty|lp|llp)\.?$", re.I)


def split_roles(experience: str) -> list[str]:
    """'Title at Company, Title at Company' -> one item per role.

    Sales Navigator and Apollo both join roles with ", ", and titles carry commas of their
    own: "EA to Amanda Blanc, Group Chief Executive Officer at Aviva" is ONE role. A plain
    split made the title's tail a fake earlier role on 30+ Aviva rows (2026-10-23) and hid
    `empty-profile` from single-role people. A piece without " at " is the head of the next
    role's title, so it is glued on; a bare legal suffix ("Inc.") goes back to the company.
    """
    roles: list[str] = []
    buf: list[str] = []
    for part in strip_employment(experience).split(", "):
        if not part.strip():
            continue
        # "Inc." after a company, or the rest of "BAPRAS (British Association of Plastic, …)"
        if roles and not buf and (LEGAL_TAIL.match(part.strip())
                                  or roles[-1].count("(") > roles[-1].count(")")):
            roles[-1] += ", " + part
            continue
        buf.append(part)
        if " at " in part:
            roles.append(", ".join(buf))
            buf = []
    if buf:                              # trailing pieces with no " at ": a company's tail
        if roles:
            roles[-1] += ", " + ", ".join(buf)
        else:
            roles.append(", ".join(buf))
    return roles


def legit_company_pages(people: list[dict], raw: dict[str, dict], gmap: dict[str, str],
                        urls: dict[str, set[str]]) -> dict[str, set[str]]:
    """group -> company pages that really are that group.

    Not "the page in the shortlist": all 104 Welltech people sit on `welltech22` while the
    shortlist lists the brands' own pages. A page is the group's when the shortlist names
    it OR several of the group's people are on it; what is left is an outlier.

    This does NOT catch every name collision. An export pulled by company attaches the
    real company page to everyone in it, "Founder KILO Akustik" included, so that one is
    only visible in the headline, which is why `compact` keeps the headline.
    """
    seen: dict[str, Counter] = defaultdict(Counter)
    for p in people:
        r = raw.get(p.get("person_id", ""), {})
        s = company_slug_of_url(r.get("company linkedin_url", ""))
        if s:
            seen[group_of(p, gmap)][s] += 1
    out: dict[str, set[str]] = {}
    for g, c in seen.items():
        total = sum(c.values())
        out[g] = set(urls.get(g) or ()) | {s for s, n in c.items()
                                           if n >= 3 or n >= 0.2 * total}
    return out


def person_flags(p: dict, raw: dict, profile: str, grp: str,
                 urls: dict[str, set[str]]) -> list[str]:
    flags = []
    if raw:
        cslug = company_slug_of_url(raw.get("company linkedin_url", ""))
        known = urls.get(grp) or set()
        if cslug and known and cslug not in known:
            flags.append(f"other-company-page:{cslug}")
        roles = split_roles(raw.get("experience", ""))
        if not raw.get("bio", "").strip() and not raw.get("skills", "").strip() and len(roles) <= 1:
            flags.append("empty-profile")
        owner = PIPE.geo_profile(raw.get("location", ""))
        if profile and owner and owner != REG.market_profile(profile):
            flags.append(f"geo:{owner}")
    else:
        flags.append("not-in-raw-export")
    return flags


HEADLINE_FILLER = {"at", "bei", "chez", "of", "and", "the", "a", "an", "in", "for", "to",
                   "inc", "llc", "ltd", "co", "corp", "company"}
HEADLINE_ABBREV = {"sr": "senior", "snr": "senior", "jr": "junior", "dir": "director",
                   "mgr": "manager", "mgmt": "management", "mngr": "manager",
                   "vp": "vice president", "svp": "senior vice president",
                   "evp": "executive vice president", "avp": "assistant vice president",
                   "gm": "general manager", "md": "managing director"}


def _headline_words(s: str) -> set[str]:
    out = set()
    for w in re.findall(r"[^\W_]+", (s or "").lower()):
        out.update(HEADLINE_ABBREV.get(w, w).split())
    return out - HEADLINE_FILLER


def headline_if_new(headline: str, title: str, company: str) -> str:
    """The headline only when it has a word the title and the company name do not.

    It used to cut everything after "at"/"@" and drop any headline that contained the
    title or was 80% like it. That hid "VP, Data Product" under the title "VP, Product",
    "... | Onboarding & Activation" after a repeated title, and the brand list after
    "Founder & CEO @ Interactive Strength" (2026-11-20, us-connected-fitness, QC caught it).
    Abbreviations are expanded first, so "Sr. Director" against "Senior Director" adds nothing.
    """
    h = clip(headline, 100)
    if not h:
        return ""
    extra = _headline_words(h) - _headline_words(title) - _headline_words(company)
    return h if extra else ""


def cmd_compact(args) -> int:
    cdir = cdir_of(args.campaign)
    src = cdir / "people-raw.csv"
    if not src.exists():
        print(f"✗ no people-raw.csv in {rel(cdir)}: run extract-people first", file=sys.stderr)
        return 2
    _, fm = hypothesis_of(cdir)
    profile = profile_of(cdir, fm)
    people = read_csv(src)
    raw = raw_index(cdir)
    gmap = group_map(cdir)
    urls = legit_company_pages(people, raw, gmap, shortlist_company_urls(cdir))

    checked = {}
    cp = cdir / "people-checked.csv"
    if cp.exists():
        checked = {r.get("person_id"): r for r in read_csv(cp)}

    rows, flagged = [], Counter()
    for p in people:
        pid = p.get("person_id") or pid_of(pick(p, "person_linkedin_url", "linkedin_url"))
        r = raw.get(pid, {})
        grp = group_of(p, gmap)
        flags = person_flags(p, r, "" if PIPE.geo_waived(cdir) else profile, grp, urls)
        ex = checked.get(pid, {})
        if (ex.get("exclusion_flag") or "").strip():
            flags.append("registry:" + clip(ex.get("exclusion_reason", "excluded"), 40))
        elif "history: " in (ex.get("exclusion_reason") or ""):
            flags.append("history:" + clip(ex["exclusion_reason"].split("history: ", 1)[1], 40))
        for f in flags:
            flagged[f.split(":")[0]] += 1
        title = p.get("title", "")
        exp = split_roles(r.get("experience", ""))
        rows.append({
            "person_id": pid,
            "full_name": p.get("full_name") or f"{p.get('first_name','')} {p.get('last_name','')}".strip(),
            "title": clip(title, 90),
            "company_name": p.get("company_name", ""),
            "group": grp,
            "location": clip(r.get("location") or p.get("location_country", ""), 30),
            "seniority": p.get("seniority", ""),
            "headline": headline_if_new(r.get("headline", ""), title, p.get("company_name", "")),
            "earlier_roles": clip(", ".join(exp[1:3]), 90),
            "flags": " ".join(flags),
        })
    write_csv(cdir / "people-compact-all.csv", rows, COMPACT_COLS)
    if getattr(args, "only_undecided", False):
        # 2026-12-17 (P5): a top-up. Only people with no decision yet go to the validator,
        # which appends theirs and keeps the `## Rulings` of the first round.
        done = decided_ids(cdir)
        before = len(rows)
        rows = [r for r in rows if r["person_id"] not in done]
        print(f"  --only-undecided: {before - len(rows)} already decided, {len(rows)} to judge")
    dst = cdir / "people-compact.csv"
    write_csv(dst, rows, COMPACT_COLS)
    size = dst.stat().st_size
    print(f"✓ {rel(dst)}: {len(rows)} people, {size:,} bytes "
          f"(raw export: {sum(f.stat().st_size for f in (cdir / 'sales-nav-raw').glob('*.csv')):,})")
    by_grp = Counter(r["group"] for r in rows)
    print("  groups: " + ", ".join(f"{g} {n}" for g, n in by_grp.most_common(12)))
    if flagged:
        print("  flags:  " + ", ".join(f"{k} {n}" for k, n in flagged.most_common()))
    return 0


# ================================================================== card

CARD_SECTIONS = {
    # "open questions": the validator's summary must ask Vadim the hypothesis's own open
    # questions by number. Three QCs in a row (2026-09-29, 09-29, 10-02) marked it down for
    # dropping or renumbering them, because the card never carried the list.
    "validate": ("target buyer persona", "anti-case", "exclusion", "decisions",
                 "feature screen", "company types in scope", "open questions"),
    "messages": ("rules for steps", "use case", "message angle", "outreach language",
                 "decisions"),
}

BATCH_FORMAT = """\
Write ONE file per batch, `messages/_batch-<batch>.md`, in exactly this shape:

    @@@ <person_id>
    hook: <the specific thing about this person or company the opener stands on>
    proof: <the fact cited, and its source file>
    --- M1
    Hi <first name>,

    <message 1>

    <signature>
    --- M2
    Hi <first name>,

    <message 2>

    <signature>

Then run `scripts/outbound_pack.py split-messages --campaign <slug> --in <that file>`.
It writes the per-person files, counts characters, runs the detector and every ban, and
prints ONLY what failed. Fix those entries in the batch file and run it again. Do not write
per-person files yourself, do not count characters yourself, do not run the detector
yourself.
"""


SLOTS_FORMAT = """\
**This campaign writes SLOTS, not whole messages (`messages: slots`, P4).** The script adds the
greeting («Hi <greet as>,»), the pack's boundary line and, for US health campaigns, the compliance
line (both after your `link` sentence), the page URL, the calendar link (alone, after `ask`) and the
signature. Never write any of them yourself. An easy out («or point me to whoever…») goes in
`question` or `value`, never in `ask` next to the calendar.
Write ONE file per batch, `messages/_batch-<batch>.md`, in exactly this shape:

    @@@ <person_id>
    hook: <the specific thing about this person or company the opener stands on>
    proof: <the fact cited, and its source file>
    --- M1
    opener: <1-2 sentences: the post hook or profile detail, and the pain about the method>
    product: <1-2 sentences: what FitXpress adds here, with one specific from the facts>
    question: <ONE question, the only «?» in Message 1>
    --- M2
    value: <1-2 sentences: one point Message 1 did not use>
    link: <one sentence of your own with {page} where the page URL goes; nothing right after {page}>
    ask: <the closing call offer, one sentence. With a calendar profile the script puts the
          booking link alone on the next line, so the sentence leads into it («…, book a slot
          here:»); never an easy out right before it. Without a calendar: a soft ask>

Each slot is one paragraph. No URLs, no labels («On scale:»), no greeting, no signature inside a
slot. Two people at one company never share a slot's first six words. Then run
`scripts/outbound_pack.py split-messages --campaign <slug> --in <that file>`: it assembles the
messages, counts characters, runs the detector and every ban, and prints ONLY what failed. Fix
those slots and run it again.
"""

def use_case_file(fm: dict, text: str) -> Path | None:
    d = ROOT / "brand-assets" / "product-info" / "use-cases"
    name = fm.get("use_case")
    if name and (d / f"{name}.md").exists():
        return d / f"{name}.md"
    hits = Counter(re.findall(r"use-cases/([a-z0-9-]+)\.md|\b((?:fx|mt)-[a-z-]+)\.md", text))
    for (a, b), _ in hits.most_common():
        f = d / f"{a or b}.md"
        if f.exists():
            return f
    return None


def bullets_about(section: str, word: str) -> str:
    """Top-level bullets of a section (with their sub-bullets) that mention `word`."""
    # `word` has to be in the bullet's opening, where its subject is named. Anywhere in the
    # bullet also caught the falsification criterion, which only mentions messages.
    keep, cur = [], []

    def flush():
        if not cur:
            return
        lead = re.match(r"[-*] \*\*(.+?)\*\*", cur[0])
        if re.search(word, lead.group(1) if lead else cur[0][:40], re.I):
            keep.append("\n".join(cur).rstrip())

    for line in section.splitlines()[1:]:
        if re.match(r"[-*] ", line):
            flush()
            cur = [line]
        elif cur:
            cur.append(line)
    flush()
    return "\n".join(keep)


def integration_time_rule(text: str) -> str | None:
    """"ban" when the hypothesis forbids an integration-time figure, "m1" when only in
    Message 1, None when it says nothing. Hypotheses word it as "No integration-time
    figure", "No integration time, market … figures", "no integration-time figure in
    Message 1"."""
    hits = [m.group(0) for m in re.finditer(r"(?i)\bno\b[^.\n]{0,30}?\bintegration[- ]time"
                                            r"[^.\n]*", text)]
    if not hits:
        return None
    return "m1" if all(re.search(r"(?i)message 1|\bM1\b", h) for h in hits) else "ban"


# ================================================================== shared rules + facts cache
# 2026-12-17, Vadim «так, роби все» after the pipeline-cost study: hypothesis.md had grown to
# 100-171 KB, its "Rules for steps 3-5" ~85% identical between campaigns on the same page, and
# Account facts were written by the opus hypothesis-generator (18% of a campaign's tokens).
# Now: shared rules packs + a per-company facts cache that research writes and every later
# campaign reuses.
RULES_DIR = ROOT / "workspace" / "outbound" / "rules"
FACTS_DIR = ROOT / "workspace" / "outbound" / "account-facts"
FACTS_FRESH_DAYS = 90
PREFILTER_FILE = "decisions-prefilter.md"


def rule_packs(fm: dict) -> list[Path]:
    v = (fm or {}).get("rules") or []
    if isinstance(v, str):
        v = [x.strip() for x in v.strip("[]").split(",")]
    return [RULES_DIR / f"{str(n).strip()}.md" for n in v if str(n).strip()]


def pack_body(pk: Path, stage: str) -> str | None:
    """A pack's text for one card. The validate card takes only its people/persona sections;
    the messages card takes everything but those. None when the pack does not exist."""
    if not pk.exists():
        return None
    body = re.sub(r"\A---\n.*?\n---\n", "", pk.read_text(encoding="utf-8"), flags=re.S)
    secs = h2_sections(body)
    if not secs:
        return body.strip() if stage == "messages" else ""
    people = [s for title, s in secs if re.search(r"validat|people|persona", title, re.I)]
    rest = [s for title, s in secs if not re.search(r"validat|people|persona", title, re.I)]
    return "\n".join(people if stage == "validate" else rest).strip()


def packs_hash(fm: dict) -> str:
    import hashlib
    data = b"".join(p.read_bytes() for p in rule_packs(fm) if p.exists())
    return hashlib.sha1(data).hexdigest()[:8] if data else ""


def facts_file(group: str) -> Path:
    return FACTS_DIR / f"{norm_company(group) or 'unknown'}.md"


def facts_state(group: str) -> tuple[str, str]:
    """('fresh'|'stale'|'missing', checked date) for one company's cache file."""
    f = facts_file(group)
    if not f.exists():
        return "missing", ""
    checked = frontmatter(f.read_text(encoding="utf-8")).get("checked", "")
    try:
        age = (dt.date.today() - dt.date.fromisoformat(checked)).days
    except ValueError:
        return "stale", checked
    return ("fresh" if age <= FACTS_FRESH_DAYS else "stale"), checked


def send_groups(cdir: Path, review: bool = False, except_angles: tuple[str, ...] = ()) -> dict[str, list[dict]]:
    """group -> people to send; with review=True also the REVIEW (WEAK) people, so one research
    round can settle «company fit unclear» before the checkpoint (2026-12-17)."""
    people, _ = expected_people(cdir)
    if review:
        people = people + [r for r in validated_rows(cdir)
                           if (r.get("send") or "").strip().upper() == "REVIEW"
                           and (r.get("recommended_message_angle") or "").strip() not in except_angles]
    gmap = group_map(cdir)
    out: dict[str, list[dict]] = defaultdict(list)
    for p in people:
        out[group_of(p, gmap)].append(p)
    return dict(out)


def cached_facts(cdir: Path) -> tuple[dict[str, tuple[Path, str, str]], list[str]]:
    """group -> (file, fact bullets, checked) for groups with people to send; and the groups
    with no cache file at all."""
    found, missing = {}, []
    for grp in sorted(send_groups(cdir)):
        f = facts_file(grp)
        if not f.exists():
            missing.append(grp)
            continue
        text = f.read_text(encoding="utf-8")
        bullets = "\n".join(l for l in text.splitlines() if l.startswith("- **"))
        if bullets:
            found[grp] = (f, bullets, frontmatter(text).get("checked", ""))
        else:
            missing.append(grp)
    return found, missing


def decided_ids(cdir: Path) -> set[str]:
    out: set[str] = set()
    for n in ("decisions.md", "decisions.txt", "decisions.csv", PREFILTER_FILE):
        f = cdir / n
        if f.exists():
            out |= {(r.get("person_id") or "").strip().lower() for r in read_decisions(f)}
    return out - {""}


FACTS_FORMAT = """\
```
---
company: <company as the list names it>
slug: <file name without .md>
checked: <YYYY-MM-DD>
---
- **<Company>:** <one dated fact> (<source URL>, <YYYY-MM>). Use: <how a message may use it>. Never: <what copy must not say>.
- **<Company>:** <another fact, same shape>

## People checked
- <person_id> | <title> | still there: yes / no / unknown | <source URL> | <YYYY-MM-DD>
```"""


def cmd_facts(args) -> int:
    """Step 5 prerequisite: which companies with people to send need account facts researched,
    and whose roles to check. Writes facts-todo.md for one company-researcher in facts mode."""
    cdir = cdir_of(args.campaign)
    groups = send_groups(cdir, args.with_review, tuple(a.strip() for a in (args.except_angle or "").split(",") if a.strip()))
    if not groups:
        print("✗ nobody to send yet: run apply-decisions first", file=sys.stderr)
        return 2
    _, fm = hypothesis_of(cdir)
    floor = args.min if args.min is not None else (3 if fm.get("flow") == "signal" else 1)
    rows = {r.get("company_name", ""): r for r in shortlist(cdir)}
    todo, roles, fresh, small = [], [], 0, 0
    for grp, ppl in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        state, checked = facts_state(grp)
        f = facts_file(grp)
        if state == "fresh":
            fresh += 1
            seen = set(re.findall(r"(?m)^- ([^|\s]+) \|", f.read_text(encoding="utf-8")))
            left = [p for p in ppl if p["person_id"] not in seen]
            if left:
                roles.append((grp, f, left))
            continue
        if len(ppl) < floor:
            small += 1
            continue
        todo.append((grp, f, state, checked, ppl))
    out = [f"# Account facts to research — {cdir.name} — {today()}", "",
           "One company-researcher in facts mode. For each company below: 2-4 dated facts a "
           "message can stand on (what the company runs, who it serves, a recent launch or "
           "program), each with a source URL, a `Use:` and a `Never:`; then check every listed "
           "person still holds the role (LinkedIn, company site, news). Write or refresh the "
           "file named in the heading, in this format:", "", FACTS_FORMAT, ""]
    if args.with_review:
        out += ["**This round also settles company fit for people the validator left WEAK.** The "
                "FIRST bullet of every file says whether the company runs, sells or builds a "
                "weight-management, GLP-1, obesity or metabolic program today: `program: yes` / "
                "`program: no` / `program: unclear`, with the source, e.g. `- **Acme:** program: yes, "
                "a physician-led GLP-1 program (https://…, 2026-12). Use: … Never: …`.", ""]
    for grp, f, state, checked, ppl in todo:
        r = next((v for k, v in rows.items() if norm_company(PIPE.clean_company(k)) == norm_company(grp)), {})
        site = pick(r, "website", "website_url", "domain")
        out += [f"## {grp} → `{rel(f)}` ({state}{' since ' + checked if checked else ''})",
                f"- website: {site or '?'} · people to send: {len(ppl)}"]
        out += [f"- role check: {p['person_id']} | {clip(p.get('title', ''), 80)} | "
                f"{pick(p, 'person_linkedin_url', 'linkedin_url')}" for p in ppl]
        out.append("")
    if roles:
        out += ["## Role check only (facts are fresh; add these people under `## People checked`)", ""]
        for grp, f, ppl in roles:
            out += [f"- {grp} → `{rel(f)}`: " + "; ".join(
                f"{p['person_id']} ({clip(p.get('title', ''), 50)})" for p in ppl)]
        out.append("")
    dst = cdir / "facts-todo.md"
    dst.write_text("\n".join(out), encoding="utf-8")
    print(f"✓ {rel(dst)}: {len(todo)} compan(ies) to research, {len(roles)} with fresh facts "
          f"and role checks only, {fresh} fresh in cache, {small} below the {floor}-person floor")
    if not todo and not roles:
        print("  nothing to research: `card --for messages` can run")
    return 0


# Deterministic validator prefilter (P5). Only cuts nobody would argue with; everyone else
# goes to the validator. Industry and staff come from the raw export (closely columns).
PRE_INVESTOR_IND = re.compile(r"venture capital|private equity|investment (management|banking)", re.I)
PRE_INVESTOR_TITLE = re.compile(r"\b(investor|venture partner|angel|investment banking)\b", re.I)
PRE_STUDENT = re.compile(r"\b(student|intern|internship|trainee|ph\.?d\.? candidate)\b", re.I)
PRE_RETIRED = re.compile(r"\bretired\b", re.I)
PRE_ACADEMIC_TITLE = re.compile(r"\b(professor|lecturer|postdoc|research (assistant|associate|fellow))\b", re.I)
# Industries with no FitXpress buyer, as LinkedIn names them. Health, insurance, software and
# consulting stay with the validator: fit there depends on the company. Not "Government
# Administration": eMed (a GLP-1 telehealth program) is filed there on LinkedIn.
PRE_OFF_INDUSTRY = re.compile(r"defense and space|motor vehicle|civil engineering|wireless services|"
                              r"banking|financial services|personal care product|real estate|"
                              r"oil and gas|construction|legal services|"
                              r"international affairs", re.I)
PRE_INSURER = re.compile(r"insur|assur|\blife\b|mutual|nationwide|trustage", re.I)
PRE_SOLO_TITLE = re.compile(r"\b(consultant|advisor|adviser|coach|writer|mentor|freelance|expert in)\b", re.I)


def prefilter_rule(c: dict, r: dict, researched: bool = False) -> str:
    flags = c.get("flags", "")
    title = f"{c.get('title', '')} {c.get('headline', '')}"
    ind = r.get("industry", "")
    try:
        staff = int(re.sub(r"\D", "", r.get("company staff_in_li", "") or "") or -1)
    except ValueError:
        staff = -1
    if "registry:" in flags:
        return "registry exclusion"
    m = re.search(r"\bgeo:(\S+)", flags)
    if m:
        return f"another market ({m.group(1)})"
    if PRE_RETIRED.search(title):
        return "retired"
    if PRE_STUDENT.search(c.get("title", "")):
        return "student or intern"
    if PRE_INVESTOR_IND.search(ind) or PRE_INVESTOR_TITLE.search(c.get("title", "")):
        return "investor"
    if PRE_ACADEMIC_TITLE.search(c.get("title", "")) and re.search(r"higher education|research", ind, re.I):
        return "academic"
    # Insurers file themselves under "Financial Services" on LinkedIn (Nationwide, Pacific Life,
    # 2026-12-22), and insurance is a FitXpress segment: those stay with the validator.
    # Standard flow: the company was researched and shortlisted, so LinkedIn's industry label
    # on a person says nothing about fit (Vitality's health arm under "Financial Services",
    # GLP-1 telehealth founders under "Personal Care Product", 2026-12-22). Signal lists only.
    if (not researched and PRE_OFF_INDUSTRY.search(ind)
            and not PRE_INSURER.search(f"{c.get('group', '')} {r.get('company_name', '')}")):
        return f"industry outside FitXpress ICP ({clip(ind, 40)})"
    if PRE_SOLO_TITLE.search(c.get("title", "")) and 0 <= staff <= 1:
        return "solo consultant, coach or writer"
    return ""


def cmd_prefilter(args) -> int:
    cdir = cdir_of(args.campaign)
    src = cdir / "people-compact.csv"
    if not src.exists():
        print("✗ no people-compact.csv: run compact first", file=sys.stderr)
        return 2
    rows = read_csv(src)
    raw = raw_index(cdir)
    researched = hypothesis_of(cdir)[1].get("flow") != "signal"
    fails, keep, why = [], [], Counter()
    for c in rows:
        rule = prefilter_rule(c, raw.get(c["person_id"], {}), researched)
        if rule:
            fails.append(f"{c['person_id']} | FAIL | - | - | | prefilter: {rule} "
                         f"({clip(c.get('title', ''), 60)}, {c.get('group', '')})")
            why[rule] += 1
        else:
            keep.append(c)
    pre = cdir / PREFILTER_FILE
    old = {(r.get("person_id") or "").lower() for r in read_decisions(pre)} if pre.exists() else set()
    new = [l for l in fails if l.split(" | ", 1)[0].lower() not in old]
    head = ([] if pre.exists() else
            ["# Prefilter FAILs (outbound_pack.py prefilter; apply-decisions merges them, a "
             "validator row wins)", ""])
    if not args.dry_run:
        with pre.open("a", encoding="utf-8") as fh:
            fh.write("\n".join(head + new) + ("\n" if new or head else ""))
        write_csv(src, keep, COMPACT_COLS)
    print(f"{'(dry run) ' if args.dry_run else '✓ '}prefilter: {len(rows)} people → "
          f"{len(fails)} FAIL ({len(new)} new in {PREFILTER_FILE}), {len(keep)} left for the validator"
          + ("" if args.dry_run else f" in {rel(src)}"))
    for k, n in why.most_common():
        print(f"  {k:34} {n}")
    return 0


def cmd_companies_from_list(args) -> int:
    """Signal flow (`flow: signal`): companies.csv straight from the raw export, one row per
    company of the people located in the sending profile's market. No research round: the
    list was built from a signal (people who liked posts on our topic), and the validator
    judges company fit per person from the export's industry and description."""
    cdir = cdir_of(args.campaign)
    _, fm = hypothesis_of(cdir)
    profile = profile_of(cdir, fm)
    market = REG.market_profile(profile)
    raw = raw_index(cdir)
    if not raw:
        print("✗ nothing in sales-nav-raw/", file=sys.stderr)
        return 2
    seen: dict[str, dict] = {}
    out_market = blank = 0
    for r in raw.values():
        name = (r.get("company_name") or "").strip()
        if not name:
            blank += 1
            continue
        if not PIPE.geo_waived(cdir) and PIPE.geo_profile(r.get("location", "")) != market:
            out_market += 1
            continue
        key = norm_company(PIPE.clean_company(name))
        if key in seen:
            seen[key]["people_on_list"] = str(int(seen[key]["people_on_list"]) + 1)
            continue
        seen[key] = {
            "company_name": name,
            "hq_country": r.get("company headquarter_country") or r.get("location", "").split(",")[-1].strip(),
            "website": r.get("company website_url", ""),
            "linkedin_url": r.get("company linkedin_url", ""),
            "industry": r.get("industry", ""),
            "staff_on_linkedin": r.get("company staff_in_li", ""),
            "icp_fit": "medium",
            "verdict": "signal-list",
            "notes": clip(r.get("company description", ""), 200),
            "people_on_list": "1",
        }
    cols = ["company_name", "hq_country", "website", "linkedin_url", "industry",
            "staff_on_linkedin", "icp_fit", "verdict", "notes", "people_on_list"]
    dst = cdir / "companies.csv"
    if dst.exists() and not args.overwrite:
        print(f"✗ {rel(dst)} exists: --overwrite to rebuild", file=sys.stderr)
        return 1
    # The HQ column decides geo in extract-people; the person was in the market, so a
    # foreign HQ must not drop them (a US director at a Swiss company is still a US contact).
    for v in seen.values():
        v["hq_country"] = v["hq_country"] if PIPE.geo_profile(v["hq_country"]) == market else \
            {"nick": "United States"}.get(market, v["hq_country"])
    write_csv(dst, list(seen.values()), cols)
    print(f"✓ {rel(dst)}: {len(seen)} companies from {len(raw)} people "
          f"({out_market} outside the {profile} market, {blank} with no company)")
    return 0


def build_card(cdir: Path, stage: str) -> str:
    text, fm = hypothesis_of(cdir)
    profile = profile_of(cdir, fm)
    product = fm.get("product", "fitxpress")
    h, _ = PIPE.scope_hash(text)
    secs = [body for title, body in h2_sections(text)
            if any(k in title.lower() for k in CARD_SECTIONS[stage])]
    banned = fm.get("banned_terms") or []
    if isinstance(banned, str):
        banned = [banned]

    rh = packs_hash(fm)
    out = [f"# {stage.capitalize()} card — {cdir.name}", "",
           f"<!-- generated by outbound_pack.py card; hypothesis {h}; "
           + (f"rules {rh}; " if rh else "") + f"{today()} -->", "",
           "This card replaces reading `hypothesis.md`, `STATUS.md`, `CLAUDE.md` and the",
           "product files. Everything below is cut verbatim from its source. If something you",
           "need is not here, say so in your report; do not go and read the sources.", "",
           "## Campaign", "",
           f"- campaign: `{cdir.name}`",
           f"- product: **{product}** · market: {fm.get('market', '?')}",
           f"- sending profile: **{profile}** ({OWNER.get(profile, '?')})", ""]

    if stage == "messages":
        link = calendar_link(profile, fm)
        out += ["## Sender", "",
                f"- signature: exactly `{OWNER.get(profile, '?')}` on its own last line",
                "- language: English",
                f"- Message 1 ≤ {caps_of(fm)[1]} characters, Message 2 ≤ {caps_of(fm)[2]} (the script counts)",
                (f"- calendar link for Message 2, plain text: {link}" if link else
                 "- no calendar link for this profile: close Message 2 with a soft ask"),
                ("- every lane, referral included: Message 1 is context (what the scan returns"
                 " and why it matters for this company) and then a question, never a bare"
                 " \"who owns X?\", with no call ask and no link. Message 2 is the call: a short"
                 " call offer with the calendar link (for people who are not the buyer, with an"
                 " easy out: or a pointer to whoever owns it). The gate checks the question,"
                 " the product specific, the number and the link for referral people too"
                 if referral_call(fm) else
                 "- referral-angle people: a short ask for the owner of the app roadmap,"
                 " no pitch, calendar link optional"), ""]
        if banned:
            out += ["## Never name (this campaign)", "",
                    ", ".join(f"`{b}`" for b in banned), ""]

    if stage == "messages":
        # 2026-10-07: a sample easy out from these rules went into ~30 messages and a
        # display rule ("The 3D model is a view the club chooses to show") into 24.
        out += ["> Sample sentences, lane notes and rule sentences below are instructions to you,"
                " never copy: write your own wording. Only the compliance lines and the wording"
                " of the facts under «Facts you may cite» go into a message verbatim.", ""]
    # 2026-12-17 (P3): shared rules packs, picked by `rules: [common, glp1-programs]`. The
    # hypothesis carries only this campaign's deltas, and they win.
    packs = rule_packs(fm)
    for pk in packs:
        body = pack_body(pk, stage)
        if body is None:
            out += [f"_(rules pack `{pk.name}` named in the hypothesis does not exist)_", ""]
        elif body:
            out += [f"## Shared rules: {pk.stem} (workspace/outbound/rules/{pk.name}, verbatim)", "",
                    demote(body), ""]
    out += ["## Campaign rules (hypothesis.md, verbatim" +
            ("; they override the shared rules above)" if packs else ")"), ""]
    out += [demote(s) for s in secs] or ["_(the hypothesis has none of the expected sections)_\n"]
    if stage == "messages":
        facts, _missing = cached_facts(cdir)
        if facts:
            out += ["## Account facts (workspace/outbound/account-facts, verbatim)", "",
                    "One block per company with people to send. `Use:` and `Never:` are "
                    "instructions to you, not copy.", ""]
            for grp, (path, bullets, checked) in facts.items():
                out += [f"### {grp} (checked {checked or '?'})", "", bullets, ""]
    if stage == "messages":
        # The hypothesis keeps its message gate inside "Validation criteria", between the
        # company schema and the reply targets. The first new-flow batch went out without
        # it and 0 of 22 pairs carried a number, against 22 of 22 the day before.
        gate = "\n".join(bullets_about(body, r"\bmessage") for title, body in h2_sections(text)
                         if "validation criteria" in title.lower()).strip()
        if gate:
            out += ["### What every message must carry (hypothesis.md, Validation criteria)", "",
                    gate, ""]

    # 2026-10-30: what the pooled analysis of past campaigns taught, so the validator and the
    # writers act on it without reading the analysis. learnings.md decides the wording;
    # `[watch]` items ride along so nobody re-derives them as new ideas.
    learn = md_section(LEARNINGS, LEARN_SECTION[stage])
    if learn:
        ver = re.search(r"(?m)^version:\s*(\S+)", LEARNINGS.read_text(encoding="utf-8"))
        out += [f"## What past campaigns taught (learnings.md {ver.group(1) if ver else '?'}, verbatim)",
                "", "Campaign rules above win over these. `[directional]` is the default; say "
                "why when you depart from it. `[watch]` is not a rule yet.", "",
                demote(learn), ""]

    pi = ROOT / "brand-assets" / "product-info"
    if stage == "validate":
        m = re.search(r"icp-detail\.md[` ]*(?:§|section )\s*(\d+)", text)
        icp = pi / "icp-detail.md"
        if m and icp.exists():
            sec = icp_segment(icp, product, m.group(1))
            if sec:
                out += ["## ICP segment (icp-detail.md, verbatim)", "", demote(sec), ""]
    else:
        uc = use_case_file(fm, text)
        if uc:
            out += [f"## Use case ({uc.name}, verbatim)", "",
                    demote(uc.read_text(encoding="utf-8").strip(), 2), ""]
        prod_heading = "FitXpress" if product == "fitxpress" else "Mobile Tailor"
        proof = pi / "proof-points.md"
        facts = [md_section(proof, "Repeatability", "Speed", "Output coverage",
                            "How agents should cite"),
                 md_section(proof, prod_heading, "Aggregate", level="###")]
        icp = pi / "icp-detail.md"
        tti = re.search(r"(?m)^- (Time-to-integrate[^\n]*)$", icp.read_text(encoding="utf-8")) \
            if icp.exists() else None
        out += ["## Facts you may cite (proof-points.md, verbatim)", "",
                "Numbers come from here and nowhere else. The campaign rules above decide",
                "which of them may be used and how a client is referred to.", "",
                ("**The gate checks two things per person**, referral-angle people included:"
                 if referral_call(fm) else
                 "**The gate checks two things per person** (referral-angle people excepted):"),
                "Message 1 carries a product specific (what the scan returns, from how many",
                "photos, how fast), and the pair carries at least one number from this section",
                "or one the campaign rules clear by name.", "",
                demote("\n\n".join(f for f in facts if f)), ""]
        # 2026-10-23 (us-mens-health-weight): the rules pointed to "the §1.2 repeatability
        # sentence" and proof-points.md to accuracy-formulations.md, but the card carried
        # neither sentence. All three batches wrote "typical scan-to-scan differences of less
        # than 1 cm" without "For most evaluated measurements", which claims every measurement.
        rep = md_section(pi / "accuracy-formulations.md", "1.2 Repeatability", level="###")
        if rep:
            out += ["## Repeatability sentence (accuracy-formulations.md §1.2, verbatim)", "",
                    "If a message cites repeatability, it uses the preferred sentence below word "
                    "for word, first clause included.", "", demote(rep, 1), ""]
        tti_rule = integration_time_rule(text)
        if tti and tti_rule == "ban":
            # 2026-10-21 (eu-everlab-similar): the rules said "No integration-time figure",
            # this block still offered "2-4 weeks", and 4 technical M2s used it.
            out += ["Integration time: the campaign rules ban an integration-time figure. "
                    "No duration in any message.", ""]
        elif tti:
            # The old wording ("A generic figure, never a promise for this company.") read as
            # a sentence and was pasted into copy word for word on 2026-10-02. Keep this an
            # instruction to the writer, with nothing quotable after the figure.
            scope = ("for the technical-integration angle only, Message 2 only"
                     if tti_rule == "m1" else "for the technical-integration angle only")
            out += [f"Integration, {scope} (icp-detail.md): {tti.group(1)}", "",
                    "(Writer's instruction, not copy: call it typical for a basic integration; "
                    "do not present it as this company's timeline.)", ""]
        comp = pi / "compliance.md"
        lines = [md_section(comp, "1. Status at a glance", "2. GDPR roles"),
                 md_section(comp, "Outbound", level="###")]
        out += ["## Compliance lines (compliance.md, verbatim)", "",
                "> Wording only. Whether a compliance line goes into cold copy at all is set by the "
                "shared rules above (`common.md`: US health campaigns one «US / health» line, other "
                "markets none); in `messages: slots` the script adds it.", "",
                demote("\n\n".join(x for x in lines if x)), ""]
        msg = pi / "messaging.md"
        out += ["## Positioning (messaging.md, verbatim)", "",
                demote(md_section(msg, "Master positioning", "Anti-positioning",
                                  "Tone calibrations")), ""]
        bans = ROOT / "brand-assets" / "style-guides" / "hard-bans-card.md"
        if bans.exists():
            out += ["## Hard bans (hard-bans-card.md, verbatim)", "",
                    demote(bans.read_text(encoding="utf-8").strip(), 2), ""]
        for n in (1, 2):
            t = pi / f"outbound-message{n}-template.md"
            if t.exists():
                body = re.sub(r"\A---\n.*?\n---\n", "", t.read_text(encoding="utf-8"), flags=re.S)
                out += [f"## Message {n} template (verbatim)", "",
                        demote(body.strip(), 2), ""]
        out += ["## Output format", "", SLOTS_FORMAT if slots_mode(fm) else BATCH_FORMAT]
    return "\n".join(out).rstrip() + "\n"


LEARNINGS = ROOT / "workspace" / "outbound" / "learnings.md"
LEARN_SECTION = {"validate": "People", "messages": "Messages"}


def card_path(cdir: Path, stage: str) -> Path:
    return cdir / f"card-{stage}.md"


def card_is_fresh(cdir: Path, stage: str) -> tuple[bool, str]:
    p = card_path(cdir, stage)
    if not p.exists():
        return False, "missing"
    m = re.search(r"hypothesis ([0-9a-f]{8,})", p.read_text(encoding="utf-8")[:400])
    cur, _ = PIPE.scope_hash(hypothesis_of(cdir)[0])
    if not m or m.group(1) != cur:
        return False, "hypothesis scope changed since the card was built"
    if p.stat().st_mtime < (cdir / "hypothesis.md").stat().st_mtime:
        return False, "hypothesis.md is newer than the card"
    if LEARNINGS.exists() and p.stat().st_mtime < LEARNINGS.stat().st_mtime:
        return False, "learnings.md is newer than the card"
    for pk in rule_packs(hypothesis_of(cdir)[1]):
        if pk.exists() and p.stat().st_mtime < pk.stat().st_mtime:
            return False, f"rules/{pk.name} is newer than the card"
    return True, "fresh"


def cmd_card(args) -> int:
    cdir = cdir_of(args.campaign)
    stage = getattr(args, "stage")
    if args.check:
        ok, why = card_is_fresh(cdir, stage)
        print(("✓ " if ok else "✗ ") + f"{rel(card_path(cdir, stage))}: {why}")
        return 0 if ok else 1
    if stage == "messages":
        state, n = account_facts_state((cdir / "hypothesis.md").read_text(encoding="utf-8")
                                       if (cdir / "hypothesis.md").exists() else "")
        facts, missing = cached_facts(cdir)
        if state in ("placeholder", "missing") and facts:
            state = "cache"
            if missing:
                print(f"  ⚠ account-facts cache misses {len(missing)} compan(ies) with people to "
                      f"send: {', '.join(missing[:6])}{' …' if len(missing) > 6 else ''}. "
                      f"`outbound_pack.py facts --campaign {cdir.name}` lists them.")
        if state == "placeholder":
            print("✗ hypothesis.md: `### Account facts` has no company bullets yet (the template's "
                  "placeholder). Before step 5 a fresh hypothesis-generator round writes one bullet "
                  "per group with SEND people: dated facts with URLs, then Use: and Never:.",
                  file=sys.stderr)
            return 1
        if state == "missing" and not facts:
            print("  ⚠ hypothesis.md has no `### Account facts`: writers will get no company facts "
                  "beyond the job title (2026-10-21 lesson). Add it before step 5 unless this "
                  "campaign is a re-run.")
    text = build_card(cdir, stage)
    dst = card_path(cdir, stage)
    dst.write_text(text, encoding="utf-8")
    hyp = (cdir / "hypothesis.md").stat().st_size
    print(f"✓ {rel(dst)}: {len(text.encode()):,} bytes (hypothesis.md alone is {hyp:,})")
    heads = re.findall(r"(?m)^## (.+)$", text)
    print("  sections: " + clip(" · ".join(heads), 600))
    return 0


# ================================================================== apply-decisions

DECISION_COLS = ["person_id", "decision", "priority", "angle", "wave", "reason"]
VALIDATED_COLS = ["person_id", "full_name", "first_name", "last_name", "linkedin_url",
                  "person_linkedin_url", "title", "company_name", "company_slug", "group",
                  "person_location", "decision", "priority", "send", "reason",
                  "recommended_message_angle", "wave", "pool", "release_note", "flags",
                  "exclusion_flag", "exclusion_reason"]


def read_decisions(path: Path) -> list[dict]:
    """CSV, or the pipe form an agent writes: `person_id | decision | priority | angle |
    wave | reason`, one person per line.

    The pipe form exists because a hand-written CSV with a comma inside an unquoted cell
    shifts every later column and nothing complains: on 2026-09-02 `category` held a
    timestamp that way. A reason is prose and will contain commas. It will not contain `|`.
    """
    text = path.read_text(encoding="utf-8-sig")
    lines = [l for l in text.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not lines or not any("|" in l for l in lines):
        return read_csv(path)
    # 2026-12-17: decisions.md opens with a `## Rulings` block (bullets, no pipes) that a
    # top-up round re-reads; only pipe lines are decisions.
    lines = [l for l in lines if "|" in l and not l.lstrip().startswith(("- ", "* "))]
    out = []
    for l in lines:
        cells = [c.strip() for c in l.strip().strip("|").split("|", 5)]
        if cells[0].lower() in ("person_id", "") or set(cells[0]) <= set("-: "):
            continue
        cells += [""] * (6 - len(cells))
        out.append(dict(zip(DECISION_COLS, cells)))
    return out


def cmd_apply_decisions(args) -> int:
    cdir = cdir_of(args.campaign)
    if args.infile:
        src = Path(args.infile)
        if not src.exists():
            src = cdir / args.infile
    else:
        src = next((cdir / n for n in ("decisions.md", "decisions.txt", "decisions.csv")
                    if (cdir / n).exists()), cdir / "decisions.md")
    if not src.exists():
        print(f"✗ no decisions file ({rel(src)})", file=sys.stderr)
        return 2
    people = read_csv(cdir / "people-raw.csv")
    cfile = next((cdir / n for n in ("people-compact-all.csv", "people-compact.csv")
                  if (cdir / n).exists()), None)
    compact = {r["person_id"]: r for r in read_csv(cfile)} if cfile else {}
    checked = {r.get("person_id"): r for r in read_csv(cdir / "people-checked.csv")} \
        if (cdir / "people-checked.csv").exists() else {}
    dec = {}
    bad = []
    for i, r in enumerate(read_decisions(src), start=2):
        pid = (r.get("person_id") or "").strip().lower()
        d = (r.get("decision") or "").strip().upper()
        if d not in ("PASS", "WEAK", "FAIL"):
            bad.append(f"line {i}: decision «{r.get('decision')}» for {pid or '?'}")
            continue
        if d != "FAIL" and not (r.get("reason") or "").strip():
            bad.append(f"line {i}: {pid} is {d} with no reason")
        dec[pid] = r | {"decision": d}
    # 2026-12-17 (P5): the deterministic prefilter's FAILs; a validator row for the same
    # person wins.
    pre = cdir / PREFILTER_FILE
    n_pre = 0
    if pre.exists():
        for r in read_decisions(pre):
            pid = (r.get("person_id") or "").strip().lower()
            if pid and pid not in dec:
                dec[pid] = r | {"decision": "FAIL"}
                n_pre += 1
        if n_pre:
            print(f"  + {n_pre} prefilter FAIL(s) from {PREFILTER_FILE}")

    ids = [p.get("person_id") for p in people]
    missing = [i for i in ids if i not in dec]
    unknown = [i for i in dec if i not in set(ids)]
    if bad or missing or unknown:
        for b in bad[:10]:
            print(f"  ✗ {b}")
        if missing:
            print(f"  ✗ {len(missing)} people have no decision: {', '.join(missing[:8])}"
                  + (" …" if len(missing) > 8 else ""))
        if unknown:
            print(f"  ✗ {len(unknown)} decisions are for nobody in people-raw.csv: "
                  f"{', '.join(unknown[:8])}")
        print("\n✗ decisions not applied. Every person needs exactly one decision.",
              file=sys.stderr)
        return 1

    gmap = group_map(cdir)
    # People Vadim added with `promote` after validation, 2026-11-05 (us-insurance-underwriting):
    # this command rebuilds the list from the decisions file alone, which still holds the
    # validator's WEAK/FAIL for them, so a re-run silently dropped 20 checkpoint promotions
    # (pools W, A and B). A promotion is kept while the decision it overrode is unchanged; a
    # decision changed since (the coordinator failing a promoted person who turned out to be
    # retired) wins, and both counts are printed.
    before = {r.get("person_id"): r for r in read_csv(cdir / "people-validated.csv")} \
        if (cdir / "people-validated.csv").exists() else {}
    kept, dropped = [], []
    rows = []
    for p in people:
        pid = p["person_id"]
        d = dec[pid]
        c = compact.get(pid, {})
        ex = checked.get(pid, {})
        excluded = bool((ex.get("exclusion_flag") or "").strip())
        decision = "FAIL" if excluded else d["decision"]
        url = pick(p, "person_linkedin_url", "linkedin_url")
        old = before.get(pid) or {}
        was = re.search(r"^Added by Vadim [^;]*; was (\w+):", old.get("reason") or "")
        if was and (old.get("send") or "").upper() == "SEND" and decision != "PASS":
            prior = {"REVIEW": "WEAK"}.get(was.group(1).upper(), was.group(1).upper())
            if not excluded and prior == decision:
                kept.append(pid)
                rows.append({k: old.get(k, "") for k in VALIDATED_COLS} | {
                    "full_name": p.get("full_name", ""), "first_name": p.get("first_name", ""),
                    "last_name": p.get("last_name", ""), "linkedin_url": url, "person_linkedin_url": url,
                    "title": p.get("title", ""), "flags": c.get("flags", "")})
                continue
            dropped.append(f"{pid} ({prior} → {decision})")
        rows.append({
            "person_id": pid, "full_name": p.get("full_name", ""),
            "first_name": p.get("first_name", ""), "last_name": p.get("last_name", ""),
            "linkedin_url": url, "person_linkedin_url": url,
            "title": p.get("title", ""), "company_name": p.get("company_name", ""),
            "company_slug": p.get("company_slug", ""),
            "group": c.get("group") or group_of(p, gmap),
            "person_location": c.get("location") or p.get("location_country", ""),
            "decision": decision,
            "priority": (d.get("priority") or "").strip() if decision == "PASS" else "",
            "send": {"PASS": "SEND", "WEAK": "REVIEW"}.get(decision, ""),
            "reason": ex.get("exclusion_reason") if excluded else (d.get("reason") or "").strip(),
            "recommended_message_angle": (d.get("angle") or d.get("recommended_message_angle")
                                          or "").strip(),
            "wave": (d.get("wave") or ("1" if decision == "PASS" else "")).strip(),
            "pool": (d.get("pool") or "").strip(),
            "release_note": (d.get("release_note") or "").strip(),
            "flags": c.get("flags", ""),
            "exclusion_flag": ex.get("exclusion_flag", ""),
            "exclusion_reason": ex.get("exclusion_reason", ""),
        })
    dst = cdir / "people-validated.csv"
    snap = snapshot(dst)
    write_csv(dst, rows, VALIDATED_COLS)
    n = Counter(r["decision"] for r in rows)
    print(f"✓ {rel(dst)}: {len(rows)} people · PASS {n['PASS']} · WEAK {n['WEAK']} · FAIL {n['FAIL']}"
          + (f" · previous kept as {snap.name}" if snap else ""))
    if kept:
        print(f"  kept {len(kept)} promotion(s) made after validation: " + ", ".join(kept[:6])
              + (" …" if len(kept) > 6 else ""))
    if dropped:
        print(f"  ⚠ {len(dropped)} promotion(s) dropped, the decision changed since: "
              + ", ".join(dropped[:6]) + (" …" if len(dropped) > 6 else ""))
    _print_distribution(cdir, [r for r in rows if r["send"] == "SEND"])
    return 0


# Vadim 2026-09-29: 30 for every campaign, raised the same day to 50 ("підніми ліміти до 50"). A hypothesis without
# `cap_per_group` gets this cap instead of none; a campaign can still set its own.
DEFAULT_CAP_PER_GROUP = 50


def cap_of(cdir: Path) -> int:
    fm = hypothesis_of(cdir)[1]
    v = str(fm.get("cap_per_group") or "").strip()
    return int(v) if v.isdigit() else DEFAULT_CAP_PER_GROUP


def _print_distribution(cdir: Path, send: list[dict]) -> bool:
    """Per-group counts against the cap. Returns True when a cap is broken."""
    cap = cap_of(cdir)
    gmap = group_map(cdir)
    by = Counter(group_of(r, gmap) for r in send)
    total = max(len(send), 1)
    over = False
    print(f"  to send {len(send)} · cap {cap} per group")
    for g, n in by.most_common(12):
        mark = ""
        if cap and n > cap:
            mark, over = f"  ✗ over the cap of {cap}", True
        print(f"    {g:28s} {n:4d}  {100 * n // total:3d}%{mark}")
    return over


# ================================================================== skipped

BUCKETS = [
    ("product", r"\bproduct\b|\bpm\b|\bpo\b|\bcpo\b"),
    ("retention / CRM / growth", r"retention|\bcrm\b|engagement|lifecycle|\bgrowth\b|subscription|"
                                 r"monetiz|loyalty|customer success|user success"),
    ("analytics / data / BI", r"analytic|\bbi\b|business intelligence|data scien|\binsights?\b|"
                              r"experimentation|\bresearch"),
    ("engineering / ML", r"engineer|developer|devops|devsecops|architect|\bsre\b|android|\bios\b|"
                         r"backend|frontend|full.?stack|tech(nical)? lead|infrastructure|software|"
                         r"machine learning|\bml\b|\bcto\b|technology|\bqa\b"),
    ("design / UX", r"\bdesign|\bux\b|\bui\b|\bcreative"),
    # Before partnerships: a "Finance Business Partner" is finance.
    ("finance / legal", r"financ|\bcfo\b|account(ant|ing)|controll|\btax\b|treasury|fp&a|\blegal|"
                        r"counsel|compliance|\bpayments?\b|billing|\brisk\b"),
    ("marketing / UA / content", r"marketing|\bcmo\b|user acquisition|\bua\b|\baso\b|\bseo\b|"
                                 r"\bbrand|\bcontent|\bsocial\b|\bpr\b|communications?|\bmedia\b|"
                                 r"\bvideo|community|affiliate|influencer|localization"),
    ("partnerships / BD / sales", r"partnerships?\b|business development|\bbd\b|\bsales\b|commercial|"
                                  r"account (manager|executive)|\bstrategy\b|corporate development"),
    ("clinical / coaching", r"doctor|physician|surgeon|\bnurse|dietit|nutrition|\bcoach|trainer|"
                            r"clinical|medical|pharmac|therap|psycholog"),
    ("operations", r"operations|\bcoo\b|supply chain|procurement|sourcing|logistics|portfolio|"
                   r"program manager|project manager|chief of staff"),
    # \boffice\b, not "office": "Chief Executive Officer" is not office staff.
    ("HR / office / support", r"\bhr\b|\bpeople\b|talent|recruit|\blearning\b|\boffice\b|facilit|"
                              r"assistant|\bsupport\b|help ?desk|customer (service|care)|scrum|"
                              r"\btravel\b"),
    ("executives (no function)", r"\bceo\b|chief executive|founder|president|managing director|"
                                 r"general manager|country manager|\bowner\b|\bboard\b|"
                                 r"founding partner"),
]
SENIOR = re.compile(r"\b(chief|c[efmotp]o|vp|vice president|svp|evp|head|director|founder|"
                    r"co-founder|owner|president|managing|general manager|country manager|"
                    r"lead|principal|partner)\b", re.I)


def bucket_of(title: str, headline: str = "") -> str:
    """Function by title; the headline only when the title names none."""
    for text in (title, headline):
        t = (text or "").lower()
        for name, rx in BUCKETS:
            if re.search(rx, t):
                return name
    return "other"


def cmd_skipped(args) -> int:
    cdir = cdir_of(args.campaign)
    rows = validated_rows(cdir)
    if not rows:
        print(f"✗ no people-validated.csv in {rel(cdir)}", file=sys.stderr)
        return 2
    raw = raw_index(cdir)
    gmap = group_map(cdir)
    sent_ids = {p.get("person_id") for p in expected_people(cdir)[0]}
    out_rows = [r for r in rows if r.get("person_id") not in sent_ids]

    pools: dict[str, list[dict]] = defaultdict(list)
    for r in out_rows:
        rw = raw.get(r.get("person_id", ""), {})
        head = rw.get("headline", "")
        pools[bucket_of(r.get("title", ""), head)].append(r | {
            "_headline": clip(head, 110),
            "_senior": bool(SENIOR.search(r.get("title", "") + " " + head)),
            "_group": group_of(r, gmap),
            "_hold": (r.get("send") or r.get("decision") or "").strip(),
        })

    order = sorted(pools, key=lambda b: (-sum(1 for x in pools[b] if x["_senior"]), -len(pools[b])))
    md = [f"# Skipped people — {cdir.name}", "",
          f"{len(out_rows)} of {len(rows)} people are not being sent. Grouped by function, "
          "seniors first. Generated by `outbound_pack.py skipped`, " + today() + ".", ""]
    summary = []
    for b in order:
        ppl = pools[b]
        seniors = sorted((x for x in ppl if x["_senior"]), key=lambda x: (x["_group"], x["title"]))
        others = [x for x in ppl if not x["_senior"]]
        md += [f"## {b}: {len(ppl)} ({len(seniors)} senior)", ""]
        if seniors:
            md += ["| Person | Title | Company | Status | Why left out |", "|---|---|---|---|---|"]
            for x in seniors:
                md.append(f"| {x.get('full_name','')} | {clip(x.get('title',''), 70)} | "
                          f"{x['_group']} | {x['_hold'] or 'FAIL'} | {clip(x.get('reason',''), 140)} |")
            md.append("")
        if others:
            md += ["Others: " + "; ".join(
                f"{x.get('full_name','')} ({clip(x.get('title',''), 45)}, {x['_group']})"
                for x in sorted(others, key=lambda x: x["_group"])), ""]
        names = "; ".join(f"{x.get('full_name','')} ({clip(x.get('title',''), 34)}, {x['_group']})"
                          for x in seniors[:3])
        summary.append(f"  {b:28s} {len(ppl):4d}  senior {len(seniors):3d}"
                       + (f"  e.g. {names}" if names else ""))
    dst = cdir / "skipped-detail.md"
    dst.write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"✓ {rel(dst)}: {len(out_rows)} not sent, {sum(1 for p in pools.values() for x in p if x['_senior'])} of them senior")
    text = "\n".join(summary)
    while len(text) > 2200 and len(summary) > 4:          # whole lines, never half of one
        summary.pop()
        text = "\n".join(summary) + "\n  … smaller pools in the file"
    print(text)
    print("\nPut the senior pools in the FIRST report to Vadim, with a proposed angle per pool.\n"
          "He adds by name: scripts/outbound_pack.py promote --campaign "
          f"{cdir.name} --names \"A; B\" --angle referral --pool X")
    return 0


# ================================================================== promote

def find_person(rows: list[dict], needle: str) -> list[dict]:
    n = needle.strip().lower()
    exact = [r for r in rows if (r.get("person_id") or "").lower() == n
             or (r.get("full_name") or "").strip().lower() == n]
    if exact:
        return exact
    toks = [t for t in re.split(r"\s+", n) if t]
    return [r for r in rows
            if all(t in (r.get("full_name") or "").lower() for t in toks)]


def cmd_promote(args) -> int:
    cdir = cdir_of(args.campaign)
    dst = cdir / "people-validated.csv"
    rows = validated_rows(cdir)
    if not rows:
        print(f"✗ no people-validated.csv in {rel(cdir)}", file=sys.stderr)
        return 2
    asks: list[dict] = []
    if args.file:
        for r in read_csv(Path(args.file)):
            asks.append({"who": pick(r, "person_id", "name", "full_name"),
                         "angle": r.get("angle") or args.angle, "wave": r.get("wave") or args.wave,
                         "priority": r.get("priority") or args.priority,
                         "pool": r.get("pool") or args.pool,
                         "release_note": r.get("release_note") or args.release_note})
    for n in re.split(r"[;\n]", args.names or ""):
        if n.strip():
            asks.append({"who": n.strip(), "angle": args.angle, "wave": args.wave,
                         "priority": args.priority, "pool": args.pool,
                         "release_note": args.release_note})
    if not asks:
        print("✗ nobody named: --names \"A; B\" or --file pool.csv", file=sys.stderr)
        return 2

    _, fm = hypothesis_of(cdir)
    profile = profile_of(cdir, fm)
    raw = raw_index(cdir)
    gmap = group_map(cdir)
    urls = legit_company_pages(rows, raw, gmap, shortlist_company_urls(cdir))
    problems, changes, notes = [], [], []
    for a in asks:
        hits = find_person(rows, a["who"])
        if not hits:
            problems.append(f"«{a['who']}»: nobody by that name in people-validated.csv")
            continue
        if len(hits) > 1:
            problems.append(f"«{a['who']}» matches {len(hits)} people: "
                            + ", ".join(f"{h['full_name']} [{h['person_id']}]" for h in hits[:4])
                            + ". Use the person_id.")
            continue
        r = hits[0]
        if (r.get("exclusion_flag") or "").strip():
            problems.append(f"{r['full_name']}: excluded by the registry "
                            f"({r.get('exclusion_reason')}). Not promotable.")
            continue
        if not (a["angle"] or r.get("recommended_message_angle")):
            problems.append(f"{r['full_name']}: no angle given and none on the row")
            continue
        flags = person_flags(r, raw.get(r["person_id"], {}), "" if PIPE.geo_waived(cdir) else profile,
                             group_of(r, gmap), urls)
        hard = [f for f in flags if f.startswith(("other-company-page", "empty-profile",
                                                  "not-in-raw-export"))]
        if hard and not args.force:
            problems.append(f"{r['full_name']} ({r.get('title')}): {', '.join(hard)}. "
                            "Check the profile, then repeat with --force.")
            continue
        if flags:
            notes.append(f"{r['full_name']}: {', '.join(flags)}")
        changes.append((r, a, flags))

    if problems:
        for p in problems:
            print(f"  ✗ {p}")
        print(f"\n✗ nothing written: {len(problems)} of {len(asks)} need a decision first.",
              file=sys.stderr)
        return 1

    for r, a, flags in changes:
        was = (r.get("send") or r.get("decision") or "FAIL").strip()
        r["decision"] = "PASS"
        r["send"] = "SEND"
        r["priority"] = str(a["priority"] or r.get("priority") or "3")
        r["recommended_message_angle"] = a["angle"] or r.get("recommended_message_angle", "")
        r["wave"] = str(a["wave"] or r.get("wave") or "1")
        if a["pool"]:
            r["pool"] = a["pool"]
        if a["release_note"]:
            r["release_note"] = a["release_note"]
        r["group"] = group_of(r, gmap)
        if flags:
            r["flags"] = " ".join(flags)
        r["reason"] = clip(f"Added by Vadim {today()}"
                           + (f" (pool {a['pool']})" if a["pool"] else "")
                           + f"; was {was}: {r.get('reason', '')}", 300)

    send = [r for r in rows if (r.get("send") or "").upper() == "SEND"]
    if args.dry_run:
        print(f"(dry run) would add {len(changes)} people; to send would be {len(send)}")
        _print_distribution(cdir, send)
        return 0
    over = _cap_broken(cdir, send)
    if over and not args.allow_over_cap:
        _print_distribution(cdir, send)
        print("\n✗ nothing written: a group would go over cap_per_group. Raise the cap in the\n"
              "  hypothesis frontmatter (Vadim's call) or repeat with --allow-over-cap.",
              file=sys.stderr)
        return 1
    snap = snapshot(dst)
    cols = list(rows[0].keys())
    for c in ("send", "wave", "pool", "release_note", "group", "flags"):
        if c not in cols:
            cols.append(c)
    write_csv(dst, rows, cols)
    print(f"✓ {len(changes)} people added to SEND" + (f" · previous kept as {snap.name}" if snap else ""))
    for n in notes[:8]:
        print(f"  ⚠ {n}")
    _print_distribution(cdir, send)
    return 0


def _cap_broken(cdir: Path, send: list[dict]) -> bool:
    cap = cap_of(cdir)
    if not cap:
        return False
    gmap = group_map(cdir)
    return any(n > cap for n in Counter(group_of(r, gmap) for r in send).values())


# ================================================================== profiles (step 5 input)

def batch_plan(people: list[dict], gmap: dict[str, str], max_size: int) -> dict[str, list[dict]]:
    by: dict[str, list[dict]] = defaultdict(list)
    for p in people:
        by[group_of(p, gmap)].append(p)
    plan: dict[str, list[dict]] = {}
    small: list[tuple[str, list[dict]]] = []
    for g, ppl in sorted(by.items(), key=lambda kv: -len(kv[1])):
        if len(ppl) >= max(12, max_size // 2):
            chunks = [ppl[i:i + max_size] for i in range(0, len(ppl), max_size)]
            for i, ch in enumerate(chunks, start=1):
                name = re.sub(r"[^a-z0-9]+", "-", g.lower()).strip("-")
                plan[name if len(chunks) == 1 else f"{name}-{i}"] = ch
        else:
            small.append((g, ppl))
    cur: list[dict] = []
    n = 1
    for g, ppl in small:
        if cur and len(cur) + len(ppl) > max_size:
            plan[f"mixed-{n}"] = cur
            cur, n = [], n + 1
        cur += ppl
    if cur:
        prev = f"mixed-{n - 1}"
        if len(cur) < 8 and prev in plan:
            plan[prev] += cur          # three people are not worth an agent of their own
        else:
            plan[f"mixed-{n}" if (n > 1 or plan) else "all"] = cur
    return plan


def signal_posts(hyp_text: str) -> dict[str, dict]:
    """`## Signal posts` table of a signal-flow hypothesis: post URL -> author, company, topic."""
    m = re.search(r"(?ms)^## Signal posts[^\n]*\n(.*?)(?=^## |\Z)", hyp_text or "")
    out: dict[str, dict] = {}
    for line in (m.group(1) if m else "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[0].startswith("http"):
            out[cells[0].rstrip("/")] = {"author": cells[1], "company": cells[2], "topic": cells[3]}
    return out


def signal_line(url: str, group: str, signals: dict[str, dict], banned: tuple = ()) -> str:
    """The profile card's `signal:` line (2026-12-17, Vadim: hook = topic and author).
    An author or author company on the campaign's banned_terms (Swiss Re, 2026-12-17) is
    never named: the hook keeps the topic only."""
    url = (url or "").strip().rstrip("/")
    if not url:
        return ""
    s = signals.get(url)
    if not s:
        return f"signal: liked a post on our topic ({url}); no topic in `## Signal posts`, so no post hook"
    by = f"{s['author']}'s post" if s["author"] not in ("", "-") else "a post"
    if any(b and re.search(rf"(?i)\b{re.escape(b)}\b", f"{s['author']} {s['company']}") for b in banned):
        by = "a post"
    own = s["company"] and norm_company(s["company"]) and (
        norm_company(s["company"]) in norm_company(group) or norm_company(group) in norm_company(s["company"]))
    if own:
        return (f"signal: liked a post from their own company ({s['topic']}); "
                "no post hook, write as an ordinary cold message")
    return (f"signal: liked {by} on {s['topic']}. Hook = the topic"
            + (" and the author" if by != "a post" else "") + "; never say they liked it")


def cmd_profiles(args) -> int:
    cdir = cdir_of(args.campaign)
    people, src = expected_people(cdir)
    if not people:
        print(f"✗ nobody to write for ({src})", file=sys.stderr)
        return 2
    raw = raw_index(cdir)
    gmap = group_map(cdir)
    mdir = cdir / "messages"
    mdir.mkdir(exist_ok=True)
    # --only-missing: a widened list. People who already have messages/<pid>.md keep them
    # (their texts went through QC and fixes); the batch holds only the new people, and
    # each card lists what the same company was already asked, so the asks do not repeat.
    # The list the messages are written for. Kept as a file because the importer of older
    # campaigns and the registry both read it. Always the full list, even when no batch is due.
    write_csv(cdir / "people-approved.csv", people, list(people[0].keys()))
    idx = mdir / "_batches.json"
    todo, done = people, []
    if args.only_missing:
        done = [p for p in people if (mdir / f"{p['person_id']}.md").exists()]
        todo = [p for p in people if not (mdir / f"{p['person_id']}.md").exists()]
        if not todo:
            print(f"✓ all {len(people)} people already have messages: nothing to write")
            return 0
    plan = batch_plan(todo, gmap, args.max)
    if args.only_missing:
        # A second widening on the same day must not reuse a batch name: on 2026-10-01 it
        # did, and overwrote the first round's profile cards and its _batches.json entry.
        taken = set(json.loads(idx.read_text())) if idx.exists() else set()
        named = {}
        for k, v in plan.items():
            base = name = f"add-{today()}-{k}"
            n = 2
            while name in taken or name in named:
                name, n = f"{base}-{n}", n + 1
            named[name] = v
        plan = named

    _htext, _hfm = hypothesis_of(cdir)
    signals = signal_posts(_htext)
    _banned = _hfm.get("banned_terms") or []
    _banned = [_banned] if isinstance(_banned, str) else _banned

    def hook_of(pid: str) -> str:
        m = re.search(r"^- Hook: (.+)$", (mdir / f"{pid}.md").read_text(encoding="utf-8"), re.M)
        return clip(m.group(1), 160) if m else "?"

    index = {}
    print(f"✓ {len(people)} people from {src} → {len(plan)} batch(es)"
          + (f" for the {len(todo)} without messages ({len(done)} keep theirs)"
             if args.only_missing else ""))
    for name, ppl in plan.items():
        out = [f"# Profiles — batch `{name}` — {cdir.name}", "",
               f"{len(ppl)} people. One card each. Write `messages/_batch-{name}.md` for exactly "
               "these person_ids.", ""]
        groups = Counter(group_of(p, gmap) for p in ppl)
        if max(groups.values()) > 3:
            out += ["Several people here work at the same company. Give each a different hook and",
                    "a different central argument, and do not open two Message 2s the same way:",
                    "a forwarded screenshot must not read as a mail merge.", ""]
        prior = [d for d in done if group_of(d, gmap) in groups]
        if prior:
            out += ["## Already written at the same company: do not reuse these hooks or asks", ""]
            out += [f"- {d['person_id']} ({d.get('recommended_message_angle', '?')}): "
                    f"{hook_of(d['person_id'])}" for d in prior]
            out.append("")
        for p in sorted(ppl, key=lambda x: (group_of(x, gmap), wave_of(x), x.get("priority", "9"))):
            pid = p["person_id"]
            r = raw.get(pid, {})
            exp = split_roles(r.get("experience", ""))
            head = clip(r.get("headline", ""), 140)
            out += [f"### {pid}",
                    f"{p.get('full_name','')} · greet as: {greet_name(p)} · "
                    f"{clip(p.get('title',''), 90)} · {p.get('company_name','')}"
                    f" ({group_of(p, gmap)}) · {clip(r.get('location') or p.get('person_location',''), 30)}",
                    f"angle: **{p.get('recommended_message_angle','?')}**"
                    f" · P{p.get('priority') or '?'}",
                    f"why on the list: {clip(p.get('reason',''), 220)}"]
            if head and head.lower() != (p.get("title") or "").lower():
                out.append(f"headline: {head}")
            if r.get("bio", "").strip():
                out.append(f"bio: {clip(r['bio'], args.bio)}")
            if len(exp) > 1:
                out.append(f"earlier: {clip(', '.join(exp[1:4]), 200)}")
            if p.get("flags"):
                out.append(f"flags: {p['flags']} (write neutral, title-based copy)")
            sig = signal_line(r.get("source_post", ""), group_of(p, gmap), signals,
                              tuple(str(b) for b in _banned))
            if sig:
                out.append(sig)
            out.append("")
        f = mdir / f"_profiles-{name}.md"
        f.write_text("\n".join(out), encoding="utf-8")
        index[name] = [p["person_id"] for p in ppl]
        print(f"  {name:22s} {len(ppl):3d} people  {f.stat().st_size:7,} bytes  "
              + ", ".join(f"{g} {n}" for g, n in groups.most_common(5)))
    if args.only_missing and idx.exists():
        index = {**json.loads(idx.read_text()), **index}
    idx.write_text(json.dumps(index, indent=1), encoding="utf-8")
    ok, why = card_is_fresh(cdir, "messages")
    if not ok:
        print(f"\n  ⚠ card-messages.md is {why}: run `outbound_pack.py card --campaign "
              f"{cdir.name} --for messages` before the agents start")
    print("\nOne message-sequencer per batch, in parallel. Each reads card-messages.md and its\n"
          "own _profiles-<batch>.md, and nothing else.")
    return 0


# ================================================================== split + check messages

PERSON_FILE = """\
---
product: {product}
campaign: {campaign}
---
# {full_name} — {title} — {company}

## Context used
- Angle: {angle}
- Hook: {hook}
- Proof point: {proof}

---

## Connection request (Day 0)
_Без note — отправляем запрос в друзья без сопроводительного текста._

## Message 1 — Opener (сразу после принятия запроса)
{m1}

**Char count:** {n1} / {c1}

## Message 2 — Value + demo call (+5 дней, если нет ответа)
{m2}

**Char count:** {n2} / {c2}
"""


# P4, «messages as slots» (Vadim 2026-12-17: test on Hlib's second list). With `messages: slots`
# in the hypothesis frontmatter the writer fills six slots per person and this script assembles
# the messages: greeting, the pack's boundary line, the US compliance line, the page and calendar
# links and the signature come from code, so they can't drift, and each slot is gated on its own.
SLOTS = {1: ("opener", "product", "question"), 2: ("value", "link", "ask")}
SLOT_KEYS = "|".join(SLOTS[1] + SLOTS[2])


def slots_mode(fm: dict) -> bool:
    return str(fm.get("messages") or "").strip().lower() == "slots"


def boundary_line(fm: dict) -> str:
    for pk in rule_packs(fm):
        m = re.search(r'Boundary line[^"\n]*verbatim:\*\*\s*"([^"]+)"', pk.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    return ""


def compliance_line(profile: str) -> str:
    if REG.market_profile(profile) != "nick":          # US health only (rules/common.md)
        return ""
    f = ROOT / "brand-assets" / "product-info" / "compliance.md"
    m = re.search(r'\*\*US / health:\*\*\s*"([^"]+)"', f.read_text(encoding="utf-8")) if f.exists() else None
    return m.group(1) if m else ""


def parse_slots(body: str) -> dict[str, str]:
    return {k: " ".join(v.split()) for k, v in re.findall(
        rf"(?ms)^({SLOT_KEYS})[ \t]*:[ \t]*(.+?)(?=^(?:{SLOT_KEYS})[ \t]*:|\Z)", body)}


def assemble_slots(pid: str, p: dict, m: dict, fm: dict, profile: str) -> tuple[str, str, list[str]]:
    errs: list[str] = []
    s = {1: parse_slots(m["m1"]), 2: parse_slots(m["m2"])}
    for n, keys in SLOTS.items():
        errs += [f"{pid}: M{n} slot `{k}` missing" for k in keys if not s[n].get(k)]
    if errs:
        return m["m1"], m["m2"], errs
    q = s[1]["question"]
    if q.count("?") != 1 or not q.endswith("?"):
        errs.append(f"{pid}: `question` is one question ending in «?»")
    errs += [f"{pid}: `{k}` has «?»: the only question is `question`" for k in ("opener", "product", "value", "link")
             if "?" in s[1 if k in SLOTS[1] else 2][k]]
    if s[2]["link"].count("{page}") != 1:
        errs.append(f"{pid}: `link` carries {{page}} exactly once")
    elif re.search(r"\{page\}[.,;:!]", s[2]["link"]):
        errs.append(f"{pid}: `link`: no punctuation right after {{page}}")
    cal = calendar_link(profile, fm)
    if "{calendar}" in s[2]["ask"]:
        errs.append(f"{pid}: `ask` has {{calendar}}: drop it, the script puts the booking link on its own line")
    for n in (1, 2):
        for k, v in s[n].items():
            if re.search(r"https?://|\bwww\.", v):
                errs.append(f"{pid}: `{k}` carries a URL: only {{page}} and {{calendar}}")
            if re.match(r"[A-Z][^.:?!]{0,40}:\s", v):
                errs.append(f"{pid}: `{k}` opens with a label")
    sig = OWNER.get(profile, "")
    fixed = " ".join(x for x in (boundary_line(fm), compliance_line(profile)) if x)
    page = str(fm.get("angle_source") or "").strip()
    hi = f"Hi {greet_name(p)},"
    m1 = "\n\n".join([hi, s[1]["opener"], s[1]["product"], q, sig])
    # QC 2026-12-17 (slots): the boundary line between value and link read as a disclaimer;
    # it now follows the link, and the calendar sits alone on the last line (common.md).
    ask = s[2]["ask"] + (f"\n{cal}" if cal else "")
    m2 = "\n\n".join(x for x in [hi, s[2]["value"], s[2]["link"].replace("{page}", page), fixed,
                                   ask, sig] if x)
    return m1, m2, errs


def slot_repeats(parsed: dict, by_id: dict, gmap: dict) -> list[str]:
    """Same slot opening (first six words) for two people at one company: hard (QC 2026-12-17)."""
    seen: dict[tuple, str] = {}
    errs = []
    for pid, m in parsed.items():
        p = by_id.get(pid)
        if not p or "slots" not in m:
            continue
        g = group_of(p, gmap)
        for k, v in m["slots"].items():
            if k == "link":
                continue
            key = (g, k, " ".join(re.findall(r"[a-z0-9']+", v.lower())[:6]))
            if key in seen:
                errs.append(f"{pid}: `{k}` opens like {seen[key]}'s at {g}: write it differently")
            else:
                seen[key] = pid
    return errs


def parse_batch(text: str) -> tuple[dict[str, dict], list[str]]:
    out: dict[str, dict] = {}
    errs: list[str] = []
    parts = re.split(r"(?m)^@@@[ \t]*(\S+)[ \t]*$", text)
    for i in range(1, len(parts), 2):
        pid, body = parts[i].strip().lower(), parts[i + 1]
        m = re.search(r"(?ms)^(.*?)^---[ \t]*M1[ \t]*$(.*?)^---[ \t]*M2[ \t]*$(.*)\Z", body)
        if not m:
            errs.append(f"{pid}: needs `--- M1` and `--- M2` markers, each on its own line")
            continue
        head = dict(re.findall(r"(?m)^(hook|proof)\s*:\s*(.+)$", m.group(1)))
        if pid in out:
            errs.append(f"{pid}: appears twice in the batch file")
        out[pid] = {"hook": head.get("hook", "").strip(), "proof": head.get("proof", "").strip(),
                    "m1": m.group(2).strip(), "m2": m.group(3).strip()}
    return out, errs


def cmd_split_messages(args) -> int:
    cdir = cdir_of(args.campaign)
    src = Path(args.infile)
    if not src.exists():
        src = cdir / args.infile
    if not src.exists():
        print(f"✗ no batch file {args.infile}", file=sys.stderr)
        return 2
    batch = re.sub(r"^_batch-|\.md$", "", src.name)
    people, _ = expected_people(cdir)
    by_id = {p["person_id"]: p for p in people}
    parsed, errs = parse_batch(src.read_text(encoding="utf-8"))
    unknown = [p for p in parsed if p not in by_id]
    for u in unknown:
        close = difflib.get_close_matches(u, list(by_id), n=1, cutoff=0.8)
        errs.append(f"{u}: not on the send list" + (f" (did you mean {close[0]}?)" if close else ""))
    gmap = group_map(cdir)
    fm = hypothesis_of(cdir)[1]
    caps = caps_of(fm)
    if slots_mode(fm):
        profile = profile_of(cdir, fm)
        for pid, m in parsed.items():
            if pid in by_id:
                m["slots"] = {**parse_slots(m["m1"]), **parse_slots(m["m2"])}
                m["m1"], m["m2"], e = assemble_slots(pid, by_id[pid], m, fm, profile)
                errs += e
        errs += slot_repeats(parsed, by_id, gmap)
    mdir = cdir / "messages"
    mdir.mkdir(exist_ok=True)
    written = 0
    for pid, m in parsed.items():
        p = by_id.get(pid)
        if not p:
            continue
        (mdir / f"{pid}.md").write_text(PERSON_FILE.format(
            product=fm.get("product", "fitxpress"), campaign=cdir.name,
            full_name=p.get("full_name", ""), title=p.get("title", ""),
            company=p.get("company_name", ""),
            angle=p.get("recommended_message_angle", ""), wave=wave_of(p),
            hook=m["hook"] or "—", proof=m["proof"] or "—",
            m1=m["m1"], n1=len(m["m1"]), m2=m["m2"], n2=len(m["m2"]),
            c1=caps[1], c2=caps[2]), encoding="utf-8")
        written += 1
    print(f"→ {rel(src)}: {written} people written to messages/")
    for e in errs[:12]:
        print(f"  ✗ {e}")
    rc = run_check(cdir, batch=batch, quiet_ok=False)
    return 1 if errs else rc


def load_detector():
    p = ROOT / "brand-assets" / "style-guides" / "scripts" / "detect-ai-tells.py"
    return _load("detect_ai_tells", p) if p.exists() else None


def client_names() -> list[str]:
    names = set(REG.EXISTING_CUSTOMERS) | {"Erakulis"}
    cs = ROOT / "brand-assets" / "product-info" / "case-studies"
    for f in cs.glob("*.md") if cs.exists() else []:
        m = re.search(r"(?m)^# (?:Case Study[:—-]\s*)?(.+)$", f.read_text(encoding="utf-8"))
        if m:
            names.add(re.sub(r"\s*[\(—-].*$", "", m.group(1)).strip())
    return sorted(n for n in names if len(n) > 3)


def competitor_names() -> list[str]:
    f = ROOT / "brand-assets" / "competitors" / "list.md"
    if not f.exists():
        return ["Prism Labs", "Bodygram", "Size Stream"]
    direct = md_section(f, "Direct competitors")
    return re.findall(r"(?m)^### (.+)$", direct) or ["Prism Labs", "Bodygram", "Size Stream"]


# Exactly what outbound-message1-template.md bans, no more. The same template LISTS
# "Noticed your background" and "Came across your work" among its hook phrases, so they are
# not failures: on 2026-09-28 this gate (and the coordinator before it) treated them as
# generic and was wrong about the rule.
GENERIC_OPENER = re.compile(
    r"^(i hope this (finds|message)|hope (you('re| are)|this finds) |"
    r"i came across your profile|came across your profile|i noticed you work at|"
    r"i help companies|i admire your|excited about your)", re.I)
# "80+ body measurements per scan" is a product fact, not a price: «per scan» alone is not
# a hit. A currency amount or a trial offer is.
PRICE_HARD = re.compile(r"[$€£]\s?\d|\d\s?(usd|eur|gbp)\b|free trial", re.I)
# Lower case only for "tier": "TIER Mobility" is a former employer, not a price plan.
PRICE_SOFT = re.compile(r"\b[Pp]ric(e|es|ing)\b|\btiers?\b")


# What "a product specific" is, mechanically. The 2026-07-21 campaign sent 307 first
# messages and none carried one; it drew 1 reply from 67 sends.
# "two photos" spelled out counts as the number too (2026-11-02, eu-insurance-underwriting):
# the gate took only the digit form, so ~40 writers who wrote the words in Message 1 bolted
# a number onto Message 2 ("It comes from 2 photos, front and side.", "It returns 80+ body
# measurements.", "112,100 scans…" as M2's first sentence) to pass, and QC scored it.
NUMBER_FACT = re.compile(
    r"\b\d[\d,.]*\+?\s?(%|body measurements|measurements|scans|seconds|sec\b|weeks?|days?|"
    r"photos|minutes?)|\b\d+-\d+\s?(weeks?|%)|\bunder \d+|\btwo (?:phone |smartphone )?photos\b", re.I)
PRODUCT_SPECIFIC = re.compile(
    r"two (phone |smartphone )?photos|2 photos|3D (body |progress |model)|body composition|"
    r"body measurements|lean mass|fat mass|SDK|API", re.I)


def first_sentence(body: str) -> str:
    paras = [p.strip() for p in body.split("\n\n") if p.strip()]
    text = paras[1] if len(paras) > 1 and re.match(r"(hi|hello|hey)\b", paras[0], re.I) \
        else (paras[0] if paras else "")
    return re.split(r"(?<=[.?!:])\s", text, maxsplit=1)[0].strip()


def read_messages(path: Path) -> dict[int, str]:
    text = path.read_text(encoding="utf-8")
    return {int(n): b.strip() for n, b in
            re.findall(r"## Message (\d)[^\n]*\n(.*?)\n\*\*Char count", text, re.S)}


SPEED_PHRASE = "under 45 seconds from the photos to structured results"

# "100+" is every 3DLOOK client of all time, both products (proof-points.md:108). On
# 2026-10-07 fourteen messages turned it into current FitXpress users: "100+ clients use
# FitXpress today", "already in use at 100+ clients", "More than 100 clients use FitXpress".
_N100 = r"(?:100\+|(?:over|more than)\s+100\b|\b100\s+(?:clients|customers))"
HUNDRED_USE = re.compile(
    rf"{_N100}\s*(?:clients|customers|companies)?\s+(?:already\s+)?(?:use|uses|using|run|runs|rely)\b"
    rf"|\b(?:in use at|used by|already used? by)\s+{_N100}"
    rf"|{_N100}[^.?!\n]{{0,40}}\btoday\b", re.I)

# "so" introducing a result, 2026-10-19 (us-employer-obesity-care): the detector's rule wants
# ", so" + a subject from its list + a verb from its list, and ~20 lines passed ("…, so your
# pipeline team can judge the load", "…, so the guided capture lives inside the app"). In a
# cold DM ", so <clause>" is that shape; the conversational ones ("so no pressure", "so just
# tell me", "so I am asking") and the non-result senses are left alone.
SO_RESULT = re.compile(
    r",\s+so\s+(?!that\b|far\b|many\b|much\b|long\b|few\b|often\b|well\b|to speak\b|called\b|"
    r"just\b|no\b|i\b|i'm\b|i'd\b|i'll\b|please\b|feel\b|if\b|here\b|let me\b)[a-z]", re.I)
# "let" / "lets" / "letting", 2026-11-02: terminology-guardrails §2.8 bans it in all content
# ("allow" instead), and two lines passed the gate ("A call would let me show", "ALLFINANZ
# lets authorised underwriters build…") until QC found them.
LET_WORD = re.compile(r"\b(?:let|lets|letting)\b", re.I)
# "plus" as a connector, 2026-11-05: terminology-guardrails bans it in all content and the gate
# never looked ("FitXpress is 2 photos plus a Smart Scales weight estimate…" passed). Lower case
# only, and a sentence-initial "Plus,": a product called "Advantage Plus II" is a name.
PLUS_WORD = re.compile(r"\bplus\b|(?:^|[.!?]\s+)Plus\b", re.M)
# The light hooks of the Message 1 template, by their first word ("Quick note", "Quick one",
# "Quick idea for you" are one hook to a reader who gets two of them). 2026-11-05: Northwestern
# Mutual 7/13 and Prudential 6/13 opened on «Noticed…»; the three-word check saw «noticed your
# background» and «noticed you moved» as different.
HOOK_WORDS = {"circling", "saw", "quick", "noticed", "came", "got", "curious", "spotted", "thought",
              "had", "caught", "wanted", "this", "made", "couldn't", "couldn’t"}
# The call line, 2026-11-05: after a rule against bare labels, ~70 of 277 Message 2s ended on a
# passive «Times are open at <link>» or a landing link after the call, and some no longer offered
# a call at all («Happy to take it from there whenever you are ready:»).
# A booking phrase next to the calendar link counts as the offer ("pick a time at", "my calendar
# is at", "walk through it together"): demanding the word "call" everywhere would make
# «on a call at» the next stock form.
CALL_WORDS = re.compile(
    r"\b(call|calls|talk|talking|conversation|chat|meet|meeting|speak|discuss|discussion|walkthrough)\b"
    r"|\bcalendar\b|\btogether\b|\b(walk|walking|go|going)\s+(you\s+)?through\b|\bcompare notes\b"
    r"|\b(book|pick|grab|find|choose|reserve|schedule|set up|arrange)\w*\b[^.?!]{0,25}\b(time|slot|times|slots)\b",
    re.I)
# Sentences that may share wording at one company: the product description (the card makes
# every M1 say what comes back) and the data-handling forms from compliance.md.
PRODUCT_SENT = re.compile(r"(?i)fitxpress|smart scales|two photos|2 photos|weight estimate|80\+|"
                          r"\bsdks?\b|\bapi\b|body composition|3d model|\bscan id\b")
DATA_FORMS = re.compile(r"(?i)deleted after processing|blurred|obscured at capture|encrypt|\btls\b|"
                        r"random identifiers?|legal@3dlook")
PRODUCT_NAMES = {"fitxpress": ("fitxpress", "3dlook"),
                 "mobile_tailor": ("mobile tailor", "3dlook")}
# A label in front of a number or a link, 2026-11-20 (QC 11/20): "For scale: 112,100…" ×3,
# "The scale so far is 112,100…" ×3 and "The page for this use case:" before all 17 URLs of
# one batch. A short lead-in that only announces what follows reads as a template.
LABEL_LEADIN = re.compile(
    r"(?:^|(?<=[.!?]\s)|(?<=\n))((?:[A-Z][\w'’]*)(?:\s+[\w'’]+){0,5})\s*:\s+(?=https?://|www\.|\d)"
    r"|(?i:\bthe scale so far\b|\bfor scale\b)", re.M)
LABEL_OK = re.compile(r"(?i)calendar|book|slot|schedule|talk|call|chat|\btime\b")      # the call line may say "My calendar:"
# British spelling in a US campaign, 2026-11-20: personalised ×3, standardised, white-labelled.
# Every market since 2026-11-30 (terminology-guardrails.md §1.11): a hard fail for campaigns dated
# from then, a note for the ones approved before.
US_SPELLING_FROM = "2026-11-30"


GREETING_STRICT_FROM = "2026-12-17"


PHRASE_GATES = [
    # 2026-12-21: a QC table's «(source: live GLP-1 page …; not in the card)» was pasted into a
    # real Message 2 together with the replacement text, and every gate stayed green.
    ("internal note in the copy", re.compile(
        r"(?i)\((?:source|from the|see the|note)\b[^)\n]*\)|[«»]|\bnot in the card\b|\b(?:must|should)-fix\b"
        r"|\b(?:proof-points|hypothesis|card-messages|icp-detail)\b|\b[\w-]+(?-i:\.md)\b"),
     "a working note, not copy: delete it"),
    ("sender claims authorship", re.compile(
        r"(?i)\bI(?:'ve| have)? (?:wrote|written|built|created|drafted|described|outlined|summed up|laid out|set out|pulled together)\b"
        r"|\bI(?:'ve| have)? put\b[^.?!]{0,60}(?:page|https?://|www\.|\bat\b)"
        r"|\bmy (?:own )?(?:page|write-?up|description|overview|summary|notes?|guide)\b"),
     "the page is 3DLOOK's: no first-person authorship"),
    ("data claim off the approved forms", re.compile(
        r"(?i)\b(?:data|record|records|results|scans?)\b[^.?!]{0,40}\bstays? (?:with|inside|in)\b"),
     "delete it or use the pack's data-handling wording"),
    ("label before a fact", re.compile(
        r"(?m)^(?:On (?:the )?[a-z][a-z -]{1,20}|The [a-z]+ side of [^:\n]{1,40}|A number for scale|Quick context(?: on [a-z]+)?|One more number[^:\n]{0,30}|Short note[^:\n]{0,30}|Worth knowing[^:\n]{0,30}):\s"),
     "no label opening a paragraph: say it in a sentence"),
    ("presumed knowledge", re.compile(
        r"(?i)(?<!do )(?<!did )\byou(?:'ve| have| will| would| probably| likely| already)* (?:know|seen|heard|noticed)\b"
        r"|\bas you know\b|\byou probably (?:care|want|need)\b"
        r"|(?m:^|[.!?]\s+)for an? (?:ceo|founder|co-founder|cpo|cmo|coo|president|clinician|product lead)\b"),
     "state the point; never tell the reader what they know or have seen"),
]


def greet_name(p: dict) -> str:
    """The name for «Hi X,»: first token of first_name, no title, no initial (QC 2026-12-17:
    «Hi Sean K,», «Hi Dr. Darren,», «Hi Jennifer M.,» came straight from the export)."""
    first = re.sub(r"^(dr|prof|mr|mrs|ms)\.?\s+", "", (p.get("first_name") or "").strip(), flags=re.I)
    toks = [x for x in first.split() if not re.fullmatch(r"[A-Za-z]\.?", x)]
    return toks[0].strip(",.") if toks else first


def us_spelling_binds(campaign: str) -> bool:
    """True when British spelling fails this campaign, False when it is only a note."""
    return campaign[:10] >= US_SPELLING_FROM


# Explicit stems only: a pattern on "-ise" or "-lled" hits exercise, franchise, called, filled.
BRITISH = re.compile(
    r"(?i)\b(?:personali|standardi|organi|optimi|recogni|prioriti|customi|reali|minimi|maximi|"
    r"summari|finali|normali|visuali|categori|digitali|moneti|utili|speciali|centrali|locali|"
    r"authori|characteri|modernis|synchroni|capitali|emphasi|incentivi|operationali|"
    r"contextuali|individuali|initiali|stabili|tokeni|anonymi|democrati|industriali)"
    r"s(?:e|ed|es|ing|ation|ations)\b"
    r"|\banaly[s](?:e|ed|es|ing)\b"
    r"|\b(?:label|model|travel|cancel|signal|counsel|level|fuel)l(?:ed|ing)\b"
    r"|\b(?:colour|behaviour|favour|honour|programme|centre|licence|catalogue)s?\b")
NAME_SUFFIX = re.compile(r"(?i)[\s-]+(health|healthcare|medical|clinic|australia|uk|usa|us|europe|"
                         r"group|inc\.?|ltd\.?|pty ltd|life|financial|americas|america|insurance|"
                         r"assurance|holdings|company|co\.?)$")
NAME_GENERIC = {"the", "first", "national", "american", "general", "united", "global", "new",
                "mutual", "life", "health", "pacific", "standard"}


def fold_accents(s: str) -> str:
    """«mehiläinen» → «mehilainen»: accents off, for name matching only."""
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def company_names(g: str) -> set[str]:
    """Forms of a group name a Message 1 may use: the full name, its slug keys, the name with
    legal or geographic tails cut ("Guardian Life" → "guardian", "Munich Re Life US" → "munich
    re"), the text in brackets, and a distinctive first word ("Hannover Life Re America" →
    "hannover"). 2026-11-05: the gate wanted «Guardian Life» and «Securian Financial» verbatim
    and flagged 76 people, 67 of whom named the company in its short form."""
    low = g.lower().strip()
    names = {low} | {k.replace("-", " ") for k in PIPE.company_keys(g)}
    outside = re.sub(r"\([^)]*\)", " ", low).strip()
    # Bracket text is a list of brands or former names: "Interactive Strength (FORME, CLMBR)"
    # must accept "FORME" alone, since its account facts ban the holding name (2026-11-20).
    for inner in re.findall(r"\(([^)]*)\)", g):
        names.add(inner.strip().lower())
        names |= {p.strip().lower() for p in re.split(r"\s*[,/;]\s*|\s+or\s+", inner)
                  if len(p.strip()) >= 3}
    short = re.sub(r"^the\s+", "", outside)
    while True:
        cut = NAME_SUFFIX.sub("", short).strip()
        if cut == short:
            break
        short = cut
    if len(short) >= 3:
        names.add(short)
    words = re.findall(r"[a-z0-9&'’.]+", re.sub(r"^the\s+", "", outside))
    if words and len(words[0]) >= 4 and words[0] not in NAME_GENERIC:
        names.add(words[0])
    return {n for n in names if n}
# Product and company names the claims detector would misread: "diagnose" inside
# "vers.diagnose" (a German risk-check platform and a prospect) failed as a diagnosis claim on
# 2026-11-02, and the writer dropped the platform's name from its own CEO's message.
DETECTOR_MASK = re.compile(r"\bvers\.diagnose\b", re.I)
# A link with punctuation glued to it, 2026-10-19: 43 messages ended the calendar link with a
# period ("…nick-omelchak. If…") and two AU FAQ links did the same; a client that keeps the
# period in the link opens a 404.
LINK_PUNCT = re.compile(r"https?://[^\s]*?[.,;:!?)](?=\s|$)")
# A call length, written as a number or a word ("ten minutes" passed on 2026-10-19). Only a
# failure where the hypothesis bans it: older campaigns offered "15 minutes" by design.
CALL_LENGTH = re.compile(
    r"\b(?:\d+|five|ten|fifteen|twenty|thirty|forty[- ]five|sixty|a few)[- ]?(?:min|mins|minutes?)\b"
    r"|\bhalf an hour\b", re.I)
# Card wording as copy, 2026-10-19: QC found ~40 rule sentences restated in messages ("body
# composition values are estimates", "the phone as the only hardware", "the care team picks
# the scans"). Five-word runs shared with the rule text (the "Rules for steps" section and
# the lane notes), outside quotes, are counted per campaign. Account facts are left out: a
# company line is supposed to reuse them. Runs that carry a product or compliance fact are
# allowed copy and skipped.
CARD_QUOTED = re.compile(r"\"[^\"]*\"|«[^»]*»|“[^”]*”|`[^`]*`")
CARD_WORDS = re.compile(r"[a-z0-9+%]+")
PRODUCT_WORDS = re.compile(
    r"80\+|\bphotos?\b|\bmeasurements?\b|\b3d\b|\bapi\b|\bsdks?\b|\bbmi\b|\bbmr\b|\bscans?\b|\bwhite\b|"
    r"\blabel\b|\bseconds\b|\bmass\b|\bguid(?:ance|ed)\b|\bscreen\b|\bcapture\b|\bwaist\b|\bhip\b|\bdelete[ds]?\b|"
    r"\bprocessing\b|\bencrypt\w*\b|\bbaa\b|\bhipaa\b")
LANE_NOTE = re.compile(r"(?m)^\s*- \*\*`[a-z-]+`\*\*.*$")


def five_grams(text: str) -> set[str]:
    w = CARD_WORDS.findall(text.lower())
    return {" ".join(w[i:i + 5]) for i in range(len(w) - 4)}


def card_rule_grams(text: str) -> set[str]:
    """Five-word runs of the rule text the messages card carries, minus quoted sentences
    (verbatim copy is licensed there) and minus the fact files' own wording."""
    rules = [b for t, b in h2_sections(text) if "rules for steps" in t.lower()]
    # 2026-12-17: the shared packs are card rule text too, except the sections whose
    # content the writer is meant to use (the idea, the pain topics, what the scan is).
    for pk in rule_packs(frontmatter(text)):
        if pk.exists():
            rules += [b for t, b in h2_sections(pk.read_text(encoding="utf-8"))
                      if not re.search(r"idea|pain|what the scan is", t, re.I)]
    lanes = [m.group(0) for t, b in h2_sections(text) if "message angle" in t.lower()
             for m in LANE_NOTE.finditer(b)]
    grams = {g for g in five_grams(CARD_QUOTED.sub(" ", "\n".join(rules + lanes)))
             if not PRODUCT_WORDS.search(g)}
    pi = ROOT / "brand-assets" / "product-info"
    for f in ("proof-points.md", "compliance.md", "messaging.md"):
        if (pi / f).exists():
            grams -= five_grams((pi / f).read_text(encoding="utf-8"))
    return grams


QT_STOP = set("""a an the of on in at to for and or with by from as is are be would could does do how
what which who whose where when that this those these their its it there than before after into
about any each one new own person people team company""".split())


def question_targets(hyp_text: str) -> list[tuple[str, set[str]]]:
    """(target, content words) for every "Question targets:" item in the lane notes."""
    out = []
    for t, b in h2_sections(hyp_text):
        if "message angle" not in t.lower():
            continue
        for m in LANE_NOTE.finditer(b):
            q = re.search(r"Question targets?:\s*(.*?)(?:\.\s+(?:Message 2|Pricing heads)\b|\.\s*$|$)",
                          m.group(0))
            if not q:
                continue
            for item in re.split(r";\s*", q.group(1)):
                words = {w for w in CARD_WORDS.findall(CARD_QUOTED.sub(" ", item).lower())
                         if w not in QT_STOP and len(w) > 2}
                if len(words) >= 4:
                    out.append((item.strip(), words))
    return out


# Sentences the card makes verbatim, so a company-wide repeat of their opening is expected.
MANDATED_STEMS = ("in most enterprise deployments", "fitxpress is not a medical device",
                  "we support hipaa-governed deployments",
                  "for most evaluated measurements", "for most of the evaluated",
                  "3dlook has worked with 100+", "112,100 scans", "one weight-management platform ran",
                  # 2026-11-20: the live page's repeatability form and the "what it is not" line
                  "repeated scans typically differ", "provides structured body data")


def run_check(cdir: Path, batch: str | None = None, quiet_ok: bool = False) -> int:
    people, src = expected_people(cdir)
    _, fm = hypothesis_of(cdir)
    profile = profile_of(cdir, fm)
    mdir = cdir / "messages"
    if batch:
        idx = mdir / "_batches.json"
        ids = set(json.loads(idx.read_text()).get(batch, [])) if idx.exists() else set()
        if not ids:
            print(f"  ⚠ batch «{batch}» is not in messages/_batches.json: checking every person")
        else:
            people = [p for p in people if p["person_id"] in ids]
    gmap = group_map(cdir)
    gforms = group_name_forms(cdir)
    owner = OWNER.get(profile, "")
    link = calendar_link(profile, fm)
    banned = fm.get("banned_terms") or []
    banned = [banned] if isinstance(banned, str) else banned
    clients = [c for c in client_names()]
    rivals = competitor_names()
    det = load_detector()
    # The number rule belongs to the campaign, not to the pipeline. A hypothesis that
    # carries a message gate ("every message 1 carries a product specific") makes it a
    # failure; without one it is a note, because `2026-09-27-uk-bariatric-prequal` was
    # approved and sent with 18 article-led pairs that cite no number.
    hyp_text = hypothesis_of(cdir)[0]
    demands_specific = bool(re.search(r"message 1 gate|product specific", hyp_text, re.I)) \
        or str(fm.get("message_gate", "")).lower() in ("specific", "number", "true", "yes")
    # A line that overrides the shared rule quotes it («Override `rules/common.md` «No call length
    # or minutes»: … 15 minutes»), 2026-12-22 CES app campaigns: it lifts the ban, not sets it.
    bans_call_length = any(re.search(r"no call length|no minutes", l, re.I)
                           and not re.search(r"\boverride\b", l, re.I) for l in hyp_text.splitlines())
    rule_grams = card_rule_grams(hyp_text)
    copied: dict[str, set[str]] = defaultdict(set)

    ref_call = referral_call(fm)
    strict = strict_gate(fm)
    hooks: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    hard: list[tuple[str, str, str]] = []      # (code, person, detail)
    soft: list[tuple[str, str, str]] = []
    bodies: dict[tuple[str, int], str] = {}
    lens = {1: [], 2: []}

    for p in people:
        pid = p["person_id"]
        f = mdir / f"{pid}.md"
        if not f.exists():
            hard.append(("missing", pid, f"no message file for {p.get('full_name')}"))
            continue
        msgs = read_messages(f)
        for n in (1, 2):
            b = msgs.get(n, "")
            if not b:
                hard.append(("missing", pid, f"Message {n} is empty"))
                continue
            bodies[(pid, n)] = b
            lens[n].append(len(b))
            tag = f"{pid} M{n}"
            for lm in LABEL_LEADIN.finditer(b):
                if not LABEL_OK.search(lm.group(0)):
                    soft.append(("label before a number or link", tag,
                                 f"«{clip(lm.group(0).strip(), 40)}»: say it in a sentence or drop it"))
                    break
            # US spelling in every market since the 2026-11-24 Doc (terminology-guardrails.md
            # §1.11); it was a note for `nick` only. With the detector loaded its
            # `british_spelling` hard fail reports it, so this is the fallback.
            if not det:
                bm = BRITISH.search(b)
                if bm:
                    (hard if us_spelling_binds(cdir.name) else soft).append(
                        ("British spelling", tag, f"«{bm.group(0)}»"))
            if len(b) > caps_of(fm)[n]:
                hard.append(("too long", tag, f"{len(b)} / {caps_of(fm)[n]}"))
            lines = [x.strip() for x in b.splitlines() if x.strip()]
            if owner and lines[-1] != owner:
                hard.append(("signature", tag, f"last line is «{clip(lines[-1], 40)}», not «{owner}»"))
            first = greet_name(p)
            if first and first.lower() not in lines[0].lower():
                soft.append(("greeting", tag, f"«{clip(lines[0], 40)}» has no «{first}»"))
            elif first and cdir.name[:10] >= GREETING_STRICT_FROM and re.search(
                    rf"(?i)\b(?:dr|prof)\.?\s+{re.escape(first)}|\b{re.escape(first)}\s+[A-Z]\.?(?=[\s,!])",
                    lines[0]):
                hard.append(("greeting", tag, f"«{clip(lines[0], 40)}»: first name only, «Hi {first},»"))
            if not det and re.search(r"[—–]", b):          # the detector reports it itself
                hard.append(("dash", tag, "em or en dash"))
            for name in clients:
                if re.search(rf"\b{re.escape(name)}\b", b, re.I) and \
                        norm_company(name) not in norm_company(p.get("company_name", "")):
                    hard.append(("client named", tag, name))
            for name in rivals:
                if re.search(rf"\b{re.escape(name)}\b", b, re.I):
                    hard.append(("competitor named", tag, name))
            for term in banned:
                if re.search(rf"\b{re.escape(term)}\b", b, re.I):
                    hard.append(("campaign ban", tag, term))
            m = PRICE_HARD.search(b)
            if m:
                hard.append(("pricing", tag, m.group(0)))
            else:
                m = PRICE_SOFT.search(b)
                if m:
                    s = next((x for x in re.split(r"(?<=[.?!])\s", b) if m.group(0) in x), "")
                    soft.append(("pricing word", tag, clip(s, 110)))
            # A note, not a failure: messaging.md itself carries "Two photos. 80+
            # measurements. 45 seconds." The guardrails (§2.13) ban "80+ body metrics" and
            # name "80+ body measurements" as the approved claim, so that is the preference.
            if re.search(r"80\+\s+measurements", b, re.I):
                soft.append(("terminology", tag, "«80+ measurements»: §2.13 prefers «80+ body measurements»"))
            m = HUNDRED_USE.search(b)
            if m:
                hard.append(("100+ clients wording", tag,
                             f"«{clip(m.group(0), 50)}»: all-time 3DLOOK count, write "
                             "«3DLOOK has worked with 100+ clients»"))
            fs = first_sentence(b)
            if GENERIC_OPENER.search(fs):
                hard.append(("generic opener", tag, clip(fs, 70)))
            m = SO_RESULT.search(b)
            if m:
                hard.append(("«so» introducing a result", tag,
                             f"«…{clip(b[max(0, m.start() - 30):m.end() + 30], 80)}»: two sentences, or «allowing…»"))
            m = LET_WORD.search(re.sub(r"https?://\S+", " ", b))
            if m:
                hard.append(("«let»", tag,
                             f"«…{clip(b[max(0, m.start() - 25):m.end() + 25], 70)}»: «allow» (terminology §2.8)"))
            m = PLUS_WORD.search(re.sub(r"https?://\S+", " ", b))
            if m:
                hard.append(("«plus» as a connector", tag,
                             f"«…{clip(b[max(0, m.start() - 25):m.end() + 25], 70)}»: «along with», «as well as» "
                             "or a second sentence"))
            m = LINK_PUNCT.search(b)
            if m:
                hard.append(("punctuation on a link", tag,
                             f"«{clip(m.group(0)[-30:], 40)}»: nothing may touch the end of a URL"))
            m = CALL_LENGTH.search(b)
            if m and bans_call_length:
                hard.append(("call length", tag, f"«{m.group(0)}»: the hypothesis bans any call length"))
            for g in five_grams(re.sub(r"https?://\S+", " ", b)) & rule_grams:
                copied[g].add(pid)
            if det:
                r = det.analyze(DETECTOR_MASK.sub("the platform", b), "en", "dm", profile)
                for hf in r.get("hard_fails", []):
                    marks = ", ".join(sorted({h["marker"] for h in hf["hits"]})[:3])
                    # US spelling binds campaigns from US_SPELLING_FROM on. An earlier one may have
                    # been approved in British English, and it is not retro-edited: a note only.
                    sink = soft if (hf["category"] == "british_spelling"
                                    and not us_spelling_binds(cdir.name)) else hard
                    sink.append((f"detector: {hf['category']}", tag, marks))
                for v in r.get("house_rule_violations", []):
                    hard.append(("detector: house rule", tag, clip(str(v), 90)))
        angle = (p.get("recommended_message_angle") or "").lower()
        if (angle != "referral" or ref_call) and msgs.get(1) and msgs.get(2):
            m1 = re.sub(r"https?://\S+", "", msgs[1])
            pair = m1 + " " + re.sub(r"https?://\S+", "", msgs[2])
            sink = hard if demands_specific else soft
            if not (NUMBER_FACT.search(m1) or PRODUCT_SPECIFIC.search(m1)):
                sink.append(("no product specific", f"{pid} M1",
                             "say what the scan returns, from the card's facts"))
            if not NUMBER_FACT.search(pair):
                sink.append(("no number", f"{pid}",
                             "neither message cites a number from the card's facts"))
        m2 = msgs.get(2, "")
        m1 = msgs.get(1, "")
        if cdir.name[:10] >= GREETING_STRICT_FROM:
            # QC 2026-12-17 round 2 (hlib): three phrase classes the writer kept producing.
            for n_, body_ in ((1, m1), (2, m2)):
                for label_, rx_, fix_ in PHRASE_GATES:
                    hit_ = rx_.search(body_ or "")
                    if hit_:
                        hard.append((label_, f"{pid} M{n_}", f"«{clip(hit_.group(0), 50)}»: {fix_}"))
        if ref_call and m1:
            # «в первом сообщении вопрос а во втором звонок» (Vadim, 2026-10-07)
            if "?" not in m1:
                hard.append(("no question in Message 1", f"{pid} M1", "referral_call: M1 asks"))
            elif m1.count("?") > 1 and cdir.name[:10] >= GREETING_STRICT_FROM:
                # QC 2026-12-17: a rhetorical «…: what do visits see?» before the real question.
                hard.append(("two questions in Message 1", f"{pid} M1",
                             f"{m1.count('?')} question marks: one question, the rest as statements"))
            # Any link, not only the calendar: 2026-10-07 a privacy-FAQ link sat in a
            # Message 1 and passed, because only the calendar URL was looked for.
            url = re.search(r"https?://\S+|\bwww\.\S+", m1)
            if url:
                hard.append(("link in Message 1", f"{pid} M1",
                             f"referral_call: no link in Message 1 ({clip(url.group(0), 50)})"))
            elif re.search(r"(?i)\b(call|calendar|book a|grab a slot|15 min)\b", m1):
                soft.append(("call ask in Message 1?", f"{pid} M1",
                             "referral_call: the call belongs in Message 2"))
        if link and m2 and link not in m2:
            (soft if angle == "referral" and not ref_call else hard).append(
                ("no calendar link", f"{pid} M2", f"angle {angle or '?'}"))
        # Six Superpower openers on 2026-09-29 never named Superpower or used one of its
        # card facts, and only QC caught it. The name is the cheap proxy; a fact without
        # the name is fine, so this stays a note.
        g = group_of(p, gmap)
        m1_low = (msgs.get(1) or "").lower()
        # The product by name, 2026-11-20 (us-connected-fitness, QC 11/20, Vadim): 11 Peloton
        # M1s said "a body scan" and "80+ body measurements" and never FitXpress or 3DLOOK,
        # which the product-specific check above accepts.
        if m1_low and not any(nm in m1_low for nm in PRODUCT_NAMES.get(
                str(fm.get("product", "fitxpress")).lower(), ("fitxpress", "3dlook"))):
            (hard if strict else soft).append(
                ("no product name in Message 1", f"{pid} M1",
                 "name FitXpress or 3DLOOK (Mobile Tailor for mobile_tailor) in Message 1"))
        if m1_low and g and g != "?":
            # copy says "9am" for 9amHealth, "Guardian" for Guardian Life, "FORME" for
            # "Interactive Strength (FORME, CLMBR)"
            names = company_names(g) | gforms.get(g, set())
            # 2026-12-15 (eu-glp1-programs): the group is filed as «Mehilainen» and the copy
            # says «Mehiläinen», the company's own spelling. Compare with accents folded too.
            m1_fold = fold_accents(m1_low)
            if not any(nm and (nm in m1_low or fold_accents(nm) in m1_fold) for nm in names):
                (hard if strict else soft).append(
                    ("no company line", f"{pid} M1",
                     f"«{g}» is not named in any form: name the company and give it a line only it gets"))
            w = re.findall(r"[a-z’']+", first_sentence(msgs.get(1) or "").lower())
            if w and w[0] in HOOK_WORDS:
                hooks[g][w[0].replace("’", "'")].append(pid)
        # The call line, 2026-11-05: last before the signature, and a call in so many words.
        if strict and link and m2 and link in m2:
            paras = [x.strip() for x in m2.split("\n\n") if x.strip() and x.strip() != owner]
            last = paras[-1] if paras else ""
            if link not in last:
                hard.append(("calendar link not last", f"{pid} M2",
                             f"the call line closes the message; «{clip(last, 50)}» comes after it"))
            elif not CALL_WORDS.search(last.replace(link, " ")):
                hard.append(("no call offer by the link", f"{pid} M2",
                             f"«{clip(last.replace(link, '').strip(), 60)}»: offer a call, a talk or a conversation"))

    dup: dict[str, list[str]] = defaultdict(list)
    for (pid, n), b in bodies.items():
        dup[re.sub(r"\s+", " ", b.split("\n\n", 1)[-1]).lower()].append(f"{pid} M{n}")
    for who in dup.values():
        if len(who) > 1:
            hard.append(("identical text", who[0], "same body as " + ", ".join(who[1:4])))
    for g, by_word in hooks.items():
        for word, who in by_word.items():
            if len(who) >= 2:
                (hard if strict else soft).append(
                    ("M1 hook word shared", f"{g} ×{len(who)}",
                     f"«{word.capitalize()}…» opens {len(who)} Message 1s: " + ", ".join(sorted(who)[:4])))

    for n in (1, 2):
        per_group: dict[tuple[str, str], list[str]] = defaultdict(list)
        overall: dict[str, list[str]] = defaultdict(list)
        for p in people:
            b = bodies.get((p["person_id"], n))
            if not b:
                continue
            fs = first_sentence(b).lower()
            per_group[(group_of(p, gmap), fs)].append(p["person_id"])
            overall[fs].append(p["person_id"])
        for (g, fs), who in per_group.items():
            if len(who) >= 3:
                soft.append((f"M{n} opener repeated", f"{g} ×{len(who)}",
                             f"«{clip(fs, 50)}»: " + ", ".join(who[:4])))
        for fs, who in overall.items():
            if len(who) >= max(4, len(people) // 8) and all(
                    len(v) < 3 for (g, f2), v in per_group.items() if f2 == fs):
                soft.append((f"M{n} opener repeated", f"campaign ×{len(who)}", f"«{clip(fs, 50)}»"))

    # Closing asks and speed wording, 2026-10-02 (Virta, 50 people at one company): the
    # gate saw openers only, and QC found "Open to a quick chat?" eight times and the
    # speed phrase reworded for the second campaign running.
    for n in (1, 2):
        ctas: dict[tuple[str, str], list[str]] = defaultdict(list)
        for p in people:
            b = bodies.get((p["person_id"], n))
            if not b:
                continue
            sents = [s.strip() for s in re.split(r"(?<=[.?!])\s+", re.sub(r"https?://\S+", "", b))
                     if s.strip() and s.strip() != OWNER.get(profile, "")]
            asks = [s for s in sents if s.endswith("?")]
            if asks:
                ctas[(group_of(p, gmap), asks[-1].lower())].append(p["person_id"])
        for (g, a), who in ctas.items():
            if len(who) >= 2:               # a pair at one company already reads as a merge
                soft.append((f"M{n} closing ask repeated", f"{g} ×{len(who)}",
                             f"«{clip(a, 50)}»: " + ", ".join(who[:4])))
    # Near-duplicates within a company, 2026-10-05: four campaigns in a row QC found
    # colleagues' sentences that differ only in their last words ("FitXpress is a guided
    # two-photo scan that returns 80+ body measurements…" for 26 of 33). Exact matching
    # missed them. Mandated verbatim sentences are skipped.
    import difflib
    # The US compliance line is mandated verbatim in every non-referral M2: on 2026-10-23 it
    # made 635 of the 638 near-duplicate notes and buried the rest.
    verbatim = ("repeated scans showed", "112,100 scans", "34,000 scans", "hipaa-governed deployments")
    # A campaign's own mandated sentences, 2026-11-05: the insurance compliance line («FitXpress is
    # not a medical device and does not make underwriting decisions.») is quoted in the hypothesis
    # and made 1,200 of 1,283 near-duplicate notes, burying the real twins. Any sentence the
    # hypothesis quotes in full is licensed copy.
    quoted = [q.strip(" \"«»“”`.").lower() for q in CARD_QUOTED.findall(hyp_text)]
    quoted = [q[:40] for q in quoted if len(q) >= 30]
    per_group_s: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    for p in people:
        for n in (1, 2):
            b = bodies.get((p["person_id"], n))
            if not b:
                continue
            for s in re.split(r"(?<=[.?!])\s+", re.sub(r"https?://\S+", "", b)):
                s = s.strip()
                low = s.lower()
                if len(s) > 40 and not any(v in low for v in verbatim) \
                        and not low.startswith(MANDATED_STEMS) and not any(q in low for q in quoted):
                    per_group_s[group_of(p, gmap)].append(
                        (p["person_id"], low.replace(SPEED_PHRASE, ""), s))
    for g, items in per_group_s.items():
        seen_pairs = set()
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                (pa, sa, ra), (pb, sb, rb) = items[i], items[j]
                if pa == pb or (pa, pb) in seen_pairs:
                    continue
                ratio = difflib.SequenceMatcher(None, sa, sb).ratio()
                if ratio >= 0.8:
                    seen_pairs.add((pa, pb))
                    # The same sentence at one company is a mail merge when it is forwarded
                    # (QC 2026-11-05: Munich Re 7/7 on one alitheia sentence). The product
                    # description and the data-handling forms may share wording, never a whole
                    # sentence; everything else may not share a near-copy either.
                    # 2026-11-20, Vadim «і дослівно теж можна»: colleagues may get the same
                    # sentence when it fits each of them, so this is a note, never a failure.
                    same = re.sub(r"\W+", " ", sa).strip() == re.sub(r"\W+", " ", sb).strip()
                    free = not (PRODUCT_SENT.search(ra) or DATA_FORMS.search(ra))
                    if strict and (same or (ratio >= 0.9 and free)):
                        soft.append(("same sentence at one company", f"{g}: {pa} / {pb}",
                                     f"«{clip(ra, 60)}»: allowed when it fits both (Vadim 2026-11-20)"))
                    else:
                        soft.append(("near-duplicate sentence", f"{g}: {pa} / {pb}", f"«{clip(sa, 50)}»"))
    # Message 2 across companies, 2026-11-20 (us-connected-fitness, QC 11/20, Vadim): four
    # batches could not see each other, and Eric Reimers (Trainerize) got Brandon Cowley's
    # (BODi) Message 2, Heidi Jones (Echelon) Danaé Hirsch's (iFIT). Mandated, product and
    # data-handling sentences may repeat across companies; any other whole sentence may not,
    # and neither may a whole body (greeting, call line and signature left out).
    m2_sents: dict[str, set[tuple[str, str]]] = defaultdict(set)
    m2_core: list[tuple[str, str, str]] = []
    for p in people:
        b = bodies.get((p["person_id"], 2))
        if not b:
            continue
        g = group_of(p, gmap)
        paras = [x.strip() for x in b.split("\n\n") if x.strip()]
        core = re.sub(r"https?://\S+", "", " ".join(paras[1:-2] if len(paras) > 3 else paras[1:-1]))
        norm = re.sub(r"\W+", " ", core.lower()).strip()
        if norm:
            m2_core.append((g, p["person_id"], norm))
        for s in re.split(r"(?<=[.?!])\s+", core):
            s = s.strip()
            low = s.lower()
            if len(s) <= 40 or any(v in low for v in verbatim) or any(st in low for st in MANDATED_STEMS) \
                    or any(q in low for q in quoted) or PRODUCT_SENT.search(s) or DATA_FORMS.search(s):
                continue
            m2_sents[re.sub(r"\W+", " ", low).strip()].add((g, p["person_id"]))
    for s, who in m2_sents.items():
        groups = {g for g, _ in who}
        if len(groups) >= 2:
            pairs = sorted(who)
            (hard if strict else soft).append(
                ("same Message 2 sentence at two companies",
                 ", ".join(f"{g}: {pid}" for g, pid in pairs[:4]),
                 f"«{clip(s, 60)}»: reword all but one"))
    for i in range(len(m2_core)):
        for j in range(i + 1, len(m2_core)):
            (ga, pa, ca), (gb, pb, cb) = m2_core[i], m2_core[j]
            if ga == gb:
                continue
            sm = difflib.SequenceMatcher(None, ca, cb)
            if sm.real_quick_ratio() >= 0.9 and sm.quick_ratio() >= 0.9 and sm.ratio() >= 0.9:
                (hard if strict else soft).append(
                    ("Message 2 repeated at another company", f"{ga}: {pa} / {gb}: {pb}",
                     "the two bodies are the same: give one its own value point"))
    # Sentence openings within a company, 2026-10-07 (eu-weight-loss-nutrition): the card's
    # sample easy out went into ~30 messages and one product-sentence opening into 10 of 15
    # people at one network. Their endings differed, so the whole-sentence check above
    # missed both; three QC rounds found them by hand. The first five words catch it.
    stems: dict[tuple[str, str], set[str]] = defaultdict(set)
    for p in people:
        for n in (1, 2):
            b = bodies.get((p["person_id"], n))
            if not b:
                continue
            paras = [x.strip() for x in re.sub(r"https?://\S+", "", b).split("\n\n") if x.strip()]
            for para in paras[1:-1]:                      # not the greeting, not the signature
                for s in re.split(r"(?<=[.?!:])\s+", para):
                    low = s.strip().lower()
                    words = re.findall(r"[^\W_]+(?:[+'][^\W_]*)?\+?", low)
                    if len(words) >= 6 and not low.startswith(MANDATED_STEMS):
                        stems[(group_of(p, gmap), " ".join(words[:5]))].add(p["person_id"])
    for (g, st), who in stems.items():
        if len(who) >= 3:
            soft.append(("sentence opening repeated", f"{g} ×{len(who)}",
                         f"«{st}…»: " + ", ".join(sorted(who)[:4])))
    # Per-company shapes, 2026-10-23 (us-mens-health-weight, QC 14/20, Vadim «апрув всього»):
    # 9 pairs of colleagues shared their M1's first three words (the card allows none), ~21
    # of 31 Gameday M1s carried one product-sentence skeleton behind different openings, and
    # M2 value lines and easy outs fell into shared shapes. The five-word check above needs
    # three people and the same five words; these key on the start of one part of the message.
    product_rx = re.compile(r"(?i)fitxpress|80\+|two photos|front and side|3d model|\bsdks?\b|"
                            r"\bapi\b|body composition")
    subject_rx = re.compile(r"(?i)^(fitxpress|it|the scan|a scan|each scan|the capture|our capture)\b")

    def lead(s: str, k: int) -> str:
        return " ".join(re.findall(r"[^\W_]+(?:[+'][^\W_]*)?\+?", s.lower())[:k])

    shapes: dict[tuple[str, str, str], set[str]] = defaultdict(set)
    for p in people:
        pid, g = p["person_id"], group_of(p, gmap)
        for n in (1, 2):
            b = bodies.get((pid, n))
            if not b:
                continue
            tail = b.split(link, 1)[1] if (n == 2 and link and link in b) else ""
            paras = [x.strip() for x in b.split("\n\n") if x.strip()][1:]
            text = re.sub(r"https?://\S+", " ", " ".join(x for x in paras if x != owner))
            sents = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]
            if n == 1 and sents:
                shapes[(g, "M1 opener shared (first three words)", lead(sents[0], 3))].add(pid)
                for s in sents[1:]:
                    low = s.lower()
                    if product_rx.search(s) and not s.endswith("?") \
                            and not low.startswith(MANDATED_STEMS) and SPEED_PHRASE not in low:
                        shapes[(g, "M1 product sentence shared", lead(subject_rx.sub("X", s), 6))].add(pid)
            if n == 2:
                free = [s for s in sents if not s.lower().startswith(MANDATED_STEMS)
                        and not any(v in s.lower() for v in verbatim)]
                if free:
                    shapes[(g, "M2 value-line opening shared", lead(free[0], 3))].add(pid)
                easy = " ".join(x.strip() for x in tail.strip().splitlines()
                                if x.strip() and x.strip() != owner)
                if easy:
                    shapes[(g, "M2 easy out shared", lead(easy, 3))].add(pid)
    need = {"M2 value-line opening shared": 3}
    for (g, code, key), who in sorted(shapes.items()):
        if key and len(who) >= need.get(code, 2):
            soft.append((code, f"{g} ×{len(who)}", f"«{key}…»: " + ", ".join(sorted(who)[:4])))
    # One line per run of card wording, longest-held first; overlapping windows of one phrase
    # (the same people, or four words in common) collapse into the first, so the note names
    # the phrase once.
    shown: list[tuple[str, set[str]]] = []
    for g, who in sorted(copied.items(), key=lambda x: (-len(x[1]), x[0])):
        if len(who) < max(3, len(people) // 40):
            break
        w = g.split()
        if any(who == sw or " ".join(w[:4]) in sg or " ".join(w[1:]) in sg for sg, sw in shown):
            continue
        shown.append((g, who))
        soft.append(("card wording as copy", f"campaign ×{len(who)}",
                     f"«{g}…»: " + ", ".join(sorted(who)[:4])))
    # The card's question targets kept as the question, 2026-11-02 (eu-insurance-underwriting):
    # QC found ~40 M1 questions built from a lane's "Question targets" with its noun phrases
    # intact ("At which band edges would a gap … change a build rating?" ×9), and the same
    # question at several companies with only the name swapped. Word order varies, so the test
    # is coverage: most of a target's content words inside one question.
    targets = question_targets(hyp_text)
    asked: dict[str, set[str]] = defaultdict(set)
    same_q: dict[str, set[str]] = defaultdict(set)
    for p in people:
        pid = p["person_id"]
        b = bodies.get((pid, 1), "")
        mask = set(CARD_WORDS.findall(group_of(p, gmap).lower()))
        for q in (x.strip() for x in re.split(r"(?<=[.?!])\s+|\n+", b)):
            if not q.endswith("?"):
                continue
            words = set(CARD_WORDS.findall(q.lower()))
            for t, tw in targets:
                if len(tw & words) >= max(4, round(0.75 * len(tw))):
                    asked[t].add(pid)
            key = " ".join(w for w in CARD_WORDS.findall(q.lower()) if w not in mask)
            if len(key.split()) >= 5:
                same_q[key].add(pid)
    for t, who in sorted(asked.items(), key=lambda x: -len(x[1])):
        if len(who) >= 2:
            soft.append(("card question target as the question", f"campaign ×{len(who)}",
                         f"«{clip(t, 60)}»: " + ", ".join(sorted(who)[:4])))
    for q, who in sorted(same_q.items(), key=lambda x: -len(x[1])):
        if len(who) >= 2:
            soft.append(("M1 question repeated", f"campaign ×{len(who)}",
                         f"«{clip(q, 60)}»: " + ", ".join(sorted(who)[:4])))
    for (pid, n), b in bodies.items():
        if n == 2 and re.search(r"96-97%", first_sentence(b)):
            soft.append(("M2 opens with accuracy", f"{pid} M2", "lead with the outcome; the figure comes after"))
    for (pid, n), b in bodies.items():
        if re.search(r"\b45\s*sec|\bin seconds\b|\bseconds\b", b, re.I) and SPEED_PHRASE not in b:
            soft.append(("speed wording", f"{pid} M{n}", f"use «{SPEED_PHRASE}» verbatim"))

    report = {"campaign": cdir.name, "checked": len(people), "source": src, "batch": batch,
              "generated": dt.datetime.now().isoformat(timespec="seconds"),
              "hard": [list(x) for x in hard], "soft": [list(x) for x in soft]}
    mdir.mkdir(exist_ok=True)
    (mdir / ("_check.json" if not batch else f"_check-{batch}.json")).write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

    def digest(items, mark, limit):
        by = defaultdict(list)
        for code, who, detail in items:
            by[code].append(f"{who}: {detail}")
        out = []
        for code, lst in sorted(by.items(), key=lambda kv: -len(kv[1])):
            out.append(f"  {mark} {code} ×{len(lst)}")
            out += [f"      {x}" for x in lst[:limit]]
            if len(lst) > limit:
                out.append(f"      … {len(lst) - limit} more in the report file")
        return out

    avg = lambda xs: sum(xs) // len(xs) if xs else 0
    print(f"→ checked {len(people)} people" + (f" (batch {batch})" if batch else "")
          + f" · M1 avg {avg(lens[1])}, max {max(lens[1], default=0)}"
          f" · M2 avg {avg(lens[2])}, max {max(lens[2], default=0)}"
          + ("" if det else " · ⚠ detector not found, skipped"))
    lines = digest(hard, "✗", 6) + digest(soft, "⚠", 3)
    text = "\n".join(lines)
    if text:
        print(text if len(text) < 2400 else text[:2400] + "\n  … (rest in the report file)")
    print("-" * 66)
    if hard:
        print(f"✗ {len(hard)} hard failure(s) in "
              f"{len({w.split()[0] for _, w, _ in hard})} people. Fix them and run again.",
              file=sys.stderr)
        return 1
    print(f"✓ messages pass the gate: {len(people)} people, {len(bodies)} messages"
          + (f", {len(soft)} soft note(s) for Vadim" if soft else ""))
    return 0


def cmd_check_messages(args) -> int:
    return run_check(cdir_of(args.campaign), batch=args.batch)


# ================================================================== qc-prompt

QC_AGENT = {"hypothesis": "hypothesis-generator", "validate": "icp-validator",
            "messages": "message-sequencer"}


def cmd_qc_prompt(args) -> int:
    """The prompt for `quality-controller` (opus) after a stage.

    Auto-QC stays on the opus controller for outbound: Vadim's decision, 2026-09-28. What
    this command fixes is what the controller reads. It judges an artifact against what
    the agent was GIVEN, and since the same date that is a card and a compact list, not
    the hypothesis and the raw export. Pointed at the old inputs it would mark the agent
    down for not using material it never saw, and read 800 KB to do it.
    """
    cdir = cdir_of(args.campaign)
    base = rel(cdir)
    stage = args.stage
    if stage == "hypothesis":
        artifact = [f"{base}/hypothesis.md"]
        inputs = ["brand-assets/product-info/icp-detail.md (the segment the hypothesis names)",
                  "brand-assets/product-info/proof-points.md"]
        kind = "hypothesis"
    elif stage == "validate":
        need = [cdir / "icp-validation-summary.md", cdir / "people-validated.csv"]
        if not all(p.exists() for p in need):
            print("✗ step 4 has not finished: no icp-validation-summary.md / "
                  "people-validated.csv", file=sys.stderr)
            return 1
        dec = next((n for n in ("decisions.md", "decisions.txt", "decisions.csv")
                    if (cdir / n).exists()), None)
        artifact = [f"{base}/icp-validation-summary.md"] + ([f"{base}/{dec}"] if dec else [])
        inputs = [f"{base}/card-validate.md", f"{base}/people-compact.csv"]
        kind = "icp-validation"
    else:
        people, _ = expected_people(cdir)
        by: dict[str, list[dict]] = defaultdict(list)
        for p in people:
            if (cdir / "messages" / f"{p['person_id']}.md").exists():
                by[(p.get("recommended_message_angle") or "?").lower()].append(p)
        if not by:
            print("✗ step 5 has not finished: no message files", file=sys.stderr)
            return 1
        # One person per angle, the three largest angles, the best-ranked person in each:
        # deterministic, so a re-run judges the same three.
        angles = sorted(by, key=lambda a: (a == "referral", -len(by[a]), a))[:3]
        pick3 = [sorted(by[a], key=lambda p: (str(p.get("priority") or "9"), p["person_id"]))[0]
                 for a in angles]
        artifact = [f"{base}/messages/{p['person_id']}.md  ({p.get('recommended_message_angle')})"
                    for p in pick3]
        artifact.append(f"{base}/messages/_check.json  (the mechanical gate's findings)")
        artifact += [f"{base}/messages/{f.name}" for f in sorted((cdir / "messages").glob("_summary*.md"))]
        idx = cdir / "messages" / "_batches.json"
        batches = json.loads(idx.read_text()) if idx.exists() else {}
        prof = sorted({f"{base}/messages/_profiles-{b}.md" for b, ids in batches.items()
                       if any(p["person_id"] in ids for p in pick3)})
        inputs = [f"{base}/card-messages.md"] + prof
        kind = "messages"

    print(f"Use the quality-controller subagent to evaluate step «{stage}» of {cdir.name}.")
    print(f"Pass: agent_name={QC_AGENT[stage]}, track=outbound, artifact_type={kind}.\n")
    print("Artifact to score:")
    for a in artifact:
        print(f"  - {a}")
    print("\nWhat the agent was given (score against THIS, not against hypothesis.md or the\n"
          "raw export, which the agent does not read since 2026-09-28):")
    for i in inputs:
        print(f"  - {i}")
    print("\nLimits, signature, bans, detector and completeness are already checked by code:\n"
          "take them as fact and score the judgment, the fit to the persona and the copy.")
    print(f"\nReport: workspace/_quality/outbound/{today()}-{QC_AGENT[stage]}-"
          f"{re.sub(r'^\d{4}-\d{2}-\d{2}-', '', cdir.name)}.md")
    return 0


# ================================================================== build-import

IMPORT_COLS = ["first_name", "last_name", "linkedin_url", "company", "title", "email",
               "connection_note", "message_1", "message_2"]


def cmd_build_import(args) -> int:
    cdir = cdir_of(args.campaign)
    people, src = expected_people(cdir)
    if not people:
        print(f"✗ nobody to import ({src})", file=sys.stderr)
        return 2
    if run_check(cdir) != 0 and not args.force:
        print("✗ import not built: the messages do not pass the gate (above).", file=sys.stderr)
        return 1
    gmap = group_map(cdir)
    out_dir = Path(args.out_dir) if args.out_dir else cdir
    out_dir.mkdir(parents=True, exist_ok=True)
    files: dict[str, list[dict]] = defaultdict(list)
    seen = set()
    for p in people:
        pid = p["person_id"]
        if pid in seen:
            continue
        seen.add(pid)
        msgs = read_messages(cdir / "messages" / f"{pid}.md")
        row = {"first_name": p.get("first_name", ""), "last_name": p.get("last_name", ""),
               "linkedin_url": pick(p, "linkedin_url", "person_linkedin_url"),
               # The canonical group, not the export's raw cell: the registry records this
               # column, and a Level2 CPO on the UnitedHealth Group page must exclude Level2,
               # never UnitedHealth Group (2026-09-29).
               "company": group_of(p, gmap), "title": p.get("title", ""),
               "email": p.get("email_guess", ""), "connection_note": "",
               "message_1": msgs.get(1, ""), "message_2": msgs.get(2, "")}
        # One file, everyone at once. Vadim 2026-09-29: «хвиль робити не потрібно, давай
        # всіх в один файл» — per-wave CSVs were awkward to launch in closely.io. The
        # `wave` column may still be filled in older lists; it no longer splits anything.
        files["closelyhq-import.csv"].append(row)

    profile = profile_of(cdir)
    ref_rows, ref_outcome = referral_rows(
        cdir, profile, {norm_linkedin(r["linkedin_url"]) for r in files["closelyhq-import.csv"]})
    files["closelyhq-import.csv"] += ref_rows

    existing = [n for n in files if (out_dir / n).exists()]
    if existing and not args.overwrite:
        print(f"✗ {', '.join(existing)} already exist in {rel(out_dir)}. They may have been\n"
              "  imported into closely.io already. --overwrite replaces them.", file=sys.stderr)
        return 1

    rc = 0
    log = [f"# Closely.io import — {cdir.name}", "",
           f"Built {today()} by `outbound_pack.py build-import` from {src} "
           f"and `messages/`. {len(seen)} people, 0 skipped.", "",
           "Sequence: connection request with no note → Message 1 right after acceptance → "
           "Message 2 five days later.", "", "| File | People | When |", "|---|---:|---|"]
    for name in sorted(files):
        rows = files[name]
        write_csv(out_dir / name, rows, IMPORT_COLS)
        log.append(f"| `{name}` | {len(rows)} | now, everyone at once |")
        res = PIPE.cmd_check_import(SimpleNamespace(
            file=str((out_dir / name).resolve()), campaign=None, infile=None)) \
            if args.verbose else _quiet(PIPE.cmd_check_import, SimpleNamespace(
                file=str((out_dir / name).resolve()), campaign=None, infile=None))
        print(f"  {'✓' if res == 0 else '✗'} {name}: {len(rows)} rows, check-import exit {res}")
        rc = rc or res
    if ref_outcome:
        log += ["", "## Named referrals (drafts sheet → outbound-referrals.json)", ""]
        log += [f"- {k.split('|')[-1][:60]}: {v}" for k, v in ref_outcome.items()]
        print(f"  referrals: {sum(v.startswith('added') for v in ref_outcome.values())} added, "
              f"{sum(v.startswith('skipped') for v in ref_outcome.values())} skipped")
        if not args.out_dir:
            q = load_referrals()
            for k, v in ref_outcome.items():
                q[k].update({"status": v, "status_on": today()})
            save_referrals(q)
    log += ["", "## After the import", "", "```",
            f"scripts/outbound-registry.py record --campaign {cdir.name} --profile {profile}",
            "```", ""]
    if not args.out_dir:
        (cdir / "import-log.md").write_text("\n".join(log), encoding="utf-8")
    over = _print_distribution(cdir, people)
    if over and not args.allow_over_cap:
        print("✗ a group is over cap_per_group: files written, but do not import them until\n"
              "  Vadim raises the cap or the list is cut.", file=sys.stderr)
        return 1
    return rc


# ================================================================== referrals

# Vadim, 2026-10-30: «Гліб не може додати руками 1 людину через клоузлі і написати що хтось там
# рекомендував. він може тільки знайти лінкедин. інші кроки давай на тобі. ти автоматом додаш до
# наступної кампанії ці контакти з повідомленням». A lead who names a colleague gets a row in
# the drafts sheet (outbound-responses-daily.py), Hlib fills the colleague's LinkedIn there, the
# morning sync moves the row into this queue, and the next build-import of a campaign from the
# same profile appends the person with the two messages written for them (response-classifier:
# followup_draft, followup_draft_2). The queue lives outside the public repo, like the other
# ~/.hermes state, and the morning sync writes the outcome back to the sheet.
REFERRALS = Path(os.environ.get("OUTBOUND_REFERRALS")
                 or Path.home() / ".hermes" / "outbound-referrals.json")
PLACEHOLDER = re.compile(r"\{[^{}]*\}|\[(?:CHECK|VADIM)\b[^\]]*\]")


def load_referrals() -> dict:
    try:
        return json.loads(REFERRALS.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save_referrals(q: dict) -> None:
    REFERRALS.parent.mkdir(parents=True, exist_ok=True)
    REFERRALS.write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")


def contacted_by(url: str) -> str:
    """The profile whose registry already holds this person, or ''."""
    from urllib.parse import unquote
    u = unquote(norm_linkedin(url))
    for prof in REG.PROFILES:
        reg = REG.load_json(REG.profile_registry_path(prof), REG.blank_profile_registry(prof))
        if u in {unquote(x) for x in reg.get("excluded_people_urls", [])}:
            return prof
    return ""


def person_name(text: str) -> tuple[str, str]:
    """(first, last) when «Кого назвали» starts with a person's name, else ('', '').
    «Head of Product (name not given), orienteme» and «team: product team» are not names."""
    head = re.sub(r"^team:\s*", "", text or "").split(",")[0].strip()
    parts = head.split()
    if (text or "").lower().startswith("team:") or not 1 <= len(parts) <= 4 \
            or any(ch.isdigit() or ch in "()@/:" for ch in head) \
            or not all(w[0].isupper() for w in parts):
        return "", ""
    return parts[0], " ".join(parts[1:])


def referral_messages(r: dict) -> dict[int, str]:
    first = (r.get("first_name") or "").strip()
    return {i: re.sub(r"\{\s*first[ _]name\s*\}", first, (r.get(f"message_{i}") or "").strip(),
                      flags=re.I) for i in (1, 2)}


def referral_problem(r: dict) -> str:
    """Why a queued referral cannot go into an import as it stands, in the sheet's language."""
    profile = r.get("profile", "")
    msgs = referral_messages(r)
    if "linkedin.com/in/" not in (r.get("linkedin_url") or ""):
        return "немає посилання на профіль LinkedIn"
    if not (r.get("first_name") or "").strip():
        return "немає імені: впишіть ім'я і прізвище на початку «Кого назвали»"
    if not msgs[1] or not msgs[2]:
        return "порожнє повідомлення 1 або 2"
    if any(PLACEHOLDER.search(m) for m in msgs.values()):
        return "у повідомленні лишилась позначка [CHECK: …] або {…}: приберіть її"
    for i in (1, 2):
        if len(msgs[i]) > CAPS[i]:
            return f"повідомлення {i} довше за {CAPS[i]} знаків"
    if any("—" in m or "–" in m for m in msgs.values()):
        return "тире в повідомленні"
    if any(m.rstrip().splitlines()[-1].strip() != OWNER.get(profile, "?") for m in msgs.values()):
        return f"підпис не «{OWNER.get(profile, '?')}»"
    return ""


def referral_rows(cdir: Path, profile: str, taken: set[str]) -> tuple[list[dict], dict]:
    """Import rows for this profile's queued referrals, plus {key: outcome} to record."""
    rows, outcome = [], {}
    for key, r in load_referrals().items():
        if r.get("profile") != profile or r.get("status", "") not in ("queued", f"added:{cdir.name}"):
            continue                                  # another profile, added elsewhere, or skipped
        url = norm_linkedin(r.get("linkedin_url", ""))
        why = referral_problem(r)
        if not why and url in taken:
            why = "вже є у списку цієї кампанії"
        if not why and r.get("status") == "queued" and (prof := contacted_by(url)):
            why = f"цій людині вже писали з акаунта {prof}"
        if why:
            outcome[key] = f"skipped:{why}"
            continue
        msgs = referral_messages(r)
        rows.append({"first_name": r["first_name"].strip(), "last_name": (r.get("last_name") or "").strip(),
                     "linkedin_url": url, "company": r.get("company", ""), "title": r.get("title", ""),
                     "email": "", "connection_note": "", "message_1": msgs[1], "message_2": msgs[2]})
        outcome[key] = f"added:{cdir.name}"
        taken.add(url)
    return rows, outcome


def _quiet(fn, ns) -> int:
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        rc = fn(ns)
    if rc != 0:
        print(buf.getvalue()[-1500:])
    return rc


# ================================================================== main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="outbound_pack.py",
        description="Compact inputs and mechanical gates for outbound steps 2-6.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def camp(p, required=True):
        p.add_argument("--campaign", required=required)
        return p

    n = camp(sub.add_parser("next", help="where a campaign stands and the next command"), False)
    n.add_argument("--find", help='words from a request, e.g. "лена еракуліс"')
    n.set_defaults(func=cmd_next)

    camp(sub.add_parser("sales-nav-query",
                        help="the title filter for Sales Navigator")).set_defaults(
        func=cmd_sales_nav_query)
    cp = camp(sub.add_parser("compact", help="step 4 input: one short row per person"))
    cp.add_argument("--only-undecided", action="store_true",
                    help="top-up: only people without a decision yet")
    cp.set_defaults(func=cmd_compact)

    pf = camp(sub.add_parser("prefilter", help="step 4: clear FAILs before the validator"))
    pf.add_argument("--dry-run", action="store_true")
    pf.set_defaults(func=cmd_prefilter)

    fc = camp(sub.add_parser("facts", help="step 5 prerequisite: account facts to research"))
    fc.add_argument("--min", type=int, help="people to send per company (default 1; 3 for flow: signal)")
    fc.add_argument("--with-review", action="store_true", help="also WEAK (REVIEW) people: settle company fit before the checkpoint")
    fc.add_argument("--except-angle", help="skip REVIEW people on these angles, e.g. pharma-trials")
    fc.set_defaults(func=cmd_facts)

    cl = camp(sub.add_parser("companies-from-list",
                             help="signal flow: companies.csv from the raw export"))
    cl.add_argument("--overwrite", action="store_true")
    cl.set_defaults(func=cmd_companies_from_list)

    c = camp(sub.add_parser("card", help="the campaign's rules for one stage"))
    c.add_argument("--for", dest="stage", choices=("validate", "messages"), required=True)
    c.add_argument("--check", action="store_true", help="exit 1 if the card is stale")
    c.set_defaults(func=cmd_card)

    a = camp(sub.add_parser("apply-decisions", help="decisions.csv -> people-validated.csv"))
    a.add_argument("--in", dest="infile")
    a.set_defaults(func=cmd_apply_decisions)

    camp(sub.add_parser("skipped", help="who was left out, by function")).set_defaults(
        func=cmd_skipped)

    p = camp(sub.add_parser("promote", help="add named people to SEND, no agent round"))
    p.add_argument("--names", help='"Name A; Name B" or person_ids')
    p.add_argument("--file", help="CSV: name|person_id, angle, wave, priority, pool")
    p.add_argument("--angle")
    p.add_argument("--wave", default="")
    p.add_argument("--priority", default="")
    p.add_argument("--pool", default="")
    p.add_argument("--release-note", dest="release_note", default="")
    p.add_argument("--force", action="store_true", help="accept flagged profiles")
    p.add_argument("--allow-over-cap", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(func=cmd_promote)

    pr = camp(sub.add_parser("profiles", help="step 5 input: batch plan + profile cards"))
    pr.add_argument("--max", type=int, default=35, help="people per batch (default 35)")
    pr.add_argument("--bio", type=int, default=320, help="bio characters kept (default 320)")
    pr.add_argument("--only-missing", action="store_true",
                    help="widened list: a batch only for people without messages/<pid>.md")
    pr.set_defaults(func=cmd_profiles)

    s = camp(sub.add_parser("split-messages", help="batch file -> per-person files + gate"))
    s.add_argument("--in", dest="infile", required=True)
    s.set_defaults(func=cmd_split_messages)

    k = camp(sub.add_parser("check-messages", help="the mechanical gate on messages"))
    k.add_argument("--batch")
    k.set_defaults(func=cmd_check_messages)

    q = camp(sub.add_parser("qc-prompt", help="the prompt for quality-controller after a stage"))
    q.add_argument("--stage", choices=("hypothesis", "validate", "messages"), required=True)
    q.set_defaults(func=cmd_qc_prompt)

    b = camp(sub.add_parser("build-import", help="one closely.io CSV + check-import"))
    b.add_argument("--overwrite", action="store_true")
    b.add_argument("--force", action="store_true", help="build even if the gate fails")
    b.add_argument("--allow-over-cap", action="store_true")
    b.add_argument("--out-dir", help="write the CSVs elsewhere (for a comparison)")
    b.add_argument("--verbose", action="store_true")
    b.set_defaults(func=cmd_build_import)

    args = ap.parse_args(argv)
    # One stream, so a verdict never prints above the findings it sums up: the caller is
    # usually an agent reading both.
    sys.stdout.flush()
    sys.stderr = sys.stdout
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
