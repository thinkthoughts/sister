#!/usr/bin/env python3
"""Check the live sister.now against a commit, from any machine: python3 tests/live.py --commit 40_HEX [--browser PATH] [--shots DIR] [--out FILE]

Reads the site over HTTPS and uses it in a fresh browser profile at desktop and phone size. Handle lookups are answered here, so
Bluesky receives nothing. Uses the proxy in HTTPS_PROXY when there is one.
"""
import argparse, hashlib, json, os, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent.parent
p = argparse.ArgumentParser(); [p.add_argument("--" + x) for x in ("commit", "browser", "shots", "out", "quantum")]; p.add_argument("--trust-proxy", action="store_true", help="accept the proxy's certificate in the browser; curl still checks it")
A = p.parse_args()
URL = "https://sister.now/"
FILES = ["index.html", "app.js", "records.js", "style.css", "records/index.json", "records/rlt-rl-001bd.json"]
sha = lambda b: hashlib.sha256(b).hexdigest()
at = lambda f: subprocess.run(["git", "-C", str(R), "show", f"{A.commit}:{f}"], capture_output=True, check=True).stdout
want = dict(re.findall(r'^add_header (\S+) "(.*)" always;$', at("tools/sister-headers.conf").decode(), re.M))
rows = {}


def get(url):
    r = subprocess.run(["curl", "-sS", "-m", "30", "--suppress-connect-headers", "-D", "/dev/stderr", url], capture_output=True)
    head = r.stderr.decode().replace("\r", "").strip().split("\n\n")[-1].split("\n")
    return int(head[0].split()[1]), {k.lower(): v.strip() for k, _, v in (x.partition(":") for x in head[1:])}, r.stdout


class NotRun(Exception):
    pass


def check(name):
    def go(f):
        try:
            rows[name] = {"result": "PASS", "note": f()}
        except NotRun as e:
            rows[name] = {"result": "NOT_RUN", "note": str(e)}
        except Exception as e:
            rows[name] = {"result": "FAIL", "note": f"{type(e).__name__}: {e}"[:400]}
        print(f"{rows[name]['result']}  {name}: {rows[name]['note']}")
    return go


@check("files")
def _():
    got = {}
    for f in ["", *FILES]:
        s, h, b = get(URL + f); assert s == 200 and b == at(f or "index.html"), (f, s, sha(b)); got[f or "/"] = sha(b)
    return got


@check("headers")
def _():
    for f in ["", *FILES, "no-such-page"]:
        s, h, b = get(URL + f)
        for k, v in want.items(): assert h.get(k.lower()) == v, (f, k, h.get(k.lower()))
    return want


@check("plain http and www")
def _():
    s, h, _ = get("http://sister.now/"); assert s == 301 and h["location"] == URL; s, h, b = get("https://www.sister.now/"); assert s == 200 and b == at("index.html") and h.get("x-frame-options") == "DENY"
    return "http redirects to https; www serves the same page and headers"


@check("quantum.sister.now")
def _():
    s, h, b = get("https://quantum.sister.now/"); assert s == 200 and not [k for k in want if k.lower() in h] and (not A.quantum or sha(b) == A.quantum), (s, sha(b))
    return f"page {sha(b)}, last changed {h.get('last-modified')}, none of the five headers"


rec = json.loads(at("records/rlt-rl-001bd.json"))


@check("source links")
def _():
    out = []
    for u in [rec["acceptance"]["source"], rec["links"]["publication"], rec["links"]["replay"]]:
        r = subprocess.run(["curl", "-sSL", "-m", "30", "-w", "\n%{http_code}", u], capture_output=True, text=True); body, _, code = r.stdout.rpartition("\n"); out.append([u, code or r.stderr])
        if code == "403" and "not enabled for this session" in body: raise NotRun(f"this network refuses {u}; open it elsewhere")
    assert all(c == "200" for _, c in out), out
    return out


