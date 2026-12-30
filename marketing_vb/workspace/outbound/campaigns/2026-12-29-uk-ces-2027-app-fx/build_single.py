#!/usr/bin/env python3
"""CES 2027 single-message campaigns (Katerina, FX + MT siblings of 2026-12-29).

Vadim 2026-12-29: «давай кампанії тепер з 1 одного повідомлення так як часу вже нема».
One message per person, built from one template per segment. Nobody writes texts per person:
the templates are the CES app text approved on 2026-12-22 (messages/app-text.md of the 12-22
campaigns) with the generic product sentence replaced by the segment's pain and fix, in the
words of the 12-22 hypothesis lanes.

    python3 build_single.py            # checks + writes both campaign folders
    python3 build_single.py --check    # checks only

Writes per campaign: decisions-single.md, messages-single.md (review), closelyhq-import.csv
(standard columns, message_2 empty) and closelyhq-import-call-only.csv (the same people with
the call-only text, for anyone who accepts after the booth closes).
"""
import csv, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FX, MT = "2026-12-29-uk-ces-2027-app-fx", "2026-12-29-uk-ces-2027-app-mt"
LINK = "https://3dlook.ai/meet-us/"
CAP = 900

BOOTH_FX = ("Would you like to meet me at booth 55630, Digital Health area, Venetian Expo, January 6 to 9, "
            "for 15 minutes and a live body scan on a smartphone?")
CALL_FX = "If you are not in Las Vegas or have no free time there, any date works for a 15-minute call."
OPEN_FX = "We will both be at CES 2027, and I have {company} in mind."

# The middle paragraph per segment: the pain (about the method), then the fix.
MID = {
    # approved verbatim, messages/app-text.md variant A (2026-12-22)
    "general": ("FitXpress turns two phone photos into 80+ body measurements and body composition estimates, "
                "inside a company's own app through an SDK or API."),
    "platform": ("Health platforms usually get body data as a typed weight, or not at all. FitXpress adds it from "
                 "two phone photos inside your own app, through an SDK or API: 80+ body measurements, body "
                 "composition estimates and a 3D model, with one timestamped record per scan."),
    "care": ("Between visits, a care team sees what a patient types or a connected scale sends; waist and body "
             "composition wait for the next visit. With FitXpress, a patient takes two photos at home on a phone, "
             "and the care team reviews one record: 80+ body measurements, body composition estimates and BMI. "
             "FitXpress is not a medical device."),
    "trials": ("In multi-site studies, different staff take body measurements at different sites, and between "
               "site visits there are none. FitXpress captures them from two phone photos, at home or at the "
               "site: 80+ body measurements and body composition estimates, with one timestamped record per scan "
               "through the API into a study sponsor's systems. FitXpress is not a medical device."),
    "fitness": ("Connected fitness logs every session and load; body change between training blocks is a scale "
                "weight or nothing. FitXpress adds a two-photo scan to your app through an SDK: 80+ body "
                "measurements, body composition estimates and a 3D model with side-by-side progress."),
}
# approved verbatim, variant B (referral)
MID_REF = ("With two phone photos, FitXpress returns 80+ body measurements and body composition estimates. "
           "A company adds it to its own app through an SDK or API.")
BOOTH_REF = ("Could we meet at booth 55630, Digital Health area, Venetian Expo, January 6 to 9, for 15 minutes "
             "and a live body scan on a smartphone?")
CALL_REF = ("If you are busy or not in Las Vegas, any date works for a 15-minute call. If {owner} is the better "
            "person, please point me their way.")

# Mobile Tailor: approved text of the 12-22 MT sibling (messages/app-text.md, January 4 to 7)
MT_OPEN = {"mt": "I'm CEO of 3DLOOK, writing about sizing at {company}. We will both be at CES 2027.",
           "mt-partner": ("I'm CEO of 3DLOOK, writing about sizing for the fashion brands {company} works with. "
                          "We will both be at CES 2027.")}
