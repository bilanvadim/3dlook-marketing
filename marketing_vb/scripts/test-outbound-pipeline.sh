#!/usr/bin/env bash
# test-outbound-pipeline.sh — regression suite for the 2026-09-02 outbound hardening.
#
# WHY THIS FILE EXISTS
# Same argument as test-pipeline-changes.sh: a check worth running is one a script runs.
# The outbound changes are gates, and a gate whose exit code nobody re-verifies is a gate
# that will quietly start passing everything.
#
# WHAT IT COVERS
#   search-health.py     blind backend, unreachable backend, healthy backend
#   web-verify.py        verified-live vs blocked classification
#   outbound-pipeline.py hypothesis-gate (approved / draft / scope-drift / prose-edit)
#                        validate-companies (aligned / drifted / routing / scope lock)
#                        extract-people (dry-run, clobber guard)
#                        check-import (identity, legacy schema, copy caps, em dash)
#                        check-responses (missing / good / wrong-ids / wrong-schema)
#                        fix-validated
#   existing tooling     agent copies, linkedin briefs, registry status still work
#
# TWO THINGS ARE DELIBERATELY STUBBED, NOT LIVE
#   1. The healthy search backend. The real SearXNG flips into blindness roughly hourly —
#      it went blind 03:50, recovered 17:04, was suspended again by 19:00 on 2026-09-02
#      under a dozen probes. Asserting "the backend is up" makes the suite fail for a
#      reason that is not a regression, so the healthy path runs against a local stub.
#   2. Campaign fixtures. Temp campaigns are created and removed, so no live campaign's
#      files are touched. A test run on 2026-09-02 overwrote a shipped campaign's
#      people-raw.csv; never again from here.
#
# USAGE
#     scripts/test-outbound-pipeline.sh
#
# Exit 0 only if every check passes.

set -uo pipefail
cd "$(dirname "$0")/.." || exit 2

S=scripts
CAMP=workspace/outbound/campaigns
UK=$CAMP/2026-09-01-uk-erakulis-similar
AU=$CAMP/2026-07-16-au-telehealth
US=$CAMP/2026-08-07-us-digital-fitness
TMP_CAMPAIGNS=()
# build-import appends queued named referrals (outbound_pack.REFERRALS). Never the real queue:
# a test campaign would «add» real people and mark them as sent.
export OUTBOUND_REFERRALS=$(mktemp -t outbound-referrals-test.XXXXXX.json)

pass=0; fail=0

cleanup() {
  for c in "${TMP_CAMPAIGNS[@]:-}"; do
    [ -n "$c" ] && [ -d "$CAMP/$c" ] && python3 -c "
import shutil, sys; shutil.rmtree('$CAMP/$c', ignore_errors=True)"
  done
  [ -n "${STUB_PID:-}" ] && kill "$STUB_PID" 2>/dev/null
  rm -f "${OUTBOUND_REFERRALS:-}"
  return 0
}
trap cleanup EXIT

check() {  # check <description> <expected-exit> <command...>
  local desc="$1" want="$2"; shift 2
  "$@" >/dev/null 2>&1
  local got=$?
  if [ "$got" = "$want" ]; then
    printf '  ✓ %s\n' "$desc"; pass=$((pass+1))
  else
    printf '  ✗ %s — exit %s, expected %s\n' "$desc" "$got" "$want"; fail=$((fail+1))
  fi
}

grep_check() {  # grep_check <description> <pattern> <command...>
  # Output is captured BEFORE grepping, on purpose. Piping straight into grep under
  # `set -o pipefail` returns the LEFT command's status, and half the commands here
  # legitimately exit 1 (that is what they are being tested for) — so a matched pattern
  # still reported a failure. Two checks failed that way on the first run.
  local desc="$1" pat="$2"; shift 2
  local out
  out=$("$@" 2>&1)
  # A here-string, not `printf | grep -q`: on a large output grep -q exits at the first
  # match while printf is still writing, printf dies of SIGPIPE, and pipefail turns a
  # match into a failure (a 2026-10-07 card check failed that way, at random).
  if grep -qE "$pat" <<<"$out"; then
    printf '  ✓ %s\n' "$desc"; pass=$((pass+1))
  else
    printf '  ✗ %s — output did not match /%s/\n' "$desc" "$pat"; fail=$((fail+1))
  fi
}

mutate() {  # mutate <description> <file> <python-regex> <replacement>
  # A fixture edit that matches nothing is not a no-op, it is a vacuous pass: the check
  # after it asserts against an unchanged file. "unapproved status -> 1" passed that way
  # once the copied hypothesis stopped carrying a `- **Status:** approved` bullet: its
  # str.replace changed nothing, and the exit 1 it asserted came from the sub-segment edit
  # one step earlier. So a miss is counted as a failure here.
  if python3 - "$2" "$3" "$4" <<'PY'
import pathlib, re, sys
p, pat, rep = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
text = p.read_text(encoding="utf-8")
new, n = re.subn(pat, rep, text, count=1, flags=re.M)
if not n:
    sys.exit(1)
p.write_text(new, encoding="utf-8")
PY
  then
    return 0
  fi
  printf '  ✗ fixture edit matched nothing: %s\n' "$1"; fail=$((fail+1))
  return 1
}

echo "== search-health =="
check "unreachable backend -> 1" 1 python3 $S/search-health.py --url http://127.0.0.1:9999
check "unreachable + --wait gives up -> 1" 1 python3 $S/search-health.py --url http://127.0.0.1:9999 --wait 1

# healthy path against a stub, for the reason in the header
python3 - <<'PY' &
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"query": "x",
                           "results": [{"url": "https://e.com", "title": "t"}] * 7,
                           "unresponsive_engines": []}).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a): pass
try:
    HTTPServer(("127.0.0.1", 8897), H).serve_forever()
except OSError:
    sys.exit(0)
PY
STUB_PID=$!
python3 - <<'PY'
import time, urllib.request
for _ in range(50):
    try:
        urllib.request.urlopen("http://127.0.0.1:8897/search?q=x&format=json", timeout=1).read()
        break
    except Exception:
        time.sleep(0.1)
PY
check "healthy backend (stub) -> 0" 0 python3 $S/search-health.py --url http://127.0.0.1:8897
grep_check "names suspended engines" "Suspended|BLIND|healthy" python3 $S/search-health.py --url http://127.0.0.1:8897

echo "== web-verify =="
check "reachable site -> 0" 0 python3 $S/web-verify.py verify --url https://www.numan.com/
grep_check "extracts a legal registration" "evidence_registered_office +Registered office" \
  python3 $S/web-verify.py verify --url https://www.numan.com/
grep_check "no 'Wales' from the England-and-Wales footer" "evidence_geo +England; London$" \
  python3 $S/web-verify.py verify --url https://www.numan.com/

echo "== hypothesis-gate =="
T=_test-gate; TMP_CAMPAIGNS+=("$T"); mkdir -p "$CAMP/$T"
cp "$UK/hypothesis.md" "$CAMP/$T/hypothesis.md"
check "approved, unstamped -> 0" 0 python3 $S/outbound-pipeline.py hypothesis-gate --campaign $T
check "stamp -> 0" 0 python3 $S/outbound-pipeline.py hypothesis-gate --campaign $T --stamp
check "unchanged after stamp -> 0" 0 python3 $S/outbound-pipeline.py hypothesis-gate --campaign $T
mutate "prose edit" "$CAMP/$T/hypothesis.md" '^## Why plausible$' '## Why plausible\n\n(typo fix.)'
check "prose edit does NOT invalidate -> 0" 0 python3 $S/outbound-pipeline.py hypothesis-gate --campaign $T
mutate "sub-segment edit" "$CAMP/$T/hypothesis.md" '^## Sub-segment$' '## Sub-segment\n\nPlus fitness and nutrition apps, any HQ.'
check "sub-segment change DOES invalidate -> 1" 1 python3 $S/outbound-pipeline.py hypothesis-gate --campaign $T
# status lives in frontmatter or in a `- **Status:**` bullet; both shapes exist on disk
mutate "status edit" "$CAMP/$T/hypothesis.md" '(?i)^(status:\s*|[-*]\s*\*\*status:?\*\*:?\s*)approved' '\g<1>draft'
check "unapproved status -> 1" 1 python3 $S/outbound-pipeline.py hypothesis-gate --campaign $T
# the scope is already broken by the edit above, so the exit code alone cannot say why
grep_check "unapproved status is named as the cause" "status is draft" \
  python3 $S/outbound-pipeline.py hypothesis-gate --campaign $T
# 2026-10-30: a hypothesis created after the pooled analysis must cite learnings.md
L=_test-learnings; TMP_CAMPAIGNS+=("$L"); mkdir -p "$CAMP/$L"
printf -- '---\nstatus: approved\ncreated: 2026-11-02\n---\n\n## Vertical\nX.\n' > "$CAMP/$L/hypothesis.md"
check "new hypothesis without learnings -> 1" 1 python3 $S/outbound-pipeline.py hypothesis-gate --campaign $L
grep_check "names what is missing" "missing .learnings: <version>. in the frontmatter and a .## Learnings applied. section" \
  python3 $S/outbound-pipeline.py hypothesis-gate --campaign $L
printf -- '---\nstatus: approved\ncreated: 2026-11-02\nlearnings: 2026-10-30\n---\n\n## Vertical\nX.\n\n## Learnings applied\n- HYP-2\n' > "$CAMP/$L/hypothesis.md"
check "new hypothesis citing learnings -> 0" 0 python3 $S/outbound-pipeline.py hypothesis-gate --campaign $L
check "learnings.md passes its own gate" 0 python3 $S/outbound-learnings.py check

echo "== validate-companies =="
# Inline fixtures in a temp campaign. These checks used to read the live UK campaign
# (`--in companies-glp1-telehealth-verified.csv`), and all four went red with exit 2 "no
# companies CSV" the day that campaign archived both lists into _superseded-2026-09-12/.
# Same rule as check-responses below: a test must not depend on where real work keeps its
# files. The CSVs keep the two shapes that mattered: a verified list with no fit column at
# all, and the blind-search list with US rows on a UK profile and a row nobody checked.
V=_test-validate; TMP_CAMPAIGNS+=("$V"); mkdir -p "$CAMP/$V"
cat > "$CAMP/$V/hypothesis.md" <<'EOF'
---
status: approved
---

## Vertical
UK consumer subscription apps.

## Sub-segment
UK-HQ apps with a paid tier.

## Anti-cases
Gym chains.
EOF
python3 $S/outbound-pipeline.py hypothesis-gate --campaign $V --stamp >/dev/null 2>&1 \
  || { printf '  ✗ could not stamp the validate-companies fixture\n'; fail=$((fail+1)); }
cat > "$CAMP/$V/aligned.csv" <<'EOF'
company_name,website,hq_country,notes,verification,source_url
Numan,https://www.numan.com/,England,,verified-live,https://www.numan.com/
Second Nature,https://www.secondnature.io/,England,,verified-live,https://www.secondnature.io/
Voy,https://joinvoy.com/,England,,blocked:js-challenge,
EOF
cat > "$CAMP/$V/drifted.csv" <<'EOF'
#,company_name,website,hq_country,icp_fit,verification,source_url
1,Lose It!,https://www.loseit.com/,USA,Exclude,verified-live,https://www.loseit.com/
2,MyFitnessPal,https://www.myfitnesspal.com/,USA,Exclude,verified-live,https://www.myfitnesspal.com/
3,Ritual,https://ritual.com/,USA,Exclude,verified-live,https://ritual.com/
4,Care/of,https://takecareof.com/,USA,Exclude,dead:dns-failure,https://takecareof.com/
5,Noom UK,https://www.noom.com/,USA,Exclude,blocked:no-title-js-shell,https://www.noom.com/
6,WeightWatchers UK,https://www.weightwatchers.com/uk/,USA,Exclude,verified-live,https://www.weightwatchers.com/uk
7,Anytime Fitness UK,https://www.anytimefitness.co.uk/,USA,Low,blocked:no-title-js-shell,https://www.anytimefitness.com/en-gb
8,Snap Fitness UK,https://www.snapfitness.co.uk/,USA,Low,verified-live,https://www.snapfitness.com/uk
9,Lifesum,https://lifesum.com/,Sweden,Exclude,blocked:no-title-js-shell,https://lifesum.com/
10,EasyGym,https://www.easygym.co.uk/,England,Low,verified-live,https://www.easygym.co.uk/
11,Advanced Appetite,,Unknown,Exclude,unverified-no-website,
EOF
VC="python3 $S/outbound-pipeline.py validate-companies --campaign $V --profile katerina"
check "hypothesis-aligned + verified -> 0" 0 $VC --in aligned.csv
check "drifted list -> 1" 1 $VC --in drifted.csv
grep_check "routes non-UK rows to their owner" "nick +8" $VC --in drifted.csv
grep_check "names a missing fit column" "NO FIT COLUMN" $VC --in aligned.csv
# the lock is enforced INSIDE validate-companies, not only by hypothesis-gate
if mutate "validate fixture sub-segment edit" "$CAMP/$V/hypothesis.md" '^## Sub-segment$' '## Sub-segment\n\nPlus fitness apps, any HQ.'; then
  check "scope change after stamp blocks the list -> 1" 1 $VC --in aligned.csv
  grep_check "names the scope change" "hypothesis scope changed after this list was built" $VC --in aligned.csv
