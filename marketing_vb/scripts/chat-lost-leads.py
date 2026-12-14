#!/usr/bin/env python3
"""chat-lost-leads.py: find AI-chat visitors who typed an email that never became a HubSpot contact.

WHY THIS EXISTS
---------------
The site chat runs on the HubSpot Customer Agent «3DLOOK Assistant» since 2026-12-03. A lead can
end without a contact: the agent says «Thank you. Our team will get back to you…» but nothing is
saved, and the conversation stays in the inbox as «Unknown Visitor». Vadim chose a daily check
instead of asking for email up front.
- 2026-12-03..14, email capture «After answering the first question»: an email typed in the
  visitor's FIRST message was never captured (guidelines could not fix it, round 8).
- Since 2026-12-14, email capture «Don't ask for their email» (the automatic ask blocked answers
  until the visitor gave an email). The agent now collects the details itself when the visitor
  shows intent, and in 1 of 4 test leads it said the closing line without saving (round 12.1).

WHAT IT DOES
  run      AI-agent conversations from the last --hours (default 26). A conversation is a lost lead
           when a VISITOR message contains an email address and the conversation has no CONTACT
           associated. Conversations touched in the last 30 minutes are left for the next run.
           Each lost lead is posted to #inbound-leads with Olena and Vadim mentioned, once
           (state file). --dry-run prints instead of posting. --test-to CHANNEL posts there
           without mentions and without touching state.
  seed     mark every lost lead found now as already posted (used once, to skip test chats).
           After a test round that deletes its test contacts, mark only the test threads (visitor
           emails tca.3dlook.test+…) in the state file: `seed` would also swallow real lost leads.

STATE (outside the repo; the repo is public): ~/.hermes/.chat-lost-leads-state.json
Cron: daily 06:15 UTC. Silent when nothing is found.
Exit: 0 ok · 3 broken (oo, HubSpot or Slack failed; Telegram to Vadim with --notify-on-failure).
"""
from __future__ import annotations

import argparse
import datetime as _dt
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

MCP_URL = "https://mcp.hubspot.com/"
OO = shutil.which("oo") or str(Path.home() / ".local" / "bin" / "oo")
PIPE = Path(__file__).with_name("outbound-pipeline.py")
STATE = Path.home() / ".hermes" / ".chat-lost-leads-state.json"