MT_MID = ("Our product, Mobile Tailor, takes 2 photos on a person's own phone and returns 80+ body measurements "
          "and a 3D model to support sizing before a garment is made or shipped.")
MT_BOOTH = "Could we meet at booth 55630 at the Venetian Expo, January 6 to 9, where you can try a scan on a phone?"
MT_CALL = "If another date is easier, I'm glad to set up a call:"

# person_id (LinkedIn slug, lower case) -> (decision, template, company in copy, first name, extra, reason)
P = {
    # ---- FX, batch 2026-12-21
    "aritulla": ("IN", "platform", "Elo Health", "Ari", "", "CEO and co-founder; personalized nutrition programs"),
    "soroosh-aidun": ("IN", "referral", "Amgen", "Soroosh", "a colleague in clinical development or digital health",
                      "product marketing at a pharma sponsor, so a referral; no therapy area in copy"),
    "samantha-gonzales-26833689": ("IN", "referral", "USAA", "Samantha", "someone working on life insurance applications",
                                   "product management, line of business unknown, so a referral"),
    "svaddiraju": ("OUT", "", "Medtronic", "Sagar", "", "engineering director, business unit unknown"),
    "yingzhangwg13": ("IN", "general", "Bayer", "Ying", "", "head of business development and licensing, consumer health"),
    "marcusneeson": ("OUT", "", "HealthBeacon", "Marcus", "", "registry: Katerina already works HealthBeacon (12-22 campaign)"),
    "bella-schacher": ("IN", "general", "BioAro", "Bella", "", "business growth role at a precision health company; not in Apollo"),
    "kurt-tamaru-m-d-0276468": ("IN", "general", "OneRoom Health", "Kurt", "", "CEO per the CES app; what OneRoom Health does is not confirmed on the web (Apollo lists Indigenous Pact), so the generic text"),
    "lisa-terkel-appleby": ("OUT", "", "Ahold Delhaize USA", "Lisa", "", "agency partnerships, not pharmacy or health"),
    "dr-steve-hinkey-3a95607": ("HOLD", "", "Aware Wellness", "Steve", "", "what the company does could not be established"),
    "kaehouhui": ("OUT", "", "Kineability", "Kae Hou", "", "camera-based motion analysis, adjacent to our own technology"),
    # ---- FX, batch 2026-12-28
    "ekaterinita": ("IN", "general", "Dexcom", "Ekaterina", "", "innovation lead"),
    "jaramilla": ("IN", "referral", "iFIT", "Frankie", "someone on your product team",
                  "VP of global procurement, so a referral; Nick's coverage waived for CES"),
    "richard-roberts-32bb0537": ("IN", "general", "Labcorp", "Richard", "", "VP of enterprise strategy"),
    "lizreardon4": ("IN", "platform", "b.well Connected Health", "Liz", "", "principal, healthcare interoperability"),
    "sucheshnapatil": ("IN", "general", "MobilityZ Health", "Sucheshna", "", "founder and CEO, musculoskeletal digital health"),
    "blakeschwendiman": ("IN", "platform", "Humetrix", "Blake", "", "CTO, consumer health apps"),
    "drtwyman": ("IN", "care", "Apollo Cardiology", "Michael", "", "owner of a preventive cardiology practice"),
    "daniellewatson73": ("IN", "general", "Revieve", "Danielle", "", "senior global director, business development; partner"),
    "kiara-honma-00991a125": ("IN", "general", "Click Therapeutics", "Kiara", "", "business development"),
    "brajkarnikar": ("IN", "general", "Haleon", "Bikash", "", "innovation ecosystem lead"),
    "jeffrey-liou-a01a115": ("HOLD", "", "Somnoslim", "Jeffrey", "", "what the company does could not be established"),
    "srinichandupatla": ("IN", "general", "BlueSemi", "Srini", "", "chief strategy officer (EYVA metabolic health tracker and app)"),
    # ---- FX, wide pass 2026-12-29
    "amirkalali": ("IN", "trials", "DTRA", "Amir", "", "co-chair and founder of the Decentralized Trials & Research Alliance"),
    "oscar-chang1": ("IN", "fitness", "Tonal", "Oscar", "", "strategy and corporate development; Nick's coverage waived for CES"),
    "solmazhajmohammadi": ("IN", "fitness", "Peloton", "Solmaz", "", "senior AI manager per the CES app (Apollo shows an earlier employer); Nick's coverage of Peloton waived for CES"),
    "sean-bina-01892295": ("IN", "platform", "Epic", "Sean", "", "VP of access and patient experience"),
    "amanda-ducach": ("HOLD", "", "EmaEQ", "Amanda", "", "women's health AI that covers pregnancy; the scan is never offered in pregnancy"),
    "vimala-nandula-045b0822": ("IN", "care", "AdventHealth", "Vimala", "", "strategic innovation at a health system"),
    "drhiteshmehta": ("OUT", "", "Shepherd Center", "Hitesh", "", "spinal cord and brain injury rehabilitation; the scan is never offered to people with physical disabilities"),
    # ---- MT
    "keydesign": ("IN", "mt", "Teslasuit", "George", "", "CEO, smart clothing"),
    "noemie-harnois": ("IN", "mt", "Le Bon Marché", "Noemie", "a colleague on your e-commerce team", "web project manager at a luxury department store, so a referral"),
    "antoniadumitriu": ("IN", "mt-partner", "Irisphera", "Antonia", "", "co-founder and CEO; styling and try-on tools for fashion brands"),
    "razvan-encea": ("IN", "mt-partner", "Irisphera", "Razvan", "", "head of product"),
    "sujith-agashe-4a89714": ("IN", "mt", "Flipkart", "Sujith", "", "vice president at a marketplace with a large apparel business, function unknown"),
    "stewartsmith11": ("IN", "mt-partner", "Global-e", "Stewart", "", "managing director; e-commerce platform for fashion brands"),
}


