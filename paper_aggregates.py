#!/usr/bin/env python3
"""paper_aggregates.py - aggregate tables for "The Cost of Being Found" (v2). READ-ONLY.

Runs on both servers (python3, standard library only):
  the listed MCP server and the unlisted control host (no MCP).
Reads Apache combined access logs (plain, .gz or .tar.gz) and, where there is one, the MCP JSON-RPC log
(TSV: time, ip, method, key, outcome, id, user agent, detail). Writes one Markdown report and one JSON file of the same
numbers. Changes nothing, and prints NO addresses, NO query strings, NO OAuth values, NO question text: every source
address is reduced to a salted hash held in memory only (the salt is random per run and never written).

Usage:
  python3 paper_aggregates.py --label listed_host --out ~/listed_host \
      --mcp-log '/var/www/html/logs/mcp.log*' /var/www/requests.log* /var/www/save-req*-26.log*
  python3 paper_aggregates.py --label control_host --out ~/control_host \
      /var/www/requests-10-01-26.txt.gz /var/www/requests.log
Options: --listed 2026-08-12T17:25 (listing time, UTC)  --end YYYY-MM-DD (last day; default the last complete day)
"""
import argparse, collections, datetime as dt, glob, gzip, hashlib, io, json, math, os, re, secrets, statistics, sys, tarfile

MON = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}
LINE = re.compile(r'^(\S+) \S+ \S+ \[(\d\d)/(\w{3})/(\d{4}):(\d\d):(\d\d):(\d\d) ([+-]\d{4})\] "(\S+) (\S+)[^"]*" (\d{3}) (\S+)(?: "([^"]*)" "([^"]*)")?')
EXCLUDE = {x.strip() for x in os.environ.get("PAPER_EXCLUDE", "").split(",") if x.strip()}   # the operator's own and the server's addresses (comma-separated, never published)
SALT = secrets.token_bytes(16)


def hid(ip):
    return hashlib.sha256(SALT + ip.encode()).hexdigest()[:16]


# ── classes of request (path only; the query string is matched but never printed) ────────────────────────────────────
MCP_PATH = re.compile(r'^/(?:mcp|sse|messages|a2a|api/mcp|v1/mcp|rpc/mcp)(?:[/?]|$)', re.I)
MCP_OURS = re.compile(r'^/mcp(?:/directory)?/?(?:\?|$)')
HOSTILE = [
    ("env_secrets", re.compile(r'(?:\.env\b|\.aws/|/credentials|\.git/|\.DS_Store|id_rsa|\bsecrets?\.(?:json|ya?ml|txt)|config\.(?:json|ya?ml)|wp-config\.php)', re.I)),
    ("vite_devserver", re.compile(r'(?:/@fs/|/@vite|/@id/|/node_modules/|[?&](?:raw|import|url|inline)(?:[&=]|$))', re.I)),
    ("cve_2026_39364", re.compile(r'(?:\.env|\.crt|\.pem|\.key)[^?]*\?(?:[^ ]*&)?(?:raw|import&raw|import&url&inline)\b', re.I)),
    ("traversal", re.compile(r'(?:\.\./|%2e%2e|\.\.%2f|%252e%252e|\.\.\\)', re.I)),
    ("wordpress", re.compile(r'(?:wp-(?:login|admin|content|includes|json)|xmlrpc\.php)', re.I)),
    ("php_probe", re.compile(r'(?:phpinfo|phpunit|eval-stdin|/cgi-bin/|shell\.php|/(?:alfa|wso|c99|r57)\.php)', re.I)),
    ("admin_infra", re.compile(r'(?:/actuator|/server-status|/solr/|/jenkins|/manager/html|/boaform|/HNAP1|/geoserver|/owa/|/wsuscontent|/rdweb)', re.I)),
    ("backup_dump", re.compile(r'\.(?:zip|tar|tgz|gz|sql|bak|rar|7z)(?:\?|$)', re.I)),
]
PRM = re.compile(r'^/\.well-known/oauth-protected-resource', re.I)
ASM = re.compile(r'^/\.well-known/(?:oauth-authorization-server|openid-configuration)|^/mcp/\.well-known/(?:oauth-authorization-server|openid-configuration)', re.I)
REG = re.compile(r'^/(?:oauth/)?(?:register|registration)(?:[/?]|$)', re.I)
AUTHZ = re.compile(r'^/(?:oauth/)?authorize(?:[/?]|$)', re.I)
TOKEN = re.compile(r'^/(?:oauth/)?token(?:[/?]|$)', re.I)
AGENT_DISC = re.compile(r'^/(?:\.well-known/(?:mcp|agent|agent-card|ai-plugin|x402|ai-catalog)|mcp\.json|llms(?:-full)?\.txt)', re.I)