fi

# `geo: any` (Vadim 2026-12-07, CES 2027 invitations from Katerina to every country): the
# same US and Korean rows that the UK profile routes out stay in, and the run says why.
G=_test-geo-any; TMP_CAMPAIGNS+=("$G"); mkdir -p "$CAMP/$G"
printf -- '---\nstatus: approved\ngeo: any\n---\n\n## Vertical\nCES exhibitors.\n\n## Sub-segment\nAny HQ.\n\n## Anti-cases\nNone.\n' > "$CAMP/$G/hypothesis.md"
python3 $S/outbound-pipeline.py hypothesis-gate --campaign $G --stamp >/dev/null 2>&1 \
  || { printf '  ✗ could not stamp the geo-any fixture\n'; fail=$((fail+1)); }
cat > "$CAMP/$G/world.csv" <<'EOF2'
company_name,website,hq_country,icp_fit,verification,source_url
OneStep,https://www.onestep.co/,United States,High,verified-live,https://www.onestep.co/
LightWeight,https://www.lightweight.kr/,South Korea,High,verified-live,https://www.lightweight.kr/
Qalzy,https://qalzy.com/,United Kingdom,High,verified-live,https://qalzy.com/
EOF2
GV="python3 $S/outbound-pipeline.py validate-companies --campaign $G --profile katerina"
check "geo: any keeps US + Korea on katerina -> 0" 0 $GV --in world.csv
grep_check "geo: any is announced" "geo: any" $GV --in world.csv
grep_check "geo: any routes nobody out" "routed out / dropped +0" $GV --in world.csv
cp "$CAMP/$G/world.csv" "$CAMP/$V/world.csv"
check "same rows without geo: any -> routed (1)" 1 $VC --in world.csv

# `calendar_link:` in the frontmatter names the campaign's own booking page (2026-12-07, CES
# booth slots on 3dlook.ai/meet-us/); without it Message 2 keeps the profile's calendar.
CL='import importlib.util as u, sys; s=u.spec_from_file_location("p","scripts/outbound_pack.py"); m=u.module_from_spec(s); s.loader.exec_module(m); print(m.calendar_link("katerina", {"calendar_link": sys.argv[1]} if len(sys.argv) > 1 else {}))'
grep_check "calendar_link: the campaign's booking page wins" "^https://3dlook.ai/meet-us/$" python3 -c "$CL" https://3dlook.ai/meet-us/
grep_check "calendar_link: without it, the profile's calendar" "meetings.hubspot.com/katerina-galich" python3 -c "$CL"

echo "== extract-people =="
check "dry-run writes nothing -> 0" 0 \
  python3 $S/outbound-pipeline.py extract-people --campaign 2026-08-07-us-digital-fitness --dry-run
check "refuses to clobber a shipped list -> 1" 1 \
  python3 $S/outbound-pipeline.py extract-people --campaign 2026-08-07-us-digital-fitness
grep_check "slug+alias join keeps >500 of 643" "people kept +5[0-9][0-9]" \
  python3 $S/outbound-pipeline.py extract-people --campaign 2026-08-07-us-digital-fitness --dry-run
grep_check "prints the unmatched companies" "people dropped: their company is not in the shortlist" \
  python3 $S/outbound-pipeline.py extract-people --campaign 2026-08-07-us-digital-fitness --dry-run

echo "== check-import =="
check "AU: blank identity + legacy 4-step -> 1" 1 \
  python3 $S/outbound-pipeline.py check-import --campaign 2026-07-16-au-telehealth
grep_check "AU: reports 253/253 blank" "first_name. is blank in 253/253" \
  python3 $S/outbound-pipeline.py check-import --campaign 2026-07-16-au-telehealth
check "US batch1 (124 sent) -> 0" 0 \
  python3 $S/outbound-pipeline.py check-import --file $US/closelyhq-import-batch1.csv
check "EU (307 sent) -> 0" 0 \
  python3 $S/outbound-pipeline.py check-import --file $CAMP/2026-07-21-eu-telehealth-weightloss/closelyhq-import.csv
check "Israel: 25/215 missing URL -> 1" 1 \
  python3 $S/outbound-pipeline.py check-import --file $CAMP/2026-07-23-israel-telehealth/closelyhq-import.csv
check "UK: one row over the 600-char cap -> 1" 1 \
  python3 $S/outbound-pipeline.py check-import --file $CAMP/2026-07-31-uk-telehealth-digital-health/closelyhq-import.csv
grep_check "header drift is a warning, not a failure" "header drift vs the documented schema" \
  python3 $S/outbound-pipeline.py check-import --file $US/closelyhq-import-batch1.csv

echo "== check-responses =="
# An empty temp campaign, not a live one: this check used to point at
# 2026-08-07-us-digital-fitness, and broke the moment that campaign legitimately got its
# responses-raw.csv. A test must not assert the absence of real work.
E=_test-noresp; TMP_CAMPAIGNS+=("$E"); mkdir -p "$CAMP/$E"
check "absent file -> 2" 2 python3 $S/outbound-pipeline.py check-responses --campaign $E
R=_test-resp; TMP_CAMPAIGNS+=("$R"); mkdir -p "$CAMP/$R"
cp "$AU/people-raw.csv" "$AU/people-validated.csv" "$CAMP/$R/"
python3 - <<PY
import csv, pathlib
t = pathlib.Path("$CAMP/$R")
ids = [r["person_id"] for r in csv.DictReader((t/"people-validated.csv").open(newline="", encoding="utf-8-sig"))][:10]
cols = ["person_id", "response_date", "response_text", "which_message_replied_to"]
def w(rows):
    with (t/"responses-raw.csv").open("w", newline="", encoding="utf-8") as f:
        c = csv.DictWriter(f, fieldnames=cols); c.writeheader(); c.writerows(rows)
w([{"person_id": i, "response_date": "2026-08-20", "response_text": "tell me more",
    "which_message_replied_to": "1"} for i in ids])
PY
check "valid export -> 0" 0 python3 $S/outbound-pipeline.py check-responses --campaign $R
python3 - <<PY
import csv, pathlib
t = pathlib.Path("$CAMP/$R")
cols = ["person_id", "response_date", "response_text", "which_message_replied_to"]
with (t/"responses-raw.csv").open("w", newline="", encoding="utf-8") as f:
    c = csv.DictWriter(f, fieldnames=cols); c.writeheader()
    c.writerows([{"person_id": f"deadbeef{n:04d}", "response_date": "2026-08-20",
                  "response_text": "no", "which_message_replied_to": "1"} for n in range(8)])
PY
check "another campaign's ids -> 1" 1 python3 $S/outbound-pipeline.py check-responses --campaign $R
python3 - <<PY
import csv, pathlib
t = pathlib.Path("$CAMP/$R")
with (t/"responses-raw.csv").open("w", newline="", encoding="utf-8") as f:
    c = csv.DictWriter(f, fieldnames=["Name", "Message", "Date"]); c.writeheader()
    c.writerow({"Name": "A B", "Message": "hi", "Date": "2026-08-20"})
PY
check "raw export with no join column -> 1" 1 python3 $S/outbound-pipeline.py check-responses --campaign $R

echo "== check-classified =="
check "well-formed step-8 output -> 0" 0 \
  python3 $S/outbound-pipeline.py check-classified --campaign 2026-08-07-us-digital-fitness
# the exact defect from the first live run: an unquoted comma shifts every later column
CL=_test-classified; TMP_CAMPAIGNS+=("$CL"); mkdir -p "$CAMP/$CL"
printf 'person_id,full_name,company,response_date,category,confidence,summary\n' > "$CAMP/$CL/responses-classified.csv"
printf 'p1,Assi C,Clalit Health Services (Innovation Center, South District),2026-05-16,question,low,asked what it is\n' >> "$CAMP/$CL/responses-classified.csv"
check "unquoted comma / column shift -> 1" 1 \
  python3 $S/outbound-pipeline.py check-classified --campaign $CL
grep_check "names the extra field as the cause" "one extra field" \
  python3 $S/outbound-pipeline.py check-classified --campaign $CL
printf 'person_id,full_name,company,response_date,category,confidence,summary\n' > "$CAMP/$CL/responses-classified.csv"
printf 'p1,Assi C,Clalit,2026-05-16,2026-05-16T11:41:01,low,x\n' >> "$CAMP/$CL/responses-classified.csv"
check "a timestamp in the category column -> 1" 1 \
  python3 $S/outbound-pipeline.py check-classified --campaign $CL

echo "== fix-validated =="
check "AU re-join -> 0" 0 python3 $S/outbound-pipeline.py fix-validated --campaign 2026-07-16-au-telehealth --overwrite
grep_check "restores all 439" "identity restored +439/439" \
  python3 $S/outbound-pipeline.py fix-validated --campaign 2026-07-16-au-telehealth --overwrite

echo "== remind =="
check "digest prints -> 0" 0 python3 $S/outbound-pipeline.py remind
grep_check "groups campaigns by the ASK" "export replies from closely.io into responses-raw.csv +\[[0-9]+\]" \
  python3 $S/outbound-pipeline.py remind

echo "== closely-pull (against a stub of their private API) =="
# No credentials are needed or used here. The stub answers the shapes read out of their
# web bundle, and forces the two failure modes that matter: one 401 (must refresh) and one
# 429 (must back off). CLOSELY_BASE_URL points the client at it; HOME is faked so the real
# ~/.hermes/.env and token cache are never touched.
STUB_HOME=$(mktemp -d)
mkdir -p "$STUB_HOME/.hermes"
printf 'CLOSELY_EMAIL=test@example.com\nCLOSELY_PASSWORD=stub\n' > "$STUB_HOME/.hermes/.env"
chmod 600 "$STUB_HOME/.hermes/.env"
# The stub gets its OWN directory, not bare /tmp. A python script's own directory goes on
# sys.path[0], and this box has /tmp/bisect.py sitting there (sergiy_prod's, 2026-08-29),
# which SHADOWS the stdlib bisect module — so a stub run from /tmp dies inside `import
# random` with a PermissionError from someone else's debug script. Cost 8 failing checks
# on the first run.
STUB_DIR=$(mktemp -d)
STUB_PY="$STUB_DIR/closely_stub.py"
cat > "$STUB_PY" <<'STUBEOF'
import json, re, threading, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
S = {"401": False, "429": False}
GOOD, STALE = "good-token", "stale-token"
CAMP = [{"id": 77, "name": "AU telehealth", "status": "active"}]
CONV = [
    {"conversation_id": "c-101", "last_message": "send pricing please",
     "last_message_date": "2026-08-22T14:03:00+03:00", "account_id": 1,
     "account_display_name": "bilanvadim@gmail.com", "archived": False, "unread_count": 1,
     "contact": {"contact_id": 101, "lid": "dani-rutman", "display_name": "Dani Rutman",
                 "job_title": "Head of Health", "email": None, "campaigns": CAMP}},
    {"conversation_id": "c-102", "last_message": "…", "account_id": 1,
     "account_display_name": "bilanvadim@gmail.com", "archived": False, "unread_count": 0,
     "contact": {"contact_id": 102, "lid": "sam-okoro", "display_name": "Sam Okoro",
                 "job_title": "VP Product", "email": None, "campaigns": CAMP}},
    # belongs to NO campaign: a stranger cold-pitching us. 216 of the real 270 look like
    # this, and none of them may reach responses-raw.csv.
    {"conversation_id": "c-103", "last_message": "let me write about you",
     "account_id": 1, "account_display_name": "katerina@3dlook.me", "unread_count": 2,
     "contact": {"contact_id": 103, "lid": "cold-pitcher", "display_name": "Koby Pitch",
                 "job_title": "Founder", "email": None, "campaigns": []}},
]
# drill rows: contact_id, names, lid as a FULL url (unlike the inbox's bare slug)
DRILL = {
    "77": [
        {"contact_id": 101, "first_name": "Dani", "last_name": "Rutman",
         "lid": "https://www.linkedin.com/in/dani-rutman/", "status": "finishedWithReply"},
        {"contact_id": 102, "first_name": "Sam", "last_name": "Okoro",
         "lid": "https://www.linkedin.com/in/sam-okoro/", "status": "finishedWithReply"},
    ],
    "88": [
        {"contact_id": 104, "first_name": "Batch2", "last_name": "Person",
         "lid": "https://www.linkedin.com/in/batch2-person/", "status": "finishedWithReply"},
    ],
}
MSG = {
    "c-101": [{"message_id": "m1", "message": "our opener", "sent_at": "2026-08-18T09:12:00+03:00", "is_incoming": False},
              {"message_id": "m2", "message": "our follow-up", "sent_at": "2026-08-21T09:12:00+03:00", "is_incoming": False},
              {"message_id": "m3", "message": "send pricing please", "sent_at": "2026-08-22T14:03:00+03:00", "is_incoming": True}],
    "c-102": [{"message_id": "m4", "message": "no direction field at all", "sent_at": "2026-08-23T10:00:00+03:00"}],
    "c-103": [{"message_id": "m5", "message": "cold pitch", "sent_at": "2026-08-24T10:00:00+03:00", "is_incoming": True}],
    # the pull addresses conversations by contact_id now
    "101": [{"message_id": "m1", "message": "our opener", "sent_at": "2026-08-18T09:12:00+03:00", "is_incoming": False},
            {"message_id": "m2", "message": "our follow-up", "sent_at": "2026-08-21T09:12:00+03:00", "is_incoming": False},
            {"message_id": "m3", "message": "send pricing please", "sent_at": "2026-08-22T14:03:00+03:00", "is_incoming": True}],
    "102": [{"message_id": "m4", "message": "no direction field at all", "sent_at": "2026-08-23T10:00:00+03:00"}],
    "104": [{"message_id": "m6", "message": "batch two reply", "sent_at": "2026-08-25T10:00:00+03:00", "is_incoming": True}],
}
class H(BaseHTTPRequestHandler):
    def _s(self, c, p):
        b = json.dumps(p).encode(); self.send_response(c)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        body = json.loads(self.rfile.read(n) or b"{}")
        m = re.match(r"^/v1/drill/campaigns/(\d+)/contacts$", self.path)
        if m:
            # the authoritative reply record the pull now reads (data.rows, camelCase
            # status). 103 is a second campaign so the multi-id path is covered.
            if self.headers.get("Authorization") != "Bearer " + GOOD:
                S["401"] = True; return self._s(401, {"error": "Unauthorized"})
            if body.get("statuses") != ["finishedWithReply"]:
                return self._s(400, {"error": "invalidStatus"})
            rows = DRILL.get(m.group(1), [])
            return self._s(200, {"success": True, "error": None,
                                 "data": {"total_count": len(rows), "rows": rows}})
        if self.path == "/v1/login/check":
            return self._s(200, {"token": STALE, "refresh_token": "rt"}) if body.get("email") \
                else self._s(400, {"error": "no creds"})
        if self.path == "/v1/login/refresh":
            return self._s(200, {"token": GOOD, "refresh_token": "rt"}) if body.get("refresh_token") == "rt" \
                else self._s(401, {"error": "bad rt"})
        return self._s(404, {})
    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        if self.headers.get("Authorization") != "Bearer " + GOOD:
            S["401"] = True; return self._s(401, {"error": "Unauthorized"})
        if u.path == "/v1/inbox/" and not S["429"]:
            S["429"] = True; return self._s(429, {"error": "Too Many Requests"})
        if u.path == "/v1/inbox/":
            if q.get("with_incoming") != ["1"]:
                return self._s(400, {"error": "with_incoming filter missing"})
            o = int(q.get("offset", ["0"])[0]); l = int(q.get("limit", ["15"])[0])
            sel = CONV
            if q.get("campaign_id"):
                want = q["campaign_id"][0]
                sel = [c for c in CONV
                       if any(str(x["id"]) == want for x in c["contact"]["campaigns"])]
            return self._s(200, {"success": True, "error": None,
                                 "data": {"conversations": sel[o:o + l],
                                          "total_count": len(sel)}})
        m = re.match(r"^/v1/inbox/([\w-]+)/messages$", u.path)
        if m:
            return self._s(200, {"success": True, "error": None,
                                 "data": {"conversation_id": m.group(1),
                                          "messages": MSG.get(m.group(1), []),
                                          "total_count": len(MSG.get(m.group(1), []))}})
        if u.path == "/v1/campaigns/":
            return self._s(200, {"success": True, "error": None, "data": {
                "campaigns": [{"campaign_id": 77, "name": "AU telehealth", "status": "active"}],
                "total_count": 1}})
        return self._s(404, {})
    def log_message(self, *a): pass