# person_id -> title for the import file, where the CES app is newer than Apollo
TITLE = {"solmazhajmohammadi": "Senior AI Manager"}


def message(tpl: str, company: str, first: str, extra: str, call_only: bool = False) -> str:
    hi = f"Hi {first},"
    if tpl in ("mt", "mt-partner"):
        opener = MT_OPEN[tpl].format(company=company)
        if call_only:
            opener = opener.replace(" We will both be at CES 2027.", "")
            ask = "Would a call be useful for your team?" + (f" If {extra} is the better person, please point me their way." if extra else "")
            return "\n\n".join([hi, opener, MT_MID, ask,
                                f"You can pick a time here:\n{LINK}", "Katerina"])
        booth = MT_BOOTH + (f" If {extra} is the better person, please point me their way." if extra else "")
        return "\n\n".join([hi, opener, MT_MID, booth, f"{MT_CALL}\n{LINK}", "Katerina"])
    if call_only:
        mid = MID_REF if tpl == "referral" else MID[tpl]
        ask = "Would a 15-minute call on a date that suits you be useful?"
        if tpl == "referral":
            ask += f" If {extra} is the better person, please point me their way."
        return "\n\n".join([hi, f"I have {company} in mind.", mid, ask, f"{LINK}\nKaterina"])
    if tpl == "referral":
        return "\n\n".join([hi, f"We will both be at CES 2027, and I have something for {company}.", MID_REF,
                            BOOTH_REF, CALL_REF.format(owner=extra), f"{LINK}\nKaterina"])
    return "\n\n".join([hi, OPEN_FX.format(company=company), MID[tpl], BOOTH_FX, CALL_FX, f"{LINK}\nKaterina"])


def banned_terms(cdir: Path) -> list[str]:
    fm = (cdir / "hypothesis.md").read_text(encoding="utf-8").split("---", 2)[1]
    m = re.search(r"(?m)^banned_terms:\s*\[(.*)\]\s*$", fm)
    return [t.strip() for t in m.group(1).split(",") if t.strip()]