# ── who: the first product token of the user agent ("mcpbeat/0.1 (+https...)" -> "mcpbeat") ─────────────────────────
VENDORS = re.compile(r'(Googlebot|bingbot|GPTBot|OAI-SearchBot|ChatGPT-User|ClaudeBot|Claude-User|Claude-SearchBot|anthropic-ai|PerplexityBot|'
                     r'Perplexity-User|Bytespider|Amazonbot|Applebot|meta-externalagent|facebookexternalhit|YandexBot|Baiduspider|'
                     r'DuckDuckBot|CCBot|Diffbot|SemrushBot|AhrefsBot|MJ12bot|DotBot|PetalBot|Sogou|Censys|zgrab|Nuclei|masscan|'
                     r'Expanse|Palo Alto|InternetMeasurement|Infrawatch|mcpbeat|SentinelOracle|Glama|Smithery|PulseMCP|python-httpx|'
                     r'python-requests|Go-http-client|node|undici|Bun|axios|curl|okhttp|Java)', re.I)


def ua_token(ua):
    ua = (ua or "-").strip()
    if not ua or ua == "-":
        return "(none)"
    m = re.match(r'Mozilla/5\.0 \(compatible; ([A-Za-z0-9._ -]+?)[/;)]', ua)
    if m:
        return m.group(1).strip()[:40]
    m = re.search(r'\b(Googlebot|bingbot|GPTBot|ClaudeBot|Claude-User|ChatGPT-User|OAI-SearchBot|PerplexityBot|Applebot|Bytespider|'
                  r'Amazonbot|meta-externalagent|HeadlessChrome|Cursor-[A-Za-z]+)\b', ua)
    if m:
        return m.group(1)
    if ua.startswith("Mozilla/"):
        return "(browser)"
    m = re.match(r'([A-Za-z0-9._@+-]+)', ua)
    return (m.group(1) if m else ua[:20])[:40]


def client_class(name):
    n = name.lower()
    if re.search(r'claude|chatgpt|openai|cursor|gemini|muse|copilot|grok|perplexity|windsurf|cline|goose|vscode|zed', n):
        return "assistant / IDE"
    if re.search(r'beat|monitor|liveness|uptime|prob|watch|check|status|radar|sentinel|observer|health|audit|verif|score|grade|trust|rated', n):
        return "monitor / scorer"
    if re.search(r'registry|index|directory|catalog|glama|smithery|pulse|crawl|bot|spider|scan|survey|collector|discover|agents', n):
        return "registry / crawler"
    if re.search(r'httpx|requests|aiohttp|node|undici|axios|go-http|okhttp|curl|bun|rmcp|mcp-remote|sdk|fastmcp|java|python|typescript|rust|deno', n):
        return "library / SDK"
    return "other"