HTTPServer(("127.0.0.1", 8896), H).serve_forever()
STUBEOF
python3 "$STUB_PY" & STUB2_PID=$!
python3 - <<'WAITEOF'
import time, urllib.request
for _ in range(60):
    try:
        urllib.request.urlopen("http://127.0.0.1:8896/v1/campaigns/", timeout=1)
        break
    except Exception as e:
        if "401" in str(e) or "Unauthorized" in str(e): break
        time.sleep(0.1)
WAITEOF

C=_test-closely; TMP_CAMPAIGNS+=("$C"); mkdir -p "$CAMP/$C"
python3 - <<PYEOF
import csv, pathlib
p = pathlib.Path("$CAMP/$C/people-raw.csv")
with p.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["person_id", "full_name", "person_linkedin_url"])
    w.writeheader()
    w.writerow({"person_id": "abc123def456", "full_name": "Dani Rutman",
                "person_linkedin_url": "https://www.linkedin.com/in/dani-rutman/"})
PYEOF

export CLOSELY_BASE_URL=http://127.0.0.1:8896
CL="env HOME=$STUB_HOME CLOSELY_BASE_URL=http://127.0.0.1:8896 python3 $S/closely-pull.py"

check "no credentials -> explains and exits 1" 1 \
  env HOME=$(mktemp -d) CLOSELY_BASE_URL=http://127.0.0.1:8896 python3 $S/closely-pull.py probe
check "probe (login -> 401 refresh -> 429 backoff) -> 0" 0 $CL probe
check "campaigns lists ids -> 0" 0 $CL campaigns
check "pull without a campaign id -> 2" 2 $CL pull --campaign $C --dry-run
check "pull --dry-run -> 0" 0 $CL pull --campaign $C --closely-campaign-id 77 --dry-run
grep_check "reads the drill, not the inbox listing" "authoritative reply record" \
  $CL pull --campaign $C --closely-campaign-id 77 --dry-run
grep_check "counts the step the reply answers" "replies extracted +1" \
  $CL pull --campaign $C --closely-campaign-id 77 --dry-run
grep_check "SKIPS a message of unknown direction" "did not say whether they are inbound" \
  $CL pull --campaign $C --closely-campaign-id 77 --dry-run
grep_check "drops a replier absent from our people files" "dropped 1 reply" \
  $CL pull --campaign $C --closely-campaign-id 77,88 --dry-run
grep_check "aggregates two campaigns onto one folder" "campaign\(s\) 77, 88" \
  $CL pull --campaign $C --closely-campaign-id 77,88 --dry-run
check "pull writes responses-raw.csv -> 0" 0 $CL pull --campaign $C --closely-campaign-id 77
check "refuses to overwrite -> 1" 1 $CL pull --campaign $C --closely-campaign-id 77
check "map-campaigns runs -> 0" 0 $CL map-campaigns
check "the pulled file passes check-responses -> 0" 0 \
  python3 $S/outbound-pipeline.py check-responses --campaign $C
grep_check "joins person_id from the local people file" "1 matched" \
  python3 $S/outbound-pipeline.py check-responses --campaign $C
kill $STUB2_PID 2>/dev/null
rm -rf "$STUB_DIR" "$STUB_HOME"
unset CLOSELY_BASE_URL

echo "== campaign->folder discriminators (pure functions, no API) =="
# Three separate bugs shipped in this logic on 2026-09-02, each one filing a campaign's
# replies under the WRONG folder — the worst failure this pipeline has, because the
# artifacts look right and step 9 then reasons about someone else's campaign.
DISC=$(mktemp -d)
cat > "$DISC/t.py" <<'PYEOF'
import importlib.util, sys
spec = importlib.util.spec_from_file_location(
    "cp", "/home/vadim_prod/3dlook-marketing/marketing_vb/scripts/closely-pull.py")
cp = importlib.util.module_from_spec(spec); spec.loader.exec_module(cp)

FAKE = {
    "au-jul27": [["person_id","first_name","last_name","title","company","linkedin_url",
                  "segment","angle","priority","message_m1","message_m2"]],
    "au-jul16": [["first_name","last_name","company","title","linkedin_url","location",
                  "message_step1","message_step2","message_step3","message_step4"]],
    "israel":   [["first_name","last_name","company","title","message_1","message_2",
                  "campaign_tag","linkedin_url"]],
    "uk":       [["contact_id","first_name","last_name","email_guess","company_name",
                  "job_title","message_m1","message_m2","tag","linkedin_url"]],
    "us":       [["contact_id","first_name","last_name","email_guess","company_name",
                  "job_title","message_m1","message_m2","tag","linkedin_url"]],
}
def src(cols):
    return cp._source_folder(
        {"contact_source": [{"data": {"table": {c: [] for c in cols}}}]}, FAKE)

fails = []
def check(desc, got, want):
    if got != want:
        fails.append(f"{desc}: got {got!r} want {want!r}")

# bug 1 context: a distinctive header must win over contact overlap
check("distinctive header resolves", src(FAKE["au-jul27"][0]), "au-jul27")
check("4-step header resolves", src(FAKE["au-jul16"][0]), "au-jul16")
# bug 2: a SHORT header must not swallow a longer table
check("short header does not capture a longer table",
      src(FAKE["uk"][0]) in ("uk", "us", ""), True)
# bug 3: byte-identical headers must DEFER rather than pick one
check("identical headers defer", src(FAKE["us"][0]), "")
check("unknown header makes no claim", src(["alpha","beta","gamma"]), "")
check("empty contact_source makes no claim",
      cp._source_folder({"contact_source": []}, FAKE), "")
# the date guard's helper
check("shift_days over a month boundary", cp._shift_days("2026-07-05", -10), "2026-06-25")

for f in fails:
    print("   " + f)
sys.exit(1 if fails else 0)
PYEOF
check "mapping discriminators (7 cases)" 0 python3 "$DISC/t.py"
rm -rf "$DISC"

echo "== outbound_pack (steps 2-6 without an agent) =="
# One temp campaign walked from a Sales Navigator export to the closely.io CSVs. Inline
# fixtures, same rule as above: nothing here reads a live campaign.
P=_test-pack; TMP_CAMPAIGNS+=("$P"); mkdir -p "$CAMP/$P/sales-nav-raw"
OP="python3 $S/outbound_pack.py"
cat > "$CAMP/$P/hypothesis.md" <<'EOF'
---
product: fitxpress
profile: olena
market: Continental Europe
status: approved
cap_per_group: 3
banned_terms: [FitCoach]
---

## Vertical
Consumer fitness apps.

## Sub-segment
Apps with a paid tier.

## Use case
A body scan inside the app.

## Target buyer persona
- **Head of Product**, primary.

### Target buyer persona: Sales Navigator pull for step 3
- **Titles to include:** Founder, CEO; VP / Head of Product, Growth or Retention; CTO.

## Anti-cases
Gym chains.

## Rules for steps 3-5
- No client is named anywhere in cold copy.
- **Message 1 gate.** Every message 1 carries at least one product specific.
EOF
cat > "$CAMP/$P/companies-verified.csv" <<'EOF'
company_name,website,linkedin_url,hq_country,fit_score_1_to_5,verification,source_url
Alpha App (Groupco),https://a.example,https://www.linkedin.com/company/groupco,Germany,5,verified-live,https://a.example
Beta App (Groupco),https://b.example,https://www.linkedin.com/company/groupco,Germany,4,verified-live,https://b.example
Gamma,https://g.example,https://www.linkedin.com/company/gamma,Sweden,4,verified-live,https://g.example
EOF
cat > "$CAMP/$P/sales-nav-raw/export.csv" <<'EOF'
Linkedin_url,First_name,Last_name,Job_title,Company_name,Location,Skills,Experience,Headline,Bio,Company linkedin_url
https://www.linkedin.com/in/anna-berg,Anna,Berg,Head of Product,Groupco,Germany,"Roadmaps, Growth","Head of Product at Groupco, Product Manager at Oldco",Head of Product at Groupco,"I run the app roadmap.",https://www.linkedin.com/company/groupco
https://www.linkedin.com/in/ben-cole,Ben,Cole,Senior Backend Engineer,Groupco,Germany,Python,"Senior Backend Engineer at Groupco, Developer at Oldco",Backend,"I build services.",https://www.linkedin.com/company/groupco
https://www.linkedin.com/in/cara-dahl,Cara,Dahl,CFO,Groupco,Germany,Finance,"CFO at Groupco, Controller at Oldco",CFO,"Finance lead.",https://www.linkedin.com/company/groupco
https://www.linkedin.com/in/finn-gade,Finn,Gade,Retention Manager,Groupco,Germany,CRM,"Retention Manager at Groupco, CRM Manager at Oldco",Retention,"Lifecycle and churn.",https://www.linkedin.com/company/groupco
https://www.linkedin.com/in/dan-eriksson,Dan,Eriksson,Head of Growth,Gamma,Sweden,Growth,"Head of Growth at Gamma, Growth Lead at Oldco",Head of Growth,"Growth and retention.",https://www.linkedin.com/company/gamma
https://www.linkedin.com/in/eva-frank,Eva,Frank,Owner,Gamma,Sweden,,,,,https://www.linkedin.com/company/gamma
EOF
python3 $S/outbound-pipeline.py hypothesis-gate --campaign $P --stamp >/dev/null 2>&1
check "extract-people on the fixture -> 0" 0 \
  python3 $S/outbound-pipeline.py extract-people --campaign $P --profile olena