with sync_playwright() as pw:
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    b = pw.chromium.launch(**({"executable_path": A.browser} if A.browser else {}), **({"proxy": {"server": proxy}} if proxy else {}))
    for name, w, h, phone in [("desktop", 1280, 900, False), ("mobile", 390, 844, True)]:
        c = b.new_context(viewport={"width": w, "height": h}, is_mobile=phone, has_touch=phone, device_scale_factor=2 if phone else 1, ignore_https_errors=A.trust_proxy)
        asked, noise = [], []
        c.on("request", lambda r: asked.append(r.url)); c.route("https://public.api.bsky.app/**", lambda r: r.fulfill(status=200, headers={"access-control-allow-origin": "*"}, content_type="application/json", body='{"did":"did:plc:livecheck"}'))
        g = c.new_page(); g.set_default_timeout(15000); g.on("console", lambda m: noise.append(m.text) if m.type in ("error", "warning") else None); g.on("pageerror", lambda e: noise.append(str(e)))
        fits = lambda: g.evaluate("document.documentElement.scrollWidth<=innerWidth")

        @check(f"{name}: record")
        def _():
            g.goto(URL + "#evidence"); g.wait_for_selector(".card"); t = g.inner_text("#evidence"); i = rec["identity"]
            for x in [rec["acceptance"]["state"], "Recorded result. This page ran no checker.", "PASS · 12 of 12 checks PASS", "Independent replay on a separate machine", rec["run"]["date"], rec["claim"], rec["credit"], rec["expected_rejections"], *rec["scope"], i["candidate"], i["publication"], i["archive_sha256"], i["manifest_sha256"]]: assert x in t, x
            assert fits(), "sideways scrolling"
            if A.shots: g.screenshot(path=f"{A.shots}/live-{name}-evidence.png", full_page=True)
            g.click("summary"); d = g.inner_text("#record details"); assert all(f"{k['id']}: {k['outcome']}. {k['text']}" in d for k in rec["run"]["checks"]) and fits()
            assert [a.get_attribute("href") for a in g.locator("#record a").all()] == [rec["acceptance"]["source"], rec["links"]["publication"], rec["links"]["replay"]]
            assert g.evaluate("localStorage.length") == 0 and all(u.startswith(URL) for u in asked), asked
            return f"complete at {w} px, 12 stage descriptions, storage empty, {len(asked)} requests, all to sister.now"

        @check(f"{name}: workspace")
        def _():
            g.goto(URL + "#home"); assert not g.locator("a[href*='127.0.0.1']").count(); g.fill("#entryName", "Live check"); g.fill("#entryDid", "@example.test"); g.click("#enter"); g.wait_for_selector("#workspace:not([hidden])")
            wid = g.inner_text("#workspaceId"); assert "did:plc:livecheck" in g.inner_text("#didDisplay") and "Ownership not authenticated" in g.inner_text("#didDisplay")
            g.click("#add"); g.fill("#rowName", "row"); g.fill("#rowSpec", "spec"); g.click("#addForm button.primary"); assert [x.inner_text() for x in g.locator("#rows td").all()] == ["row", "spec", "Draft", "—"]
            g.click("#customize"); g.fill("#name", "Renamed"); g.fill("#source", "doi:test"); g.click("#customForm button.primary"); g.reload(); t = g.inner_text("#workspace"); assert all(x in t for x in ["Renamed", "doi:test", wid, "Draft"]) and fits(), t
            for v in ["Prove", "Audit", "Compare", "Reading points", "System"]: g.click(f"nav >> text={v}"); assert "This site runs no checker" in g.inner_text("#other")
            g.click("nav >> text=Evidence"); g.wait_for_selector(".card"); g.go_back(); assert g.is_visible("#workspace")
            if A.shots: g.screenshot(path=f"{A.shots}/live-{name}-workspace.png", full_page=True)
            g.click(".brand"); g.click("#clear"); assert g.evaluate("localStorage.length") == 0; g.reload(); assert g.is_visible("#entrance") and g.input_value("#entryName") == ""
            assert not [x for x in noise if "404" not in x], noise
            return "enter, add, customize, reload, views, back and clear all work; no console errors" + ("" if not noise else f" except {noise}")
        c.close()
    version = b.version; b.close()
seen = {r["result"] for r in rows.values()}; v = "FAIL" if "FAIL" in seen else "INCOMPLETE" if "NOT_RUN" in seen else "PASS"; print(f"LIVE_CHECK={v}")
if A.out: Path(A.out).write_text(json.dumps({"verdict": v, "checked": datetime.now(timezone.utc).isoformat(timespec="seconds"), "commit": A.commit, "browser": version, "checks": rows}, indent=1, ensure_ascii=False) + "\n")
sys.exit(v != "PASS")