def open_any(path):
    """Yield text lines from a plain, .gz, or .tar.gz file (every member of a tar)."""
    if path.endswith((".tar.gz", ".tgz")):
        with tarfile.open(path, "r:gz") as t:
            for m in t:
                if m.isfile():
                    f = t.extractfile(m)
                    if f:
                        for l in io.TextIOWrapper(f, encoding="utf-8", errors="replace"):
                            yield l
        return
    op = gzip.open if path.endswith(".gz") else open
    try:
        with op(path, "rt", encoding="utf-8", errors="replace") as f:
            for l in f:
                yield l
    except OSError as e:
        print(f"  skipped {path}: {e}", file=sys.stderr)


def ts_apache(m):
    d, mo, y, H, M, S, z = m.group(2), m.group(3), m.group(4), m.group(5), m.group(6), m.group(7), m.group(8)
    t = dt.datetime(int(y), MON[mo], int(d), int(H), int(M), int(S))
    off = (int(z[1:3]) * 60 + int(z[3:5])) * (1 if z[0] == "+" else -1)
    return t - dt.timedelta(minutes=off)                                  # UTC, naive


def linreg(ys):
    n = len(ys)
    if n < 3:
        return None
    xs = list(range(n)); mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    syy = sum((y - my) ** 2 for y in ys)
    b = sxy / sxx if sxx else 0.0
    r2 = (sxy * sxy) / (sxx * syy) if sxx and syy else 0.0
    return {"days": n, "slope_per_day": round(b, 3), "intercept": round(my - b * mx, 2), "r2": round(r2, 4), "mean": round(my, 2)}