def check(pid: str, text: str, banned: list[str], call_only: bool) -> list[str]:
    errs = []
    if len(text) > CAP:
        errs.append(f"{pid}: {len(text)} characters, over {CAP}")
    for t in banned:
        if re.search(rf"(?<![A-Za-z0-9]){re.escape(t)}(?![A-Za-z0-9])", text, re.I):
            errs.append(f"{pid}: banned term «{t}»")
    if re.search(r"[{}\[\]]", text):
        errs.append(f"{pid}: an unfilled slot")
    if text.count("?") != 1:
        errs.append(f"{pid}: {text.count('?')} question marks, expected 1")
    lines = text.strip().split("\n")
    if lines[-1] != "Katerina":
        errs.append(f"{pid}: the last line is not the signature")
    if LINK not in lines[-2:] and LINK not in lines[-3:]:
        errs.append(f"{pid}: the link is not at the end")
    if text.count("http") != 1:
        errs.append(f"{pid}: more than one link")
    if not call_only and "55630" not in text:
        errs.append(f"{pid}: no booth number")
    if re.search(r"[–—]", text):
        errs.append(f"{pid}: a dash")
    return errs


def main() -> int:
    only_check = "--check" in sys.argv
    errs, seen = [], set()
    for slug in (FX, MT):
        cdir = ROOT / slug
        banned = banned_terms(cdir)
        people = list(csv.DictReader(open(cdir / "people-checked.csv", encoding="utf-8")))
        rows, rows_call, review, dec = [], [], [], []
        for r in people:
            pid = r["person_id"].lower()
            if pid not in P:
                errs.append(f"{pid}: no decision in build_single.py")
                continue
            seen.add(pid)
            d, tpl, company, first, extra, reason = P[pid]
            if r.get("exclusion_flag") == "EXCLUDE" and d == "IN" and "waived" not in reason:
                errs.append(f"{pid}: registry says EXCLUDE ({r.get('exclusion_reason')}) but the decision is IN")
            dec.append(f"{pid} | {d} | {tpl or '-'} | {r['full_name']}, {r['title']}, {company} | {reason}")
            if d != "IN":
                continue
            text, text_call = message(tpl, company, first, extra), message(tpl, company, first, extra, True)
            errs += check(pid, text, banned, False) + check(pid + " (call-only)", text_call, banned, True)
            base = {"first_name": r["first_name"], "last_name": r["last_name"],
                    "linkedin_url": r["person_linkedin_url"], "company": company, "title": TITLE.get(pid, r["title"]),
                    "email": "", "connection_note": ""}
            rows.append({**base, "message_1": text, "message_2": ""})
            rows_call.append({**base, "message_1": text_call, "message_2": ""})
            review.append(f"## {r['full_name']}, {r['title']}, {company}\n\ntemplate `{tpl}`, {len(text)} characters\n\n```\n{text}\n```\n")
        if only_check:
            continue
        cols = ["first_name", "last_name", "linkedin_url", "company", "title", "email", "connection_note",
                "message_1", "message_2"]
        for name, data in (("closelyhq-import.csv", rows), ("closelyhq-import-call-only.csv", rows_call)):
            with open(cdir / name, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=cols)
                w.writeheader()
                w.writerows(data)
        (cdir / "messages-single.md").write_text(
            f"# Single message per person: {slug}\n\nBuilt by build_single.py. {len(rows)} people.\n\n" + "\n".join(review),
            encoding="utf-8")
        (cdir / "decisions-single.md").write_text(
            f"# Decisions: {slug}\n\nperson_id | decision | template | who | reason\n\n" + "\n".join(dec) + "\n",
            encoding="utf-8")
        print(f"{slug}: IN {len(rows)}, not IN {len(dec) - len(rows)}")
    for pid in set(P) - seen:
        errs.append(f"{pid}: in build_single.py but not in people-checked.csv")
    for e in errs:
        print("✗", e)
    print("checks:", "FAILED" if errs else "ok")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