PORTAL = 6014382
AI_AGENT_ID = 106015750           # «3DLOOK Assistant», the L-<id> of the Customer Agent
CHANNEL = "G01HHDDBMHV"           # #inbound-leads
MENTIONS = ["U0B7AM009QX", "U088T2XJ4MD"]   # Lena (Olena) Kudriavtseva, Vadim Bilan
SETTLE_MIN = 30
EMAIL = re.compile(r"[A-Za-z0-9._%+'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


class Broken(Exception):
    pass


def oo(args: list[str], timeout: int = 180) -> dict:
    if not Path(OO).exists():
        raise Broken(f"`oo` CLI not found (looked on PATH and at {OO})")
    try:
        proc = subprocess.run([OO, *args, "--json"], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise Broken(f"oo timed out after {timeout}s: {' '.join(args[:4])}")
    if proc.returncode != 0:
        raise Broken(f"oo exit {proc.returncode}: {(proc.stderr or proc.stdout).strip()[:500]}")
    try:
        return json.loads(proc.stdout)["data"]
    except (ValueError, KeyError):
        raise Broken(f"unexpected oo output: {proc.stdout[:500]}")


def mcp(tool: str, arguments: dict) -> dict:
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": tool, "arguments": arguments}}
    data = oo(["connector", "proxy", "hubspot", "--method", "POST", "--endpoint", MCP_URL,
               "--headers", json.dumps({"Content-Type": "application/json",
                                        "Accept": "application/json, text/event-stream"}),
               "--body", json.dumps(body)])
    rpc = data.get("data") or {}
    if "error" in rpc:
        raise Broken(f"MCP error: {json.dumps(rpc['error'])[:500]}")
    result = rpc.get("result") or {}
    text = "".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
    if result.get("isError"):
        raise Broken(f"{tool}: {text[:500]}")
    try:
        return json.loads(text)
    except ValueError:
        raise Broken(f"{tool}: not JSON: {text[:300]}")


def conversations(hours: int) -> list[dict]:
    start = (_dt.datetime.now(_dt.timezone.utc) - _dt.timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")
    out, after = [], None
    for _ in range(40):
        args = {"startTime": start, "assignedAgentId": AI_AGENT_ID, "maxConversations": 50,
                "messageLimit": 100, "includedMessages": "STANDARD", "messageDetail": "WITH_ROLE"}
        if after:
            args["after"] = after
        page = mcp("search_conversations", args)
        out.extend(page.get("results") or page.get("conversations") or [])
        after = page.get("nextPageAfter")
        if not after:
            return out
    raise Broken("search_conversations: more than 40 pages, stopping")


def contact_by_email(email: str) -> dict | None:
    page = mcp("search_crm_objects", {
        "objectType": "contacts", "limit": 1, "properties": ["email", "hubspot_owner_id", "createdate"],
        "filterGroups": [{"filters": [{"propertyName": "email", "operator": "EQ", "value": email}]}]})
    rows = page.get("results") or []
    return rows[0] if rows else None


def lost_leads(hours: int) -> list[dict]:
    now_ms = _dt.datetime.now(_dt.timezone.utc).timestamp() * 1000
    found = []
    for c in conversations(hours):
        if c.get("assignedAgentId") not in (AI_AGENT_ID, str(AI_AGENT_ID)):
            continue
        if any(o.get("objectType") == "CONTACT" for o in c.get("associatedObjects") or []):
            continue
        if now_ms - float(c.get("lastModifiedDate") or 0) < SETTLE_MIN * 60 * 1000:
            continue
        visitor = [m.get("text") or "" for m in c.get("messages") or [] if m.get("actorType") == "VISITOR"]
        emails = []
        for t in visitor:
            for e in EMAIL.findall(t):
                if e.lower() not in emails:
                    emails.append(e.lower())
        if not emails:
            continue
        # A contact created from this chat (after it started) means the lead was captured, even if
        # the conversation is not linked to it. An older contact stays in the report: the chat
        # request itself still reached nobody.
        start = _dt.datetime.fromtimestamp(float(c.get("createdDate") or 0) / 1000, _dt.timezone.utc)
        crm, captured = {}, False
        for e in emails:
            hit = contact_by_email(e)
            crm[e] = hit
            made = ((hit or {}).get("properties") or {}).get("createdate") or ""
            if hit and made and made >= (start - _dt.timedelta(minutes=1)).strftime("%Y-%m-%dT%H:%M:%S"):
                captured = True
        if captured:
            continue
        found.append({"threadId": str(c.get("threadId")), "created": c.get("createdDate"),
                      "emails": emails, "visitor": visitor, "crm": crm})
    return found


def render(lead: dict, mentions: bool) -> str:
    when = _dt.datetime.fromtimestamp(float(lead["created"]) / 1000, _dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    said = " / ".join(t.strip().replace("\n", " ") for t in lead["visitor"] if t.strip())
    if len(said) > 700:
        said = said[:700] + "…"
    crm = []
    for e in lead["emails"]:
        hit = lead["crm"].get(e)
        crm.append(f"{e}: older contact, chat not linked, https://app.hubspot.com/contacts/{PORTAL}/record/0-1/{hit.get('id')}"
                   if hit else f"{e}: no contact in HubSpot")
    head = "Lead from AI chat, contact NOT created"
    if mentions:
        head += " " + " ".join(f"<@{u}>" for u in MENTIONS)
    return "\n".join([
        head,
        f"Email: {', '.join(lead['emails'])}",
        f"Visitor wrote: {said}",
        f"Chat started: {when}",
        f"Conversation: https://app.hubspot.com/live-messages/{PORTAL}/inbox/{lead['threadId']}",
        "In CRM: " + " · ".join(crm),
    ])


def slack_post(channel: str, text: str) -> None:
    oo(["connector", "run", "slack", "-a", "post_message", "-d", json.dumps(
        {"channelId": channel, "text": text, "unfurlLinks": False, "unfurlMedia": False})])


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"posted": {}}


def save_state(state: dict) -> None:
    STATE.write_text(json.dumps(state, indent=1), encoding="utf-8")


def telegram(msg: str) -> None:
    try:
        spec = importlib.util.spec_from_file_location("outbound_pipeline", PIPE)
        op = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(op)
        op.telegram_send(msg)
    except Exception as e:  # noqa: BLE001 - a failed alert must not hide the original error
        print(f"telegram failed: {e}", file=sys.stderr)


def stamp() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def cmd_run(a) -> int:
    state = load_state()
    posted = state.setdefault("posted", {})
    leads = [l for l in lost_leads(a.hours) if a.test_to or l["threadId"] not in posted]
    if a.limit:
        leads = leads[:a.limit]
    print(f"{stamp()} run: {len(leads)} new lost lead(s)")
    for lead in leads:
        if a.dry_run:
            print(render(lead, mentions=True), "\n---")
            continue
        slack_post(a.test_to or CHANNEL, render(lead, mentions=not a.test_to))
        if not a.test_to:
            posted[lead["threadId"]] = stamp()
            save_state(state)
        print(f"posted thread {lead['threadId']}")
    return 0


def cmd_seed(a) -> int:
    state = load_state()
    posted = state.setdefault("posted", {})
    leads = lost_leads(a.hours)
    for lead in leads:
        posted.setdefault(lead["threadId"], "seed " + stamp())
        print(f"seeded thread {lead['threadId']} ({', '.join(lead['emails'])})")
    save_state(state)
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--hours", type=int, default=26)
    r.add_argument("--dry-run", action="store_true")
    r.add_argument("--test-to", metavar="CHANNEL")
    r.add_argument("--limit", type=int, default=0)
    r.add_argument("--notify-on-failure", action="store_true")
    s = sub.add_parser("seed")
    s.add_argument("--hours", type=int, default=48)
    s.add_argument("--notify-on-failure", action="store_true")
    a = p.parse_args(argv)
    try:
        return cmd_run(a) if a.cmd == "run" else cmd_seed(a)
    except Broken as e:
        print(f"{stamp()} BROKEN: {e}", file=sys.stderr)
        if a.notify_on_failure:
            telegram(f"chat-lost-leads.py broken: {e}")
        return 3


if __name__ == "__main__":
    sys.exit(main())