def pct(a, b):
    return f"{(100.0 * a / b):.1f}%" if b else "-"


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mcp-log", default="")
    ap.add_argument("--listed", default="2026-08-12T17:25")
    ap.add_argument("--end", default="")
    a = ap.parse_args()
    L = dt.datetime.fromisoformat(a.listed)

    files = sorted({f for g in a.files for f in (glob.glob(os.path.expanduser(g)) or [g]) if os.path.isfile(f)})
    mfiles = sorted({f for g in a.mcp_log.split() for f in glob.glob(os.path.expanduser(g)) if os.path.isfile(f)}) if a.mcp_log else []
    print(f"reading {len(files)} access logs, {len(mfiles)} MCP logs", file=sys.stderr)

    # ── pass 1: access logs ───────────────────────────────────────────────────────────────────────────────────────────
    # Overlapping archives (2026-08 and 2026-08b, a saved copy and the live file) repeat lines; one file also repeats
    # identical lines legitimately (two POSTs in the same second). A line counts once per occurrence within a file,
    # and a later file adds only the occurrences beyond what an earlier file already had.
    seen = {}; dup = 0; bad = 0; nlines = 0
    day_req = collections.Counter(); day_mcp = collections.Counter(); day_src = collections.defaultdict(set)
    day_mcp_src = collections.defaultdict(set)
    first = last = None
    cls_day = collections.defaultdict(collections.Counter); cls_src = collections.defaultdict(set)
    cls_month = collections.defaultdict(collections.Counter)
    tok_mcp = collections.Counter(); tok_mcp_src = collections.defaultdict(set); tok_maxb = collections.Counter()
    tok_small = collections.Counter(); tok_oauth = collections.Counter()
    mcp_sizes_small = 0; mcp_sizes_all = 0
    get405 = collections.Counter(); get405_src = collections.defaultdict(set); get405_month = collections.Counter()
    funnel = collections.defaultdict(set)              # step -> sources
    src_tokens = collections.defaultdict(set)          # source -> vendor tokens it wore
    src_hostile = set(); hostile_tok = collections.Counter()
    blind_probe_tok = collections.Counter(); blind_probe_month = collections.Counter(); blind_probe_src = set()
    poll = collections.defaultdict(list)               # (token) -> times of /mcp requests (mcpbeat, SentinelOracle)
    for fn in files:
        n0 = nlines; here = collections.Counter()
        for line in open_any(fn):
            m = LINE.match(line)
            if not m:
                bad += 1; continue
            h = hashlib.blake2b(line.encode("utf-8", "replace"), digest_size=8).digest()
            here[h] += 1
            if here[h] <= seen.get(h, 0):
                dup += 1; continue
            nlines += 1
            ip = m.group(1)
            if ip in EXCLUDE:
                continue
            t = ts_apache(m)
            meth, url, st, sz = m.group(9), m.group(10), int(m.group(11)), m.group(12)
            ua = m.group(14) or "-"
            path = url.split("?", 1)[0]
            s = hid(ip); d = t.date(); mon = t.strftime("%Y-%m")
            first = t if first is None or t < first else first
            last = t if last is None or t > last else last
            day_req[d] += 1; day_src[d].add(s)
            tok = ua_token(ua)
            vm = VENDORS.search(ua)
            if vm:
                src_tokens[s].add(vm.group(1).lower())
            nb = int(sz) if sz.isdigit() else 0
            is_mcp = bool(MCP_PATH.match(path))
            if is_mcp:
                day_mcp[d] += 1; day_mcp_src[d].add(s)
                cls_day["mcp_endpoint"][d] += 1; cls_src["mcp_endpoint"].add(s); cls_month["mcp_endpoint"][mon] += 1
                if meth == "POST":
                    cls_day["post_mcp"][d] += 1; cls_src["post_mcp"].add(s); cls_month["post_mcp"][mon] += 1
                if MCP_OURS.match(url) and t >= L:
                    tok_mcp[tok] += 1; tok_mcp_src[tok].add(s); tok_maxb[tok] = max(tok_maxb[tok], nb)
                    mcp_sizes_all += 1
                    if nb <= 4096:
                        mcp_sizes_small += 1; tok_small[tok] += 1
                    if re.search(r'mcpbeat|sentineloracle', tok, re.I):
                        poll[tok].append((s, t))
                if meth == "GET" and st == 405:
                    get405[tok] += 1; get405_src[tok].add(s); get405_month[mon] += 1
                if (not MCP_OURS.match(url) or st == 404) and ".well-known" not in path and "server-card" not in path:
                    # an MCP-shaped path this server never served (discovery files under /mcp/ count as discovery)
                    blind_probe_tok[tok] += 1; blind_probe_month[mon] += 1; blind_probe_src.add(s)
                funnel["1 /mcp request"].add(s)
                if st == 401:
                    funnel["2 401 or protected-resource metadata"].add(s)
            if PRM.match(path):
                funnel["2 401 or protected-resource metadata"].add(s); tok_oauth[tok] += 1
                cls_day["oauth_discovery"][d] += 1; cls_src["oauth_discovery"].add(s); cls_month["oauth_discovery"][mon] += 1
            elif ASM.match(path):
                funnel["3 authorization-server metadata"].add(s); tok_oauth[tok] += 1
                cls_day["oauth_discovery"][d] += 1; cls_src["oauth_discovery"].add(s); cls_month["oauth_discovery"][mon] += 1
            elif REG.match(path):
                funnel["4 client registration"].add(s); tok_oauth[tok] += 1
            elif AUTHZ.match(path):
                funnel["5 authorize"].add(s); tok_oauth[tok] += 1
            elif TOKEN.match(path):
                funnel["6 token"].add(s); tok_oauth[tok] += 1
            if AGENT_DISC.match(path):
                cls_day["agent_discovery"][d] += 1; cls_src["agent_discovery"].add(s); cls_month["agent_discovery"][mon] += 1
            hit = False
            for name, rx in HOSTILE:
                if rx.search(url):
                    cls_day[name][d] += 1; cls_src[name].add(s); cls_month[name][mon] += 1; hit = True
            if hit:
                src_hostile.add(s); hostile_tok[tok] += 1
        for h, c in here.items():
            if c > seen.get(h, 0):
                seen[h] = c
        print(f"  {os.path.basename(fn)}: {nlines - n0} new lines", file=sys.stderr)

    if first is None:
        print("no log lines read", file=sys.stderr); sys.exit(1)
    end = dt.date.fromisoformat(a.end) if a.end else (last.date() - dt.timedelta(days=1))
    days_all = [first.date() + dt.timedelta(days=i) for i in range((end - first.date()).days + 1)]
    post = [d for d in days_all if d > L.date()]
    pre = [d for d in days_all if d < L.date() and day_req[d]]        # only days the pre-listing logs cover
    nd_post = len(post) or 1

    # ── pass 2: MCP JSON-RPC log ──────────────────────────────────────────────────────────────────────────────────────
    meth = collections.Counter(); meth_month = collections.defaultdict(collections.Counter)
    call_out = collections.Counter(); caller = collections.Counter(); unk = collections.Counter(); unk_days = collections.defaultdict(set)
    unk_src = collections.defaultdict(set)
    disc_ua = collections.Counter(); clients = collections.Counter(); client_src = collections.defaultdict(set)
    client_lines = collections.Counter(); client_calls = collections.Counter()
    ua_client = {}
    mseen = {}; mlines = 0
    daily_go = collections.Counter()
    STD = {"initialize", "tools/list", "tools/call", "resources/list", "prompts/list", "resources/templates/list",
           "notifications/initialized", "server/discover", "ping", "resources/read", "prompts/get", "completion/complete",
           "logging/setLevel", "notifications/cancelled"}
    for fn in mfiles:
        mhere = collections.Counter()
        for line in open_any(fn):
            p = line.rstrip("\n").split("\t")
            if len(p) < 7:
                continue
            h = hashlib.blake2b(line.encode(), digest_size=8).digest()
            mhere[h] += 1
            if mhere[h] <= mseen.get(h, 0):
                continue
            try:
                t = dt.datetime.fromisoformat(p[0][:19])
            except ValueError:
                continue
            if t < L or t.date() > end or p[1] in EXCLUDE:
                continue
            mlines += 1
            m_ = p[2][4:] if p[2].startswith("dir:") else p[2]
            out, ua = p[4], p[6]; s = hid(p[1]); mon = t.strftime("%Y-%m"); tok = ua_token(ua)
            det = p[7] if len(p) > 7 else ""
            cm = re.search(r'client=([^\s/]+)', det)
            if cm:
                ua_client[(s, tok)] = cm.group(1)[:40]
            name = ua_client.get((s, tok)) or tok
            clients[name] += 1; client_src[name].add(s)
            if m_ in STD:
                meth[m_] += 1; meth_month[mon][m_] += 1
            else:
                unk[m_[:40]] += 1; unk_days[m_[:40]].add(t.date()); unk_src[m_[:40]].add(s)
            if m_ == "server/discover":
                disc_ua[tok] += 1
            if m_ == "tools/call":
                call_out[out] += 1; caller[name] += 1; client_calls[name] += 1
                if tok == "Go-http-client" and t.strftime("%H:%M") in ("01:02", "01:03"):
                    daily_go[t.date()] += 1
        for h, c in mhere.items():
            if c > mseen.get(h, 0):
                mseen[h] = c

    # ── report ────────────────────────────────────────────────────────────────────────────────────────────────────────
    R = {"label": a.label, "listed_utc": L.isoformat(), "first_utc": first.isoformat(), "last_complete_day": end.isoformat(),
         "access_files": [os.path.basename(f) for f in files], "mcp_files": [os.path.basename(f) for f in mfiles],
         "lines_read": nlines, "duplicate_lines_dropped": dup, "unparsed_lines": bad}
    md = [f"# {a.label}: aggregates for \"The Cost of Being Found\" v2",
          f"Generated {dt.datetime.utcnow():%Y-%m-%d %H:%M} UTC. Listing {L:%Y-%m-%d %H:%M} UTC. Data {first:%Y-%m-%d} to {end} "
          f"(last complete day). {len(files)} access logs, {len(mfiles)} MCP logs; {len(seen):,} distinct lines "
          f"({dup:,} duplicates across overlapping archives dropped, {bad:,} unparsed: request-line timeouts and non-HTTP bytes). Owner and server addresses excluded. "
          "Sources are counted by salted hash; no address, query string or OAuth value is in this file."]

    # 1. overall
    mcp_post = sum(day_mcp[d] for d in post); mcp_pre = sum(day_mcp[d] for d in pre)
    R["s1"] = {"days_post": len(post), "days_pre_in_logs": len(pre), "requests_post": sum(day_req[d] for d in post),
               "mcp_requests_post": mcp_post, "mcp_per_day_post": round(mcp_post / nd_post, 2),
               "mcp_per_day_pre_in_logs": round(mcp_pre / len(pre), 2) if pre else None, "paper_baseline_per_day": 6.4}
    md += ["\n## 1. Window, totals, before and after", table(["", "value"], [
        ["days after the listing (to last complete day)", len(post)],
        ["requests after", f"{R['s1']['requests_post']:,}"],
        ["MCP-endpoint requests after", f"{mcp_post:,}"],
        ["MCP requests / day after", R["s1"]["mcp_per_day_post"]],
        ["MCP requests / day before, in these logs", R["s1"]["mcp_per_day_pre_in_logs"] if pre else "(no pre-listing logs)"],
        ["paper's pre-listing baseline", "6.4 / day"],
        ["ratio after / 6.4", round(mcp_post / nd_post / 6.4, 1)]])]
    weeks = collections.defaultdict(list)
    for d in post:
        weeks[(dt.datetime.combine(d, dt.time()) - dt.datetime.combine(L.date(), dt.time())).days // 7].append(d)
    rows = []
    for w in sorted(weeks):
        ds = weeks[w]; srcs = set().union(*(day_mcp_src[d] for d in ds))
        rows.append([w, f"{ds[0]}..{ds[-1]}", len(ds), f"{sum(day_req[d] for d in ds):,}", f"{sum(day_mcp[d] for d in ds):,}",
                     round(sum(day_mcp[d] for d in ds) / len(ds), 1), len(srcs)])
    R["s1"]["weeks"] = [dict(zip(["week", "dates", "days", "requests", "mcp", "mcp_per_day", "mcp_sources"], r[:7])) for r in rows]
    md += ["\nWeekly (week 0 starts on the listing day):", table(["week", "dates", "days", "requests", "MCP requests", "MCP/day", "MCP sources"], [r[:7] for r in rows])]
    ys = [day_mcp[d] for d in post]
    w05 = [day_mcp[d] for w in sorted(weeks) if w <= 5 for d in weeks[w]]
    w6n = [day_mcp[d] for w in sorted(weeks) if w >= 6 for d in weeks[w]]
    R["s1"]["regression"] = {"full": linreg(ys), "weeks_0_5": linreg(w05), "weeks_6_N": linreg(w6n)}
    md += ["\nDaily MCP requests, least-squares line against day number:",
           table(["span", "days", "mean/day", "slope/day", "R²"],
                 [[k, v["days"], v["mean"], v["slope_per_day"], v["r2"]] for k, v in R["s1"]["regression"].items() if v])]

    # 2. declared clients
    top = clients.most_common(15) if clients else [(k, v) for k, v in tok_mcp.most_common(15)]
    rows = []
    for name, n in top:
        toks = [t for t in tok_mcp if t.lower().startswith(name.lower()[:8])] or [name]
        maxb = max((tok_maxb[t] for t in toks), default=0)
        small = sum(tok_small[t] for t in toks); alln = sum(tok_mcp[t] for t in toks)
        rows.append([name, client_class(name), n, len(client_src.get(name, ())) or len(tok_mcp_src.get(name, ())),
                     maxb or "-", client_calls.get(name, 0), sum(tok_oauth[t] for t in toks), pct(small, alln) if alln else "-"])
    R["s2"] = {"top_clients": [dict(zip(["client", "class", "requests", "sources", "max_bytes", "tool_calls", "oauth_requests", "share_le_4096"], r)) for r in rows],
               "share_mcp_responses_le_4096": pct(mcp_sizes_small, mcp_sizes_all)}
    polls = {}
    for tok, v in poll.items():
        by = collections.defaultdict(list)
        for s, t in v:
            by[s].append(t)
        gaps = []
        for s, ts in by.items():
            ts.sort(); gaps += [(ts[i + 1] - ts[i]).total_seconds() for i in range(len(ts) - 1) if 0 < (ts[i + 1] - ts[i]).total_seconds() < 86400]
        if gaps:
            polls[tok] = {"requests": len(v), "sources": len(by), "median_gap_s": round(statistics.median(gaps)),
                          "per_day": round(len(v) / nd_post, 1)}
    R["s2"]["polling"] = polls
    md += ["\n## 2. Top 15 declared clients (initialize clientInfo name, else user-agent product)",
           table(["client", "class", "JSON-RPC requests", "sources", "max bytes", "tools/call", "OAuth requests", "≤4,096 B"], rows),
           f"\nShare of all MCP responses ≤ 4,096 bytes: {R['s2']['share_mcp_responses_le_4096']} of {mcp_sizes_all:,}.",
           "\nPolling:", table(["monitor", "requests", "sources", "median gap (s)", "per day"],
                               [[k, v["requests"], v["sources"], v["median_gap_s"], v["per_day"]] for k, v in polls.items()]) if polls else "(none seen)"]

    # 3. methods
    tl, tc = meth.get("tools/list", 0), meth.get("tools/call", 0)
    R["s3"] = {"methods": dict(meth), "tools_list_to_call": round(tl / tc, 1) if tc else None, "tools_call_outcomes": dict(call_out),
               "top_callers": caller.most_common(3), "daily_0102_go_client_days": len(daily_go)}
    order = ["initialize", "tools/list", "tools/call", "resources/list", "prompts/list", "resources/templates/list",
             "notifications/initialized", "server/discover", "ping"]
    md += ["\n## 3. JSON-RPC methods", table(["method", "requests"], [[k, f"{meth.get(k, 0):,}"] for k in order] +
                                              [["other standard", sum(v for k, v in meth.items() if k not in order)],
                                               ["not in the spec (all)", sum(unk.values())]]),
           f"\ntools/list : tools/call = {R['s3']['tools_list_to_call']} : 1.",
           table(["tools/call outcome", "count"], call_out.most_common()),
           table(["top tools/call callers", "calls"], caller.most_common(3)),
           f"\nDaily 01:02 UTC Go-http-client tools/call: seen on {len(daily_go)} days."]

    # 4. server/discover vs initialize by month
    rows = [[mo, meth_month[mo].get("server/discover", 0), meth_month[mo].get("initialize", 0),
             pct(meth_month[mo].get("server/discover", 0), meth_month[mo].get("initialize", 0))] for mo in sorted(meth_month)]
    rec = [(k, v, len(unk_days[k]), len(unk_src[k])) for k, v in unk.most_common() if len(unk_days[k]) >= 2][:15]
    R["s4"] = {"by_month": rows, "discover_top_ua": disc_ua.most_common(10), "recurring_unknown": rec}
    md += ["\n## 4. server/discover against initialize, by month",
           table(["month", "server/discover", "initialize", "discover / initialize"], rows),
           table(["top server/discover user agents", "requests"], disc_ua.most_common(10)),
           "\nRecurring methods not in the spec (seen on 2+ days):",
           table(["method", "requests", "days", "sources"], rec) if rec else "(none)"]

    # 5. RFC 9728 funnel, GET to POST-only /mcp
    steps = sorted(funnel)
    s1 = funnel.get("1 /mcp request", set())
    R["s5"] = {"funnel_sources": {k: len(funnel[k]) for k in steps}, "funnel_after_mcp": {k: len(funnel[k] & s1) for k in steps}, "get_405_total": sum(get405.values()),
               "get_405_by_month": dict(sorted(get405_month.items())), "get_405_top": get405.most_common(10)}
    md += ["\n## 5. RFC 9728 discovery funnel (distinct sources reaching each step)",
           table(["step", "sources (any)", "of those, also made an MCP request", "share of step 1"],
                 [[k, len(funnel[k]), len(funnel[k] & s1), pct(len(funnel[k] & s1), len(s1))] for k in steps]),
           f"\nGET to the POST-only MCP endpoint answered 405: {sum(get405.values()):,}.",
           table(["month", "GET 405"], sorted(get405_month.items())),
           table(["user agent", "GET 405", "sources"], [[k, v, len(get405_src[k])] for k, v in get405.most_common(10)]),
           f"\nnode: {sum(v for k, v in get405.items() if k.lower() == 'node')}, Bun: {sum(v for k, v in get405.items() if k.lower() == 'bun')}."]

    # 6. UA dispersion, hostile requests, blind MCP probes
    multi = {s: v for s, v in src_tokens.items() if len(v) >= 2}
    dist = collections.Counter(min(len(v), 6) for v in multi.values())
    combos = collections.Counter(" + ".join(sorted(v)[:4]) for v in multi.values())
    hostile_rows = [[n, sum(cls_day[n].values()), round(sum(cls_day[n][d] for d in post) / nd_post, 2), len(cls_src[n])] for n, _ in HOSTILE]
    R["s6"] = {"sources_with_2plus_vendor_identities": len(multi), "identities_distribution": dict(sorted(dist.items())),
               "top_combinations": combos.most_common(10), "hostile": hostile_rows, "hostile_sources": len(src_hostile),
               "blind_mcp_probes": {"requests": sum(blind_probe_tok.values()), "sources": len(blind_probe_src),
                                    "by_month": dict(sorted(blind_probe_month.items())), "top": blind_probe_tok.most_common(10)}}
    md += ["\n## 6. User-agent dispersion and hostile requests",
           f"Sources wearing 2+ different vendor identities (crawler, scanner or client names): {len(multi):,}.",
           table(["identities", "sources"], [[("6+" if k == 6 else k), v] for k, v in sorted(dist.items())]),
           table(["identity combination (first 4)", "sources"], combos.most_common(10)),
           "\nHostile requests by class:", table(["class", "requests", "per day after listing", "sources"], hostile_rows),
           f"\nSources sending any hostile request: {len(src_hostile):,}.",
           table(["hostile user agent", "requests"], hostile_tok.most_common(10)),
           f"\nMCP-shaped requests to paths this server never served (blind probes): {sum(blind_probe_tok.values()):,} from {len(blind_probe_src):,} sources.",
           table(["month", "blind probes"], sorted(blind_probe_month.items())),
           table(["probe user agent", "requests"], blind_probe_tok.most_common(10))]

    # 7. per-day classes by month (for the side-by-side with the other server)
    mons = sorted({m for c in cls_month.values() for m in c})
    ndays_mon = collections.Counter(d.strftime("%Y-%m") for d in days_all)
    names = ["mcp_endpoint", "post_mcp", "oauth_discovery", "agent_discovery"] + [n for n, _ in HOSTILE]
    R["s7"] = {n: {mo: round(cls_month[n][mo] / ndays_mon[mo], 2) if ndays_mon[mo] else 0 for mo in mons} for n in names}
    R["s7_sources"] = {n: len(cls_src[n]) for n in names}
    md += ["\n## 7. Requests per day by class and month (compare with the other server)",
           table(["class"] + mons + ["sources"], [[n] + [R["s7"][n].get(mo, 0) for mo in mons] + [len(cls_src[n])] for n in names])]

    out = os.path.expanduser(a.out)
    open(out + ".md", "w").write("\n".join(md) + "\n")
    json.dump(R, open(out + ".json", "w"), indent=1, default=str)
    print(f"wrote {out}.md and {out}.json")


if __name__ == "__main__":
    main()