check "next --campaign -> 0" 0 $OP next --campaign $P
grep_check "next --find resolves «лена» to olena" "2026-09-14-eu-erakulis-similar" \
  $OP next --find "лена еракуліс"
check "sales-nav-query -> 0" 0 $OP sales-nav-query --campaign $P
grep_check "heads carry over to bare tails" '"Head of Retention"' cat "$CAMP/$P/sales-nav-query.md"
check "compact -> 0" 0 $OP compact --campaign $P
grep_check "two brands of one group are one group" "Groupco 4" $OP compact --campaign $P
grep_check "an empty profile is flagged" "empty-profile 1" $OP compact --campaign $P
check "card --for validate -> 0" 0 $OP card --campaign $P --for validate
check "card --for messages -> 0" 0 $OP card --campaign $P --for messages
check "fresh card passes --check -> 0" 0 $OP card --campaign $P --for messages --check
grep_check "the card carries no pricing section" "^0$" grep -c "^### Pricing" "$CAMP/$P/card-messages.md"
# 2026-11-05 (us-insurance-underwriting): the template's «Not written yet» reached step 5 unseen
grep_check "no account facts section: a warning, not a block" "has no .*Account facts" \
  $OP card --campaign $P --for messages
cp "$CAMP/$P/hypothesis.md" "$CAMP/$P/hypothesis.md.bak"
mutate "a placeholder Account facts section" "$CAMP/$P/hypothesis.md" '^## Rules for steps 3-5$' \
  '### Account facts (filled after step 2)\n\nNot written yet. A fresh round writes one bullet per group.\n\n## Rules for steps 3-5'
check "placeholder account facts block the messages card -> 1" 1 $OP card --campaign $P --for messages
mutate "a company bullet into Account facts" "$CAMP/$P/hypothesis.md" '^Not written yet\. A fresh round writes one bullet per group\.$' \
  '- **Groupco:** Launched a progress tab in 2026 (https://a.example). Use: the tab. Never: figures.'
check "account facts with a bullet -> 0" 0 $OP card --campaign $P --for messages
mv "$CAMP/$P/hypothesis.md.bak" "$CAMP/$P/hypothesis.md"
$OP card --campaign $P --for messages >/dev/null 2>&1
# "New South Wales" contains "wales": 65 Sydney people were flagged geo:katerina (2026-10-02).
GEO='import importlib.util as u, sys
s = u.spec_from_file_location("p", "scripts/outbound-pipeline.py"); m = u.module_from_spec(s); s.loader.exec_module(m)
print(m.geo_profile(sys.argv[1]))'
grep_check "Sydney, New South Wales, Australia -> vadim" "^vadim$" python3 -c "$GEO" "Sydney, New South Wales, Australia"
grep_check "Boston, New England, United States -> nick" "^nick$" python3 -c "$GEO" "Boston, New England, United States"
grep_check "Cardiff, Wales, United Kingdom -> katerina" "^katerina$" python3 -c "$GEO" "Cardiff, Wales, United Kingdom"
grep_check "Sao Paulo, Brazil -> katya (South America since 2026-10-05)" "^katya$" python3 -c "$GEO" "São Paulo, São Paulo, Brazil"
grep_check "Buenos Aires, Argentina -> katya" "^katya$" python3 -c "$GEO" "Buenos Aires, Argentina"
grep_check "Ciudad de Mexico, Mexico -> katya (Mexico since 2026-10-19)" "^katya$" python3 -c "$GEO" "Ciudad de México, México"
grep_check "Albuquerque, New Mexico, United States -> nick" "^nick$" python3 -c "$GEO" "Albuquerque, New Mexico, United States"
# Both products number their ICP segments from 1: a FitXpress §1 card once carried
# Mobile Tailor §1 ("MTM Brands & Tailors") as well (2026-09-29).
ICP_SEG='import importlib.util as u, pathlib, sys
s = u.spec_from_file_location("op", "scripts/outbound_pack.py"); m = u.module_from_spec(s); s.loader.exec_module(m)
print(m.icp_segment(pathlib.Path("brand-assets/product-info/icp-detail.md"), sys.argv[1], "1"))'
grep_check "ICP §1 for fitxpress is the FitXpress segment" "^## 1\. Telehealth" python3 -c "$ICP_SEG" fitxpress
check "ICP §1 for fitxpress carries no Mobile Tailor segment -> 1" 1 sh -c "python3 -c '$ICP_SEG' fitxpress | grep -q 'MTM Brands'"
grep_check "ICP §1 for mobile_tailor is the MTM segment" "^## 1\. MTM Brands" python3 -c "$ICP_SEG" mobile_tailor
# compact used to drop any headline that contained the title or was 80% like it, and cut
# everything after "at"/"@": "VP, Data Product" vanished under the title "VP, Product" and
# a P1 went out on the wrong function (2026-11-20, us-connected-fitness).
HL='import importlib.util as u, sys
s = u.spec_from_file_location("op", "scripts/outbound_pack.py"); m = u.module_from_spec(s); s.loader.exec_module(m)
print(m.headline_if_new(sys.argv[1], sys.argv[2], sys.argv[3]) or "<dropped>")'
grep_check "headline near the title but adds a word -> kept" "^VP, Data Product$" python3 -c "$HL" "VP, Data Product" "VP, Product" "Ladder"
grep_check "headline repeats the title, then adds -> kept" "Onboarding" python3 -c "$HL" "Senior Product Manager | Discovery | Onboarding & Activation" "Senior Product Manager" "Everfit"
grep_check "text after @ that adds brands -> kept" "Ergatta" python3 -c "$HL" "Founder & CEO @ Interactive Strength | Wattbike, Ergatta" "Founder & CEO" "Interactive Strength Inc."
grep_check "title + company only -> dropped" "^<dropped>$" python3 -c "$HL" "VP of Product at Peloton Interactive" "VP of Product" "Peloton Interactive"
grep_check "abbreviation of the title -> dropped" "^<dropped>$" python3 -c "$HL" "Sr. Director of Engineering @ Peloton" "Senior Director of Engineering" "Peloton Interactive"
# A brand list in brackets: account facts banned the holding name, so M1 named "FORME"
# alone and the gate failed it as "no company line" (2026-11-20).
CN='import importlib.util as u, sys
s = u.spec_from_file_location("op", "scripts/outbound_pack.py"); m = u.module_from_spec(s); s.loader.exec_module(m)
print("yes" if sys.argv[2] in m.company_names(sys.argv[1]) else "no")'
grep_check "bracket brand list: each brand is a name form" "^yes$" python3 -c "$CN" "Interactive Strength (FORME, CLMBR)" "forme"
grep_check "bracket brand list: the second brand too" "^yes$" python3 -c "$CN" "Interactive Strength (FORME, CLMBR)" "clmbr"
grep_check "short fragments are not name forms" "^no$" python3 -c "$CN" "Acme (A, B)" "a"
BR='import importlib.util as u, sys
s = u.spec_from_file_location("op", "scripts/outbound_pack.py"); m = u.module_from_spec(s); s.loader.exec_module(m)
print("yes" if m.BRITISH.search(sys.argv[1]) else "no")'
grep_check "British: personalised is caught" "^yes$" python3 -c "$BR" "builds personalised guidance"
grep_check "British: white-labelled is caught" "^yes$" python3 -c "$BR" "white-labelled screens"
grep_check "British: exercise and franchise are not" "^no$" python3 -c "$BR" "exercise at a franchise, called and filled"
grep_check "British: the brand Centr is not centre" "^no$" python3 -c "$BR" "Centr members"
# The gate groups people under "Interactive Strength" (brackets cut), so it must take the
# name forms from the shortlist row, brackets included.
GNF_DIR=$(mktemp -d)
printf 'company_name,website\n"Interactive Strength (FORME, CLMBR)",https://x.example\nPeloton,https://y.example\n' > "$GNF_DIR/companies.csv"
GNF='import importlib.util as u, pathlib, sys
s = u.spec_from_file_location("op", "scripts/outbound_pack.py"); m = u.module_from_spec(s); s.loader.exec_module(m)
f = m.group_name_forms(pathlib.Path(sys.argv[1]))
print("yes" if "forme" in f.get("Interactive Strength", set()) else "no")'
grep_check "group name forms keep the bracket brands" "^yes$" python3 -c "$GNF" "$GNF_DIR"
rm -rf "$GNF_DIR"

cat > "$CAMP/$P/decisions.csv" <<'EOF'
person_id,decision,priority,angle,wave,reason
anna-berg,PASS,1,product,1,Owns the roadmap.
finn-gade,PASS,2,retention,1,Owns retention.
dan-eriksson,PASS,2,retention,1,Owns growth.
ben-cole,FAIL,,,,Engineering below CTO.
cara-dahl,FAIL,,,,Finance.
EOF
check "a person with no decision blocks the list -> 1" 1 $OP apply-decisions --campaign $P
printf 'eva-frank,FAIL,,,,Empty profile.\n' >> "$CAMP/$P/decisions.csv"
check "complete decisions -> 0" 0 $OP apply-decisions --campaign $P
cat > "$CAMP/$P/decisions.md" <<'EOF2'
person_id | decision | priority | angle | wave | reason
anna-berg | PASS | 1 | product | 1 | Owns the roadmap, and the scan, by title.
finn-gade | PASS | 2 | retention | 1 | Owns retention, lifecycle and churn.
dan-eriksson | PASS | 2 | retention | 1 | Owns growth.
ben-cole | FAIL | | | | engineering below CTO
cara-dahl | FAIL | | | | finance
eva-frank | FAIL | | | | empty profile
EOF2
check "the pipe form, with commas in a reason -> 0" 0 $OP apply-decisions --campaign $P --in decisions.md
grep_check "a comma in a reason does not shift columns" "anna-berg,.*,PASS,1,SEND,\"Owns the roadmap, and the scan, by title.\",product,1" \
  cat "$CAMP/$P/people-validated.csv"
grep_check "identity survives validation" "anna-berg,Anna Berg,Anna,Berg,https://(www\.)?linkedin.com/in/anna-berg" \
  cat "$CAMP/$P/people-validated.csv"
check "skipped report -> 0" 0 $OP skipped --campaign $P
check "promote: unknown name -> 1" 1 $OP promote --campaign $P --names "Nobody Here" --angle referral
check "promote: empty profile needs --force -> 1" 1 $OP promote --campaign $P --names "Eva Frank" --angle referral
check "promote: by name, within the cap -> 0" 0 \
  $OP promote --campaign $P --names "Cara Dahl" --angle referral --wave 2 --pool H
check "promote: over cap_per_group -> 1" 1 $OP promote --campaign $P --names "Ben Cole" --angle technical-integration
grep_check "promote keeps the previous list" "people-validated-v2-" ls "$CAMP/$P"
# 2026-11-05 (us-insurance-underwriting): a re-run of apply-decisions dropped 20 checkpoint
# promotions; a promotion now survives while the decision it overrode is unchanged
grep_check "apply-decisions keeps a promotion it did not decide" "kept 1 promotion" \
  $OP apply-decisions --campaign $P --in decisions.md
grep_check "and Cara is still to send" "cara-dahl,.*,SEND,Added by Vadim" cat "$CAMP/$P/people-validated.csv"
sed 's/^cara-dahl | FAIL | | | | finance$/cara-dahl | WEAK | | referral | | finance seat, not the buyer/' \
  "$CAMP/$P/decisions.md" > "$CAMP/$P/decisions-weak.md"
grep_check "a decision changed since the promotion wins, and says so" "promotion\(s\) dropped" \
  $OP apply-decisions --campaign $P --in decisions-weak.md
grep_check "and Cara is back to review" "cara-dahl,.*,WEAK,,REVIEW," cat "$CAMP/$P/people-validated.csv"
rm -f "$CAMP/$P/decisions-weak.md"
check "promote Cara again for the steps below -> 0" 0 \
  $OP promote --campaign $P --names "Cara Dahl" --angle referral --wave 2 --pool H

check "profiles -> 0" 0 $OP profiles --campaign $P
LINK="Worth 15 min? https://meetings.hubspot.com/olena-kudriavtseva"
msg() {  # msg <person_id> <first name> <M1 body> <M2 body>
  printf '@@@ %s\nhook: fixture\nproof: fixture\n--- M1\nHi %s,\n\n%s\n\nOlena\n--- M2\nHi %s,\n\n%s\n\nOlena\n' \
    "$1" "$2" "$3" "$2" "$4"
}
B="$CAMP/$P/messages/_batch-all.md"
{ msg anna-berg Anna "Your roadmap covers tracking. Two phone photos return 80+ body measurements in under 45 seconds." \
      "A scan between check-ins shows change early. $LINK"
  msg finn-gade Finn "Churn usually starts when progress stops being visible. A phone scan shows it from two photos." \
      "Members who see their waist change stay longer. One platform ran 34,000 scans in 2025. $LINK"
  msg dan-eriksson Dan "Growth teams pay for installs that leave early. Visible body composition change keeps them." \
      "Payback improves when month two holds. A scan takes under 45 seconds. $LINK"; } > "$B"
# the gate's own catch, kept as a test: three people given one Message 2 is a mail merge
cp "$B" "$B.same"
python3 - "$B.same" <<'PY'
import re, sys
t = open(sys.argv[1]).read()
t = re.sub(r"(--- M2\nHi \w+,\n\n).*?(\n\nOlena)", r"\1Same text for everyone. Worth 15 min? https://meetings.hubspot.com/olena-kudriavtseva\2", t, flags=re.S)
open(sys.argv[1], "w").write(t)
PY
grep_check "identical Message 2 across people is caught" "identical text" \
  $OP split-messages --campaign $P --in messages/_batch-all.md.same
rm -f "$B.same"
check "a batch missing one person -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
grep_check "and names who is missing" "cara-dahl" $OP split-messages --campaign $P --in messages/_batch-all.md
msg cara-dahl Cara "Who owns body-progress features in the app? Happy to be pointed to them." \
  "No pitch, only a pointer if you have one." >> "$B"
check "a complete, clean batch -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-all.md
grep_check "referral without a calendar link is a note, not a failure" "no calendar link" \
  $OP check-messages --campaign $P
# Vadim 2026-10-07: `referral_call: yes` turns the same pair into a failure (context, call, link)
cp "$CAMP/$P/hypothesis.md" "$CAMP/$P/hypothesis.md.bak"
mutate "referral_call into the frontmatter" "$CAMP/$P/hypothesis.md" '^profile:' 'referral_call: yes\nprofile:'
check "referral_call: yes, referral without a link -> 1" 1 $OP check-messages --campaign $P
check "card for messages -> 0" 0 $OP card --campaign $P --for messages
grep_check "referral_call: Message 1 without a question is caught" "no question in Message 1" \
  $OP check-messages --campaign $P
grep_check "the card puts the question in M1 and the call in M2" "Message 2 is the call" cat "$CAMP/$P/card-messages.md"
grep_check "the card says its sample sentences are not copy" "never copy: write your own wording" cat "$CAMP/$P/card-messages.md"
# 2026-10-07: a privacy-FAQ link in Message 1 passed, only the calendar URL was looked for
cp "$B" "$B.nolink"
mutate "an FAQ link into Message 1" "$B" 'Your roadmap covers tracking\.' 'Your roadmap covers tracking. Details: https://3dlook.ai/content-hub/faq/'
grep_check "referral_call: any link in Message 1 is caught" "link in Message 1" \
  $OP split-messages --campaign $P --in messages/_batch-all.md
mv "$B.nolink" "$B"
$OP split-messages --campaign $P --in messages/_batch-all.md >/dev/null 2>&1
mv "$CAMP/$P/hypothesis.md.bak" "$CAMP/$P/hypothesis.md"
# «для всех»: a hypothesis created on/after 2026-10-07 gets the rule without the key
cp "$CAMP/$P/hypothesis.md" "$CAMP/$P/hypothesis.md.bak"
mutate "a 2026-10-08 created date" "$CAMP/$P/hypothesis.md" '^profile:' 'created: 2026-10-08\nprofile:'
check "created 2026-10-08, no key: referral without a link -> 1" 1 $OP check-messages --campaign $P
mutate "referral_call: no opts out" "$CAMP/$P/hypothesis.md" '^profile:' 'referral_call: no\nprofile:'
check "referral_call: no on a new campaign -> 0" 0 $OP check-messages --campaign $P
mv "$CAMP/$P/hypothesis.md.bak" "$CAMP/$P/hypothesis.md"
# 2026-10-21 (eu-everlab-similar): the rules said "No integration-time figure" and the card
# still offered icp-detail's "2-4 weeks"; 4 technical M2s used it
$OP card --campaign $P --for messages >/dev/null 2>&1
grep_check "without a ban the card offers the integration figure" "Integration, for the technical-integration angle only" \
  cat "$CAMP/$P/card-messages.md"
cp "$CAMP/$P/hypothesis.md" "$CAMP/$P/hypothesis.md.bak"
mutate "an integration-time ban in the rules" "$CAMP/$P/hypothesis.md" '^## Rules for steps 3-5$' \
  '## Rules for steps 3-5\n\n- No integration-time figure.'
check "card for messages with the ban -> 0" 0 $OP card --campaign $P --for messages
grep_check "a banned integration figure leaves the card" "^0$" grep -c "Time-to-integrate" "$CAMP/$P/card-messages.md"
grep_check "and the card says it is banned" "ban an integration-time figure" cat "$CAMP/$P/card-messages.md"
mv "$CAMP/$P/hypothesis.md.bak" "$CAMP/$P/hypothesis.md"
cp "$CAMP/$P/hypothesis.md" "$CAMP/$P/hypothesis.md.bak"
mutate "a Message 1-only ban" "$CAMP/$P/hypothesis.md" '^## Rules for steps 3-5$' \
  '## Rules for steps 3-5\n\n- No integration-time figure in Message 1.'
$OP card --campaign $P --for messages >/dev/null 2>&1
grep_check "a Message 1-only ban keeps the figure for Message 2" "Message 2 only" cat "$CAMP/$P/card-messages.md"
mv "$CAMP/$P/hypothesis.md.bak" "$CAMP/$P/hypothesis.md"
$OP card --campaign $P --for messages >/dev/null 2>&1
cp "$B" "$B.good"
# 2026-11-02 (eu-insurance-underwriting): "two photos" spelled out is the number too, so Finn's
# pair keeps one when the scan count goes; the pair loses it only when the photos go as well
mutate "the scan count out of a pair" "$B" ' One platform ran 34,000 scans in 2025\.' ''
check "«two photos» alone is the pair's number -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-all.md
mutate "the photos out of the same pair" "$B" 'from two photos\.' 'as body measurements.'
check "a pair with no number, in a campaign that demands one -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
grep_check "and the failure names it" "no number" $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
# 2026-10-07: "100+" is the all-time 3DLOOK count, not current FitXpress users
mutate "100+ as current users" "$B" '(One platform ran 34,000 scans in 2025\.)' '\1 100+ clients use FitXpress today.'
check "«100+ clients use FitXpress today» -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
grep_check "and the failure names the wording" "clients wording" \
  $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
mutate "100+ in the approved wording" "$B" '(One platform ran 34,000 scans in 2025\.)' '\1 3DLOOK has worked with 100+ clients.'
check "«3DLOOK has worked with 100+ clients» -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
# 2026-10-19 (us-employer-obesity-care): what passed the gate and QC found by hand
mutate "«so» introducing a result" "$B" 'Your roadmap covers tracking\.' 'Your roadmap covers tracking, so your team can see change early.'
check "«, so your team can…» -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
grep_check "and the failure names it" "introducing a result" \
  $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
mutate "a conversational «so»" "$B" 'Your roadmap covers tracking\.' 'Your roadmap covers tracking, so no pressure.'
check "«, so no pressure» is not a result -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
# 2026-11-02 (eu-insurance-underwriting): "let" is banned in all content (terminology §2.8)
mutate "«lets» into a message" "$B" 'Your roadmap covers tracking\.' 'Your roadmap lets members track change.'
check "«lets members track» -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
grep_check "and the failure names it" "«let»" $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
# 2026-11-02: "diagnose" inside the platform name vers.diagnose is not a diagnosis claim
mutate "a platform named vers.diagnose" "$B" 'Your roadmap covers tracking\.' 'Your roadmap covers tracking, as vers.diagnose does for brokers.'
check "«vers.diagnose» is a name, not a claim -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-all.md
mutate "a real diagnosis claim" "$B" 'as vers\.diagnose does for brokers\.' 'and the scan can diagnose obesity.'
check "«diagnose obesity» is still a claim -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
# 2026-11-02 (eu-insurance-underwriting): a lane's question target kept as the question, and
# one question asked of two people
cp "$CAMP/$P/hypothesis.md" "$CAMP/$P/hypothesis.md.bak"
mutate "a lane with question targets" "$CAMP/$P/hypothesis.md" '^## Rules for steps 3-5$' \
  '## Message angle\n\n- **`retention`** Target: churn. Question targets: which members drop off after the first month of tracking progress; how the app shows body change between check-ins.\n\n## Rules for steps 3-5'
mutate "the target as Anna's question" "$B" 'Your roadmap covers tracking\.' 'Your roadmap covers tracking. Which members drop off after their first month of tracking progress?'
mutate "the same question for Finn" "$B" 'Churn usually starts' 'Which members drop off after their first month of tracking progress? Churn usually starts'
grep_check "a question target kept as the question is noted" "card question target as the question" \
  $OP split-messages --campaign $P --in messages/_batch-all.md
grep_check "one question asked of two people is noted" "M1 question repeated" \
  $OP split-messages --campaign $P --in messages/_batch-all.md
mv "$CAMP/$P/hypothesis.md.bak" "$CAMP/$P/hypothesis.md"
cp "$B.good" "$B"
mutate "a period glued to the calendar link" "$B" 'olena-kudriavtseva\n' 'olena-kudriavtseva.\n'
check "«…olena-kudriavtseva.» -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
grep_check "and the failure names it" "punctuation on a link" \
  $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
$OP split-messages --campaign $P --in messages/_batch-all.md >/dev/null 2>&1
check "«15 min» without a call-length rule -> 0" 0 $OP check-messages --campaign $P
cp "$CAMP/$P/hypothesis.md" "$CAMP/$P/hypothesis.md.bak"
mutate "a call-length ban into the rules" "$CAMP/$P/hypothesis.md" '^(- No client is named anywhere in cold copy\.)$' '\1\n- No call length (no minutes).'
check "«15 min» when the hypothesis bans call length -> 1" 1 $OP check-messages --campaign $P
grep_check "and the failure names it" "call length" $OP check-messages --campaign $P
mv "$CAMP/$P/hypothesis.md.bak" "$CAMP/$P/hypothesis.md"
mutate "a rule sentence, anna" "$B" 'Your roadmap covers tracking\.' 'Your roadmap covers tracking. No client is named anywhere here.'
mutate "a rule sentence, finn" "$B" 'Churn usually starts' 'No client is named anywhere here. Churn usually starts'
mutate "a rule sentence, dan" "$B" 'Growth teams pay' 'No client is named anywhere here. Growth teams pay'
grep_check "a rule sentence copied by three people is noted" "card wording as copy" \
  $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
# 2026-10-07: one product-sentence opening in 10 of 15 people at a network, endings varied
# (anna, finn and cara are all Groupco; dan is at Gamma)
mutate "one opening, anna" "$B" 'A scan between check-ins shows change early\.' 'A guided two-photo scan from home shows change early between check-ins.'
mutate "one opening, finn" "$B" 'Members who see their waist change stay longer\.' 'A guided two-photo scan from home keeps the waist change visible to members.'
mutate "one opening, cara" "$B" 'No pitch, only a pointer if you have one\.' 'A guided two-photo scan from home could sit in the finance case, or a pointer helps.'
grep_check "one sentence opening at three people of a company is noted" "sentence opening repeated" \
  $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
mutate "em dash into a message" "$B" 'Churn usually starts' 'Churn — as usual — starts'
check "em dash -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
mutate "client name into a message" "$B" 'A phone scan shows it from two photos\.' 'Yazen does this already, from two photos.'
check "a client named -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
mutate "campaign ban into a message" "$B" 'Your roadmap covers tracking\.' 'FitCoach covers tracking.'
check "a campaign-banned term -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
mutate "signature with a company" "$B" '\nOlena\n--- M2\nHi Anna' '\nOlena, 3DLOOK\n--- M2\nHi Anna'
check "signature is not the first name alone -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
mutate "generic opener" "$B" 'Growth teams pay' 'I came across your profile. Teams pay'
check "an opener the template bans -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
mutate "template hook phrase" "$B" 'Growth teams pay' 'Noticed your background in growth. Teams pay'
check "a hook phrase the template lists is not a failure -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
# 2026-11-05: "plus" as a connector is banned in all content and the gate never looked
mutate "«plus» into a message" "$B" 'Two phone photos return 80\+ body measurements' 'Two phone photos return 80+ body measurements plus a 3D model'
check "«measurements plus a 3D model» -> 1" 1 $OP split-messages --campaign $P --in messages/_batch-all.md
grep_check "and the failure names it" "«plus» as a connector" $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"
mutate "a product named «… Plus II»" "$B" 'Your roadmap covers tracking\.' 'Your roadmap covers tracking, like Advantage Plus II does.'
check "«Advantage Plus II» is a name -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-all.md
cp "$B.good" "$B"; rm -f "$B.good"
grep_check "before the strict gate, an M1 without the company is a note" "no company line" \
  $OP check-messages --campaign $P
# The strict gate, 2026-11-05 (us-insurance-underwriting, Vadim «роби все»): hard from a
# hypothesis created that day on. Its own batch, clean first, then one defect at a time.
CAL=https://meetings.hubspot.com/olena-kudriavtseva
BS="$CAMP/$P/messages/_batch-strict.md"
{ msg anna-berg Anna "Groupco's roadmap covers progress tracking. FitXpress returns 80+ body measurements from two photos taken in the app. Which screen would show members their change first?" \
      "A scan between check-ins could show change before members lose interest.

Open to a call on where it fits? $CAL"
  msg finn-gade Finn "Noticed the retention work at Groupco. Two photos in FitXpress give each member a fresh set of body measurements. Where does churn start for your members today?" \
      "Members who see their waist change tend to stay longer.

Would a short talk on retention help? Pick a time at $CAL"
  msg dan-eriksson Dan "Caught my eye: growth at Gamma depends on month two. With FitXpress, two phone photos return 80+ body measurements in the app. What keeps a new member past the first month?" \
      "Visible change in month two can protect payback.

Happy to walk through it on a call: $CAL"
  msg cara-dahl Cara "Curious who at Groupco owns body-progress features in the app. A 3DLOOK body scan from two photos returns 80+ measurements for each member. Who would be the right person to ask?" \
      "If it sits with product, a name is enough.

Open to a short call either way? $CAL"; } > "$BS"
cp "$CAMP/$P/hypothesis.md" "$CAMP/$P/hypothesis.md.bak"
mutate "a hypothesis created on 2026-11-06" "$CAMP/$P/hypothesis.md" '^profile:' 'created: 2026-11-06\nprofile:'
check "strict gate, clean batch -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-strict.md
cp "$BS" "$BS.good"
mutate "the company out of Anna's M1" "$BS" "^Groupco's roadmap covers progress tracking\." "The roadmap covers progress tracking."
grep_check "strict: an M1 that never names the company fails" "✗ no company line" \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
cp "$BS.good" "$BS"
mutate "a second «Noticed» at Groupco" "$BS" "^Groupco's roadmap covers progress tracking\." "Noticed that Groupco's roadmap covers progress tracking."
grep_check "strict: two Message 1s at one company open on one hook word" "✗ M1 hook word shared" \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
cp "$BS.good" "$BS"
mutate "a landing link after Anna's call line" "$BS" '^(Open to a call on where it fits\? https://meetings\.hubspot\.com/olena-kudriavtseva)$' \
  '\1\n\nMore detail on the page https://3dlook.ai/fitxpress/'
grep_check "strict: a line after the call line fails" "✗ calendar link not last" \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
cp "$BS.good" "$BS"
mutate "a call line that offers no call" "$BS" '^Open to a call on where it fits\?' 'The link is here:'
grep_check "strict: a link with no call offer fails" "✗ no call offer by the link" \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
cp "$BS.good" "$BS"
# 2026-11-20 (us-connected-fitness, QC 11/20, Vadim): 11 Peloton M1s never named the product.
mutate "the product out of Anna's M1" "$BS" 'FitXpress returns 80\+ body measurements from two photos taken in the app\.' 'It returns 80+ body measurements from two photos taken in the app.'
grep_check "strict: an M1 that never names the product fails" "✗ no product name in Message 1" \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
cp "$BS.good" "$BS"
# 2026-11-20: parallel batches gave two companies one Message 2 (Trainerize = BODi).
mutate "Anna's value line for Dan at Gamma" "$BS" '^Visible change in month two can protect payback\.$' 'A scan between check-ins could show change before members lose interest.'
grep_check "strict: one Message 2 sentence at two companies fails" "✗ same Message 2 sentence at two companies" \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
grep_check "strict: and the whole body is flagged" "✗ Message 2 repeated at another company" \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
cp "$BS.good" "$BS"
mutate "a label before a number" "$BS" '^Visible change in month two can protect payback\.$' 'Visible change in month two can protect payback.\n\nFor scale: 112,100 scans in 2025.'
grep_check "a label before a number is noted" "label before a number or link" \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
cp "$BS.good" "$BS"
mutate "one sentence for Anna" "$BS" '^A scan between check-ins could show change before members lose interest\.$' 'Members who notice change early tend to renew their plan for another season.'
mutate "the same sentence for Finn" "$BS" '^Members who see their waist change tend to stay longer\.$' 'Members who notice change early tend to renew their plan for another season.'
# 2026-11-20, Vadim «і дослівно теж можна»: the same sentence for two colleagues is a note now.
check "strict: the same sentence at one company passes -> 0" 0 \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
grep_check "strict: and it is still noted" "same sentence at one company" \
  $OP split-messages --campaign $P --in messages/_batch-strict.md
mutate "that sentence quoted in the rules" "$CAMP/$P/hypothesis.md" '^(- No client is named anywhere in cold copy\.)$' \
  '\1\n- Value line, verbatim: "Members who notice change early tend to renew their plan for another season."'
check "a sentence the hypothesis quotes may repeat -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-strict.md
mv "$CAMP/$P/hypothesis.md.bak" "$CAMP/$P/hypothesis.md"
rm -f "$BS" "$BS.good"
check "restored batch -> 0" 0 $OP split-messages --campaign $P --in messages/_batch-all.md
check "qc-prompt before step 4 has a summary -> 1" 1 $OP qc-prompt --campaign $P --stage validate
printf '# ICP Validation Summary\n' > "$CAMP/$P/icp-validation-summary.md"
check "qc-prompt --stage validate -> 0" 0 $OP qc-prompt --campaign $P --stage validate
grep_check "QC scores the validator against the card, not the hypothesis" "card-validate.md" \
  $OP qc-prompt --campaign $P --stage validate
grep_check "QC for messages names sample files and the gate report" "messages/_check.json" \
  $OP qc-prompt --campaign $P --stage messages
check "build-import -> 0" 0 $OP build-import --campaign $P
# No waves since 2026-09-29 (Vadim): everyone, wave-2 promotions included, in one file.
check "no per-wave import file -> 1" 1 test -e "$CAMP/$P/closelyhq-import-wave2.csv"
grep_check "a wave-2 promotion lands in the one import file" "Cara" cat "$CAMP/$P/closelyhq-import.csv"
check "the import file passes check-import -> 0" 0 \
  python3 $S/outbound-pipeline.py check-import --campaign $P
check "build-import refuses to clobber -> 1" 1 $OP build-import --campaign $P
# 2026-10-30: a named referral Hlib gave a LinkedIn rides in the next import of its profile,
# with its own two messages; one with a [CHECK: …] note left in is held back
python3 - "$OUTBOUND_REFERRALS" <<'EOF'
import json, sys
m1 = "Hi Zoe,\n\nAnna suggested I write to you about remote body scans in your app.\n\nOlena"
m2 = "Hi Zoe,\n\nOne more detail: two photos, 80+ body measurements.\n\nOlena"
json.dump({"ref|a": {"profile": "olena", "first_name": "Zoe", "last_name": "Ref",
                     "linkedin_url": "https://www.linkedin.com/in/zoe-ref-test", "company": "Refco",
                     "message_1": m1, "message_2": m2, "status": "queued"},
           "ref|b": {"profile": "olena", "first_name": "Max", "last_name": "Ref",
                     "linkedin_url": "https://www.linkedin.com/in/max-ref-test", "company": "Refco",
                     "message_1": "[CHECK: ask Vadim]\n" + m1, "message_2": m2, "status": "queued"},
           "ref|c": {"profile": "nick", "first_name": "Ned", "linkedin_url":
                     "https://www.linkedin.com/in/ned-ref-test", "message_1": m1, "message_2": m2,
                     "status": "queued"}}, open(sys.argv[1], "w"))
EOF
check "build-import --overwrite with queued referrals -> 0" 0 $OP build-import --campaign $P --overwrite
grep_check "the queued referral is in the import" "zoe-ref-test" cat "$CAMP/$P/closelyhq-import.csv"
check "a referral with a [CHECK] note is not -> 1" 1 grep -q "max-ref-test" "$CAMP/$P/closelyhq-import.csv"
check "another profile's referral is not -> 1" 1 grep -q "ned-ref-test" "$CAMP/$P/closelyhq-import.csv"
check "the queue records added / skipped / untouched" 0 python3 -c "
import json, sys
q = json.load(open('$OUTBOUND_REFERRALS'))
sys.exit(0 if q['ref|a']['status'] == 'added:$P' and q['ref|b']['status'].startswith('skipped:')
         and q['ref|c']['status'] == 'queued' else 1)"
check "the import with the referral passes check-import -> 0" 0 \
  python3 $S/outbound-pipeline.py check-import --campaign $P
grep_check "profiles --only-missing: nothing to write when all have messages" "already have messages" \
  $OP profiles --campaign $P --only-missing
ONE=$(ls $CAMP/$P/messages/ | grep -v '^_' | head -1)
mv "$CAMP/$P/messages/$ONE" "$CAMP/$P/$ONE.bak"
grep_check "profiles --only-missing: one batch for the one person without messages" "for the 1 without messages" \
  $OP profiles --campaign $P --only-missing
check "profiles --only-missing keeps the earlier batches in the index" 0 python3 -c "
import json, sys
idx = json.load(open('$CAMP/$P/messages/_batches.json'))
add = [k for k in idx if k.startswith('add-')]
sys.exit(0 if add and len(idx) > len(add) and sum(len(idx[k]) for k in add) == 1 else 1)"
grep_check "profiles --only-missing: a second round the same day gets a new batch name" "add-[0-9-]+-[a-z0-9-]+-2 " \
  $OP profiles --campaign $P --only-missing
check "profiles --only-missing: the first round's batch survives the second" 0 python3 -c "
import json, sys
idx = json.load(open('$CAMP/$P/messages/_batches.json'))
add = sorted(k for k in idx if k.startswith('add-'))
sys.exit(0 if len(add) == 2 and all(len(idx[k]) == 1 for k in add) else 1)"
mv "$CAMP/$P/$ONE.bak" "$CAMP/$P/messages/$ONE"
if mutate "scope edit under the card" "$CAMP/$P/hypothesis.md" '^## Anti-cases$' '## Anti-cases\n\nAnd yoga studios.'; then
  check "a card older than the scope fails --check -> 1" 1 $OP card --campaign $P --for messages --check
fi

echo "== apollo-pull (against a stub of the Apollo REST API) =="
# No key, no credits. The stub answers the documented shapes (docs.apollo.io, 2026-10-01)
# and forces what matters: titles must reach the search, one 429 on enrichment (must back
# off), a scoped key without bulk_match (403), the previous-employer trap on both sides of
# enrichment, and a person already in the Sales Navigator export.
AP_HOME=$(mktemp -d); mkdir -p "$AP_HOME/.hermes"
printf 'APOLLO_API_KEY=good-key\n' > "$AP_HOME/.hermes/.env"; chmod 600 "$AP_HOME/.hermes/.env"
AP_HOME403=$(mktemp -d); mkdir -p "$AP_HOME403/.hermes"
printf 'APOLLO_API_KEY=no-enrich-key\n' > "$AP_HOME403/.hermes/.env"
AP_STUB="$(mktemp -d)/apollo_stub.py"   # own dir, never bare /tmp (see the closely block)
cat > "$AP_STUB" <<'STUBEOF'
import json, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
S = {"429": False}
ORG = {"name": "Stub Clinic", "primary_domain": "stubclinic.com",
       "website_url": "http://www.stubclinic.com", "linkedin_url": "https://www.linkedin.com/company/stub-clinic",
       "estimated_num_employees": 120, "city": "Tampa", "country": "United States"}
SEARCH = [
    {"id": "p-ann", "first_name": "Ann", "last_name_obfuscated": "Sm***h", "title": "Chief Operating Officer", "organization": {"name": "Stub Clinic"}},
    {"id": "p-bob", "first_name": "Bob", "last_name_obfuscated": "Jo***s", "title": "Chief Medical Officer", "organization": {"name": "Stub Clinic"}},
    {"id": "p-carl", "first_name": "Carl", "last_name_obfuscated": "Ki***g", "title": "VP Operations", "organization": {"name": "Other Co"}},
    {"id": "p-dan", "first_name": "Dan", "last_name_obfuscated": "Le***e", "title": "Director of Technology", "organization": {"name": "Stub Clinic"}},
    {"id": "p-eve", "first_name": "Eve", "last_name_obfuscated": "St***x", "title": "Chief Operating Officer", "organization": {"name": "Stub Clinic"}},
]
MATCH = {
    "p-bob": {"id": "p-bob", "first_name": "Bob", "last_name": "Jones", "title": "Chief Medical Officer",
              "linkedin_url": "http://www.linkedin.com/in/bob-jones-1", "headline": "CMO at Stub Clinic",
              "city": "Tampa", "state": "Florida", "country": "United States", "organization": ORG,
              "employment_history": [
                  {"current": False, "title": "Physician", "organization_name": "Old Hospital", "start_date": "2015-01-01"},
                  {"current": True, "title": "Chief Medical Officer", "organization_name": "Stub Clinic", "start_date": "2021-03-01"}]},
    "p-dan": {"id": "p-dan", "first_name": "Dan", "last_name": "Lee", "title": "CTO",
              "linkedin_url": "http://www.linkedin.com/in/dan-lee", "organization":
              {"name": "Elsewhere Inc", "primary_domain": "elsewhere.com"},
              "employment_history": [{"current": True, "title": "CTO", "organization_name": "Elsewhere Inc"}]},
    "p-eve": {"id": "p-eve", "first_name": "Eve", "last_name": "Stone", "title": "Chief Operating Officer",
              "linkedin_url": "http://www.linkedin.com/in/eve-stone", "headline": "Apollo headline",
              "organization": ORG, "employment_history": [{"current": True, "title": "COO", "organization_name": "Stub Clinic"}]},
}
class H(BaseHTTPRequestHandler):
    def _s(self, code, body):
        b = json.dumps(body).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        n = int(self.headers.get("Content-Length") or 0)
        body = json.loads(self.rfile.read(n) or b"{}")
        key = self.headers.get("x-api-key")
        if key not in ("good-key", "no-enrich-key"):
            return self._s(401, {"error_details": {"code": "AUTH.AUTHENTICATION.INVALID", "message": "bad key"}})
        if u.path == "/mixed_people/api_search":
            if q.get("q_organization_domains_list[]") == ["apollo.io"]:
                return self._s(200, {"total_entries": 1600, "people": SEARCH[:1]})
            if q.get("q_organization_domains_list[]") != ["stubclinic.com"]:
                return self._s(200, {"total_entries": 0, "people": []})
            if not q.get("person_titles[]") and not q.get("person_seniorities[]"):
                return self._s(400, {"error": "neither titles nor seniorities reached the search"})
            return self._s(200, {"total_entries": len(SEARCH), "people": SEARCH})
        if u.path == "/people/bulk_match":
            if key == "no-enrich-key":
                return self._s(403, {"error_details": {"code": "AUTH.AUTHORIZATION.API_INACCESSIBLE", "message": "scope"}})
            if q.get("reveal_personal_emails") != ["false"]:
                return self._s(400, {"error": "personal emails must stay off"})
            if not S["429"]:
                S["429"] = True
                return self._s(429, {"error_details": {"code": "RATE_LIMIT", "message": "slow down",
                                     "suggestions": [{"label": "wait", "retry_after_seconds": 1}]}})
            ms = [MATCH.get(d.get("id")) for d in body.get("details", [])]
            return self._s(200, {"status": "success", "matches": ms,
                                 "credits_consumed": sum(1 for m in ms if m)})
        return self._s(404, {})
    def log_message(self, *a): pass
import sys
HTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
STUBEOF
# a free port, not a fixed one: the first fixed pick was already taken on this shared box
AP_PORT=$(python3 -c "import socket; s = socket.socket(); s.bind(('127.0.0.1', 0)); print(s.getsockname()[1]); s.close()")
python3 "$AP_STUB" "$AP_PORT" & STUB3_PID=$!
AP_PORT=$AP_PORT python3 - <<'WAITEOF'
import os, time, urllib.request
for _ in range(60):
    try:
        urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{os.environ['AP_PORT']}/x", data=b"{}"), timeout=1)
        break
    except Exception as e:
        if "HTTP Error" in str(e): break
        time.sleep(0.1)
WAITEOF

A=_test-apollo; TMP_CAMPAIGNS+=("$A"); mkdir -p "$CAMP/$A/sales-nav-raw"
cat > "$CAMP/$A/hypothesis.md" <<'HYPEOF'
---
product: fitxpress
profile: nick
status: approved
---

# Test

```titles
Chief Operating Officer
Chief Medical Officer
```
HYPEOF
printf 'company_name,website,hq_country,fit_score_1_to_5\nStub Clinic,https://www.stubclinic.com,United States,5\n' > "$CAMP/$A/companies.csv"
cat > "$CAMP/$A/sales-nav-raw/export-1.csv" <<'SNEOF'
Linkedin_url,First_name,Last_name,Job_title,Company_name,Location,Skills,Experience,Headline,Bio,Company linkedin_url
https://www.linkedin.com/in/ann-smith,Ann,Smith,Chief Operating Officer,Stub Clinic,United States,,COO at Stub Clinic,SN headline Ann,bio,https://www.linkedin.com/company/stub-clinic
https://www.linkedin.com/in/eve-stone,Eve,Stone,Chief Operating Officer,Stub Clinic,United States,,COO at Stub Clinic,SN headline Eve,bio,https://www.linkedin.com/company/stub-clinic
SNEOF

# APOLLO_TRANSPORT=key everywhere below: `oo` is on PATH on this box, and without the pin a
# key-less run would take the oo transport and reach the real Apollo.
AP="env -u APOLLO_API_KEY HOME=$AP_HOME APOLLO_TRANSPORT=key APOLLO_BASE_URL=http://127.0.0.1:$AP_PORT APOLLO_PAUSE=0 python3 $S/apollo-pull.py"
check "apollo: no key -> 1" 1 \
  env -u APOLLO_API_KEY HOME=$(mktemp -d) APOLLO_TRANSPORT=key APOLLO_BASE_URL=http://127.0.0.1:$AP_PORT python3 $S/apollo-pull.py health
check "apollo: health (free search) -> 0" 0 $AP health
check "apollo: enrich before search -> 2" 2 $AP enrich --campaign $A --max-credits 10
grep_check "apollo: search sends titles, drops alumni and Sales Nav dupes" \
  "found +5 · candidates +3 · other employer 1 · already in Sales Nav 1" $AP search --campaign $A
grep_check "apollo: --seniorities replaces the titles block" "seniority c_suite, vp" \
  $AP search --campaign $A --seniorities c_suite,vp
check "apollo: a compound surname matches its obfuscated last word" 0 python3 -c "
import importlib.util, sys
s = importlib.util.spec_from_file_location('a', '$S/apollo-pull.py')
a = importlib.util.module_from_spec(s); s.loader.exec_module(a)
ok = a.matches_known('Jory', 'Ce***o', [('jory', 'del cecato')]) \\
    and a.matches_known('Jeremy', 'Os***e', [('jeremy', 'osborne, md, dabfm')]) \\
    and not a.matches_known('Jory', 'Ca***o', [('jory', 'del cecato')])
sys.exit(0 if ok else 1)"
$AP search --campaign $A >/dev/null 2>&1   # back to the titles candidates for enrich
check "apollo: over --max-credits -> 1" 1 $AP enrich --campaign $A --max-credits 2
grep_check "apollo: --dry-run spends nothing" "would enrich 3 people" $AP enrich --campaign $A --dry-run
check "apollo: dry run wrote no file" 0 bash -c "! ls $CAMP/$A/sales-nav-raw/apollo-*.csv >/dev/null 2>&1"
grep_check "apollo: scoped key without bulk_match -> explained 403" "lacks this endpoint" \
  env -u APOLLO_API_KEY HOME=$AP_HOME403 APOLLO_TRANSPORT=key APOLLO_BASE_URL=http://127.0.0.1:$AP_PORT APOLLO_PAUSE=0 \
  python3 $S/apollo-pull.py enrich --campaign $A --max-credits 10
grep_check "apollo: enrich backs off a 429, drops the ex-employee" "2 people · 3 credits" \
  $AP enrich --campaign $A --max-credits 10
grep_check "apollo: the skipped log names the real employer" "current employer is Elsewhere Inc" \
  cat "$CAMP/$A/apollo-log.md"
check "apollo: extract-people reads both sources -> 0" 0 \
  python3 $S/outbound-pipeline.py extract-people --campaign $A
check "apollo: Sales Nav row wins a duplicate, Apollo adds the new person" 0 python3 -c "
import csv, sys
rows = list(csv.DictReader(open('$CAMP/$A/people-raw.csv')))
names = sorted(r['full_name'] for r in rows)
eve = [r for r in rows if r['full_name'] == 'Eve Stone']
sys.exit(0 if names == ['Ann Smith', 'Bob Jones', 'Eve Stone'] and len(eve) == 1
         and 'SN headline' in eve[0]['profile_summary'] else 1)"
check "extract-people: an encoded and a plain URL are one person" 0 python3 -c "
import importlib.util, sys
from urllib.parse import unquote
s = importlib.util.spec_from_file_location('p', '$S/outbound-pipeline.py')
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
a = m.norm_linkedin('https://www.linkedin.com/in/r%C3%A9my-legrand-20507386/')
b = m.norm_linkedin('https://linkedin.com/in/rémy-legrand-20507386')
sys.exit(0 if unquote(a) == unquote(b) and m.unquote is unquote else 1)"
# The oo transport, through a fake `oo` that forwards to the same stub. The real one would
# reach Apollo through OOMOL; this proves the envelope parsing and the not-connected path.
FAKE_BIN=$(mktemp -d)
cat > "$FAKE_BIN/oo" <<'OOEOF'
#!/usr/bin/env python3
import json, os, sys, urllib.request, urllib.error
a = sys.argv[1:]
if os.environ.get("FAKE_OO_MODE") == "disconnected":
    print("Connector proxy returned HTTP 404 (errorCode: app_not_found): connection_required: "
          "apollo is not connected. Connect apollo before executing.")
    sys.exit(1)
url = a[a.index("--endpoint") + 1]; body = a[a.index("--body") + 1].encode()
req = urllib.request.Request(url, data=body, method="POST",
                             headers={"x-api-key": "good-key", "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req) as r:
        status, data = r.status, json.loads(r.read() or b"{}")
except urllib.error.HTTPError as e:
    status, data = e.code, json.loads(e.read() or b"{}")
print("Execution ID: fake")
print(json.dumps({"data": {"status": status, "headers": {}, "data": data},
                  "meta": {"service": "apollo"}}))
OOEOF
chmod +x "$FAKE_BIN/oo"
grep_check "apollo: no key falls back to the oo transport" "via oo" \
  env -u APOLLO_API_KEY -u APOLLO_TRANSPORT HOME=$(mktemp -d) PATH="$FAKE_BIN:$PATH" \
  APOLLO_BASE_URL=http://127.0.0.1:$AP_PORT APOLLO_PAUSE=0 python3 $S/apollo-pull.py health
grep_check "apollo: oo not connected -> names the connect page" "connections/apollo" \
  env -u APOLLO_API_KEY -u APOLLO_TRANSPORT HOME=$(mktemp -d) PATH="$FAKE_BIN:$PATH" FAKE_OO_MODE=disconnected \
  APOLLO_BASE_URL=http://127.0.0.1:$AP_PORT python3 $S/apollo-pull.py health
kill $STUB3_PID 2>/dev/null

echo "== registry check --campaign (widening a recorded campaign) =="
# Read-only against the real registry: 2026-10-01-us-options-medical-weight-loss recorded these
# five people and Options for nick. The input is a fixed fixture (the campaign's own files
# change as it widens), plus one Options person that was never recorded.
RC_OUT=$(mktemp -d)
cat > "$RC_OUT/in.csv" <<'RCEOF'
person_linkedin_url,full_name,company_name
https://linkedin.com/in/jeremyncastle,Jeremy Castle,Options Medical Weight Loss
https://linkedin.com/in/jdelcecato,Jory Del Cecato,Options Medical Weight Loss
https://linkedin.com/in/jessicatarnawa,Jessica Tarnawa,Options Medical Weight Loss
https://linkedin.com/in/joshua-hicks-10ab2014a,Joshua Hicks,Options Medical Weight Loss
https://linkedin.com/in/nicholasfoy34,Nicholas Foy,Options Medical Weight Loss
https://linkedin.com/in/never-recorded-test,Never Recorded,Options Medical Weight Loss
RCEOF
grep_check "registry: a recorded campaign excludes its people and its company" "must be excluded +6" \
  python3 $S/outbound-registry.py check --profile nick --input "$RC_OUT/in.csv" --output $RC_OUT/a.csv
grep_check "registry: --campaign lifts only its own record" "must be excluded +0" \
  python3 $S/outbound-registry.py check --profile nick --campaign 2026-10-01-us-options-medical-weight-loss \
  --input "$RC_OUT/in.csv" --output $RC_OUT/b.csv
grep_check "registry: --campaign of another campaign lifts nothing" "must be excluded +6" \
  python3 $S/outbound-registry.py check --profile nick --campaign 2026-09-29-us-obesity-medicine \
  --input "$RC_OUT/in.csv" --output $RC_OUT/c.csv
# katya's registry holds this person percent-encoded; the same profile written plain
# (Sales Nav) or encoded (Apollo) is one person (2026-10-07: 4 Apollo dupes got through)
printf 'person_linkedin_url,full_name,company_name\nhttps://www.linkedin.com/in/\xe2\x80\xabarnon-cohen-253b4176,Arnon Cohen,Test Co\n' > "$RC_OUT/enc.csv"
grep_check "registry: a decoded URL matches its encoded registry entry" "person_already_contacted +1" \
  python3 $S/outbound-registry.py check --profile katya --input "$RC_OUT/enc.csv" --output $RC_OUT/d.csv
# --waive-companies lifts the company burn only: the five recorded people stay excluded,
# the never-recorded one is cleared (2026-10-11, Vadim's Fernwood/Fitstop waiver)
grep_check "registry: --waive-companies keeps contacted people excluded" "must be excluded +5" \
  python3 $S/outbound-registry.py check --profile nick --waive-companies "Options Medical Weight Loss" \
  --input "$RC_OUT/in.csv" --output $RC_OUT/e.csv
grep_check "registry: --waive-companies clears the company-level flag" "company_waived +1" \
  python3 $S/outbound-registry.py check --profile nick --waive-companies "Options Medical Weight Loss" \
  --input "$RC_OUT/in.csv" --output $RC_OUT/f.csv
# Another profile's coverage is company-level too (2026-10-21: katerina's Circle Health Group
# collides with olena's Berlin circle.health); without the waiver it stays excluded
printf 'person_linkedin_url,full_name,company_name\nhttps://linkedin.com/in/never-recorded-ch,Never Recorded,Circle Health\n' > "$RC_OUT/ch.csv"
grep_check "registry: another profile's coverage excludes without a waiver" "company_other_profile +1" \
  python3 $S/outbound-registry.py check --profile olena --input "$RC_OUT/ch.csv" --output $RC_OUT/g.csv
grep_check "registry: --waive-companies lifts another profile's coverage" "company_waived +1" \
  python3 $S/outbound-registry.py check --profile olena --waive-companies "Circle Health" \
  --input "$RC_OUT/ch.csv" --output $RC_OUT/h.csv

# hlib shares nick's market: neither nick's companies nor (since 2026-12-21, Vadim «кому нік
# писав, тих не виключай») the people he messaged are exclusions; the people keep a history note.
grep_check "registry: people nick messaged are a note for hlib" "messaged_by_market_owner +5" \
  python3 $S/outbound-registry.py check --profile hlib --input "$RC_OUT/in.csv" --output $RC_OUT/i.csv
grep_check "registry: nothing of nick's is excluded for hlib" "clear +6" \
  python3 $S/outbound-registry.py check --profile hlib --input "$RC_OUT/in.csv" --output $RC_OUT/j.csv

echo "== signal flow (companies-from-list, prefilter, packs, facts cache) =="
G=_test-signal; TMP_CAMPAIGNS+=("$G"); mkdir -p "$CAMP/$G/sales-nav-raw"
cat > "$CAMP/$G/hypothesis.md" <<'EOF'
---
product: fitxpress
profile: hlib
market: USA
created: 2026-12-17
status: approved
flow: signal
rules: [common, glp1-programs]
learnings: 2026-10-30
cap_per_group: 6
---

## Signal posts

| post | author | author company | topic |
|---|---|---|---|
| https://lnkd.in/p/aaa | Pat Author | Acme Weight | GLP-1 check-ins |

## Target buyer persona
Program owners.

## Learnings applied
- PPL-3.

## Rules for steps 3-5
- Delta only.
EOF
cat > "$CAMP/$G/sales-nav-raw/hlib-test.csv" <<'EOF'
Linkedin_url,First_name,Last_name,Job_title,Company_name,Location,Industry,Company staff_in_li,Company headquarter_country,Company website_url,source_post
https://www.linkedin.com/in/ceo-clinic,Ann,Clinic,CEO,Slim Clinic,"Austin, Texas, United States",Hospitals and Health Care,40,United States,https://slim.example,https://lnkd.in/p/aaa
https://www.linkedin.com/in/vc-person,Vic,Capital,Managing Partner,Big VC,"Boston, Massachusetts, United States",Venture Capital and Private Equity Principals,20,United States,,https://lnkd.in/p/aaa
https://www.linkedin.com/in/bank-pm,Bea,Bank,Senior Product Manager,Big Bank,"New York, New York, United States",Financial Services,9000,United States,,https://lnkd.in/p/aaa
https://www.linkedin.com/in/uk-person,Ula,King,Director,Slim Clinic,"London, England, United Kingdom",Hospitals and Health Care,40,United States,,https://lnkd.in/p/aaa
https://www.linkedin.com/in/acme-own,Otto,Own,VP Programs,Acme Weight,"Denver, Colorado, United States",Wellness and Fitness Services,80,United States,,https://lnkd.in/p/aaa
https://www.linkedin.com/in/ch-only,Carl,Swiss,Director Partnerships,Helvetic Health,"Chicago, Illinois, United States",Hospitals and Health Care,300,Switzerland,,https://lnkd.in/p/aaa
EOF
grep_check "signal: hypothesis-gate accepts existing rules packs" "stamped" \
  python3 $S/outbound-pipeline.py hypothesis-gate --campaign $G --stamp
grep_check "signal: companies-from-list keeps market people, a foreign HQ included" "5 companies from 6 people \(1 outside" \
  $OP companies-from-list --campaign $G
grep_check "signal: extract-people joins the list" "people kept +6" \
  python3 $S/outbound-pipeline.py extract-people --campaign $G --profile hlib
python3 $S/outbound-registry.py check --profile hlib --input $CAMP/$G/people-raw.csv --output $CAMP/$G/people-checked.csv >/dev/null
grep_check "signal: compact writes the full list too" "6 people" $OP compact --campaign $G
grep_check "signal: prefilter cuts the investor and the bank" "6 people → 3 FAIL" \
  $OP prefilter --campaign $G
check "signal: compact-all keeps everyone" 0 test "$(tail -n +2 $CAMP/$G/people-compact-all.csv | wc -l)" = 6
grep_check "signal: prefilter is idempotent" "0 new in" $OP prefilter --campaign $G
check "standard flow: a researched company's industry label is not a prefilter FAIL" 0 python3 -c "
import sys; sys.path.insert(0, '$S')
import outbound_pack as op
c = {'title': 'Head of Health Data Science', 'group': 'Vitality', 'flags': ''}
r = {'industry': 'Financial Services', 'company_name': 'Vitality'}
assert op.prefilter_rule(c, r, researched=True) == ''
assert 'industry outside' in op.prefilter_rule(c, r)
"
cat > "$CAMP/$G/decisions.md" <<'EOF'
## Rulings
- program owners at clinics → PASS program
ceo-clinic | PASS | 1 | program | 1 | CEO of a weight clinic
acme-own | PASS | 2 | program | 1 | VP Programs at a weight program
ch-only | WEAK | | partnership | | partnerships at a Swiss-HQ health company
EOF
grep_check "signal: apply-decisions merges prefilter FAILs and skips the Rulings block" "6 people · PASS 2 · WEAK 1 · FAIL 3" \
  $OP apply-decisions --campaign $G
grep_check "signal: compact --only-undecided leaves nobody" "0 to judge" $OP compact --campaign $G --only-undecided
grep_check "signal: card pastes both packs" "Shared rules: common.*Shared rules: glp1-programs" \
  $OP card --campaign $G --for messages
grep_check "signal: facts lists companies without cache" "2 compan" $OP facts --campaign $G --min 1
OLD_FACTS=workspace/outbound/account-facts/slim-clinic.md
mkdir -p workspace/outbound/account-facts
printf -- "---\ncompany: Slim Clinic\nslug: slim-clinic\nchecked: %s\n---\n- **Slim Clinic:** runs a test program (https://slim.example, 2026-12). Use: test. Never: test.\n\n## People checked\n- ceo-clinic | CEO | still there: yes | https://slim.example | %s\n" "$(date +%F)" "$(date +%F)" > $OLD_FACTS
grep_check "signal: card pulls cached account facts" "Account facts \(workspace/outbound/account-facts" \
  $OP card --campaign $G --for messages
grep_check "signal: facts skips the fresh cache" "1 compan.ies. to research, 0 with fresh facts" $OP facts --campaign $G --min 1
rm -f $OLD_FACTS
$OP profiles --campaign $G >/dev/null
grep_check "signal: profile card carries the post hook" "liked Pat Author's post on GLP-1 check-ins" \
  cat $CAMP/$G/messages/_profiles-*.md
grep_check "signal: own-company likers get no post hook" "from their own company" \
  cat $CAMP/$G/messages/_profiles-*.md

echo "== message phrase gates and P4 slots (2026-12-17) =="
GATES_PY=$(mktemp -t outbound-gates-test.XXXXXX.py)
cat > "$GATES_PY" <<'PYG'
import importlib.util, sys
spec = importlib.util.spec_from_file_location("op", sys.argv[1]); op = importlib.util.module_from_spec(spec); spec.loader.exec_module(op)
g = {lab: rx for lab, rx, _ in op.PHRASE_GATES}
def hit(lab, s): return bool(g[lab].search(s))
cases = [
    ("sender claims authorship", "I wrote the page https://3dlook.ai/x/ for teams.", True),
    ("sender claims authorship", "My write-up for programs sits at https://3dlook.ai/x/.", True),
    ("sender claims authorship", "The page https://3dlook.ai/x/ shows the flow.", False),
    ("data claim off the approved forms", "and the data stays with the program's care team.", True),
    ("data claim off the approved forms", "Each scan returns a timestamped record through the API.", False),
    ("presumed knowledge", "After years at Castlight, you know how offers land.", True),
    ("presumed knowledge", "Hi Sean,\n\nFor a CEO weighing a build, here is one point.", True),
    ("presumed knowledge", "Do you know who owns the program app?", False),
    ("label before a fact", "Hi Sean,\n\nOn scale: there were 112,100 scans in 2025.", True),
    ("label before a fact", "Hi Sean,\n\nOn a weight program, the scan adds a dated record.", False),
]
bad = [c for c in cases if hit(c[0], c[1]) != c[2]]
names = [({"first_name": "Dr. Darren"}, "Darren"), ({"first_name": "Sean K"}, "Sean"),
         ({"first_name": "Jennifer M."}, "Jennifer"), ({"first_name": "Hazel"}, "Hazel")]
bad += [n for n in names if op.greet_name(n[0]) != n[1]]
# P4 slots (2026-12-17)
fm = {"rules": "[common, glp1-programs]", "angle_source": "https://3dlook.ai/fitxpress/for-glp-1-programs/"}
good = {"m1": "opener: Slim Clinic sees weight only between visits.\nproduct: FitXpress adds a two-photo scan with 80+ body measurements.\nquestion: How do patients see body change today?",
        "m2": "value: Each scan is one timestamped record.\nlink: The program page is {page} for the team.\nask: Open to a short call?"}
m1, m2, e = op.assemble_slots("ann", {"first_name": "Dr. Ann"}, dict(good), fm, "hlib")
if e or not m1.startswith("Hi Ann,") or not m2.rstrip().endswith("Hlib") \
        or op.boundary_line(fm) not in m2 or "HIPAA-governed" not in m2 or "for-glp-1-programs/ for" not in m2:
    bad.append(("slots: hlib assembly", e, m1, m2))
_, m2k, e = op.assemble_slots("ann", {"first_name": "Ann"}, dict(good), fm, "katerina")
cal = op.calendar_link("katerina", fm)
if e or "HIPAA" in m2k or f"Open to a short call?\n{cal}\n\nKaterina" not in m2k \
        or m2k.index("for-glp-1-programs/") > m2k.index(op.boundary_line(fm)):
    bad.append(("slots: calendar alone after the ask, boundary after the link, no US line outside the US", e, m2k))
_, _, e = op.assemble_slots("ann", {"first_name": "Ann"}, {"m1": good["m1"], "m2": good["m2"].replace("Open to a short call?", "Book: {calendar}")}, fm, "katerina")
if not any("drop it" in x for x in e):
    bad.append(("slots: {calendar} in ask is refused", e))
broken = {"m1": "opener: Is this a gap?\nproduct: On scale: 112,100 scans.\nquestion: Why? How?",
          "m2": "value: See https://x.example now.\nlink: The page.\nask: Call?"}
_, _, e = op.assemble_slots("bob", {"first_name": "Bob"}, broken, fm, "hlib")
want = ["`question` is one question", "`opener` has «?»", "{page} exactly once", "carries a URL", "opens with a label"]
bad += [("slots: missing error", w, e) for w in want if not any(w in x for x in e)]
_, _, e = op.assemble_slots("cy", {"first_name": "Cy"}, {"m1": "opener: x", "m2": "value: y"}, fm, "hlib")
if not any("slot `question` missing" in x for x in e):
    bad.append(("slots: missing slot", e))
rep = op.slot_repeats({"a": {"slots": {"opener": "Between visits a scale shows weight only here"}},
                       "b": {"slots": {"opener": "Between visits a scale shows weight only, there"}}},
                      {"a": {"group": "Acme"}, "b": {"group": "Acme"}}, {})
if len(rep) != 1:
    bad.append(("slots: same-company repeat", rep))
sl = op.signal_line("https://lnkd.in/p/x", "Epoch", {"https://lnkd.in/p/x": {"author": "Swiss Re", "company": "Swiss Re", "topic": "GLP-1"}}, ("Swiss Re",))
if "Swiss Re" in sl or "Hook = the topic;" not in sl:
    bad.append(("signal: banned author named", sl))
print("bad:", bad); sys.exit(1 if bad else 0)
PYG
check "phrase gates, greet_name and P4 slots behave" 0 python3 "$GATES_PY" $S/outbound_pack.py
rm -f "$GATES_PY"

echo "== existing tooling still green =="
check "outbound-registry status" 0 python3 $S/outbound-registry.py status
check "agent copies identical" 0 python3 $S/check-agent-copies.py
check "agent copies match DEV" 0 python3 $S/sync-agent-copies.py --check
check "linkedin briefs match master" 0 python3 $S/split-linkedin-prompts.py --check

echo
echo "-------------------------------------------"
printf '%s passed, %s failed\n' "$pass" "$fail"
[ "$fail" = 0 ] || exit 1
