#!/usr/bin/env python3
"""Run the P2-A controls D1 to D11 on the page. Needs git, playwright and Chrome or Chromium.

    python3 tests/p2/download_controls.py --source INFINITYTWO_CLONE --register RLT_CLONE [--browser PATH] [--site DIR] [--only ID,ID] [--out FILE]

--source and --register go to the phase 1 controls (D9). P2_A=PASS needs every D control in controls.json.
"""
import argparse, http.server, json, re, shutil, subprocess, sys, tempfile, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright

H = Path(__file__).resolve().parent; ROOT = H.parent.parent
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for x in ("source", "register", "browser", "only", "out"): p.add_argument("--" + x)
p.add_argument("--site", default=str(ROOT)); A = p.parse_args(); SITE = Path(A.site).resolve()
FILES = ["index.html", "app.js", "records.js", "style.css", "records/index.json", "records/rlt-rl-001bd.json"]
KEY = "sister.workspace.preview.v1"
EX, WANT = json.loads((H / "example-workspace.json").read_text()), (H / "example-draft.json").read_bytes()
FORMAT = {"format", "workspace", "reading_labels", "points"}
CONTROLS = {}
control = lambda f: CONTROLS.setdefault(f.__name__, f)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


class Page:
    """The site with one stored workspace, open at its workspace view."""
    def __init__(self, ws=None, width=1280, height=900): self.ws, self.size = EX if ws is None else ws, (width, height)
    def __enter__(self):
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(SITE))); threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/"; self.context = BROWSER.new_context(viewport={"width": self.size[0], "height": self.size[1]}, accept_downloads=True)
        g = self.page = self.context.new_page(); g.set_default_timeout(5000); self.asked = []; self.noise = []
        self.context.on("request", lambda r: self.asked.append(r.url)); g.on("console", lambda m: self.noise.append(m.text) if m.type == "error" else None); g.on("pageerror", lambda e: self.noise.append(str(e)))
        self.context.route(lambda u: not u.startswith((self.url, "blob:")), lambda r: r.abort())
        g.goto(self.url); g.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(self.ws)]); g.goto(self.url + "#workspace"); g.reload(); g.wait_for_selector("#workspace:not([hidden])"); return self
    def __exit__(self, *a): self.context.close(); self.server.shutdown()
    def open(self, identity=False):
        self.page.click("#draft"); self.page.wait_for_selector("#draftPanel:not([hidden])")
        if identity: self.page.check("#withIdentity")
        return self.page.evaluate("document.getElementById('draftText').textContent")
    def save(self):
        with self.page.expect_download() as d: self.page.click("#saveDraft")
        self.name = d.value.suggested_filename; return Path(d.value.path()).read_bytes()


def ws(**k): return {**json.loads(json.dumps(EX)), **k}


@control
def D1():
    with Page() as s:
        s.open(); b = s.save(); assert b == WANT, b.decode(); assert not s.noise, s.noise
    with Page() as s:       # a second save, and one after a reload, give the same bytes
        s.open(); assert s.save() == s.save() == WANT; s.page.reload(); s.open(); assert s.save() == WANT


@control
def D2():
    odd = ['a "quote" and \\ backslash', "line\nbreak\r\nand\ttab", "🛹👩‍🔬 é e\u0301", "שלום \u202eabc\u202c", "<script>window.hit=1</script><img src=x onerror=window.hit=1>", "\u2028\u2029 \u0001 null \\ud800", "</pre>"]
    w = ws(name=odd[0], source=odd[4], rows=[{"id": f"r{i}", "name": t, "spec": t[::-1] if i == 3 else t} for i, t in enumerate(odd)])
    with Page(w) as s:
        s.open(); d = json.loads(s.save()); assert [(x["name"], x["specification"]) for x in d["points"]] == [(r["name"], r["spec"]) for r in w["rows"]] and d["workspace"] == {k: w[k] for k in ("id", "name", "source")}
        assert s.page.evaluate("window.hit") is None and s.page.locator("#draftPanel img, #draftPanel script").count() == 0


@control
def D3():
    with Page() as s:
        t = s.open(); assert not s.page.is_checked("#withIdentity"); b = s.save().decode()
        for x in (t, b): assert EX["did"] not in x and EX["handle"] not in x and "identity" not in x
        s.page.check("#withIdentity"); s.page.click("#cancelDraft"); assert EX["did"] not in s.open() and not s.page.is_checked("#withIdentity"), "the choice was kept"
    with Page(ws(did="", handle="")) as s: s.open(); assert not s.page.is_visible("#withIdentity")


@control
def D4():
    with Page() as s:
        s.open(identity=True); d = json.loads(s.save()); assert set(d) == FORMAT | {"declared_identity"} and d["declared_identity"] == {"did": EX["did"], "handle": EX["handle"], "ownership": "unauthenticated"}
        s.page.uncheck("#withIdentity"); assert s.save() == WANT


@control
def D5():
    for identity in (False, True):
        with Page() as s:
            t = s.open(identity); assert s.save().decode() == t; seen = s.page.inner_text("#draftText"); assert seen.split() == t.split()
            facts = s.page.inner_text("#draftFacts"); assert s.name in facts and f"{len(t.encode())} bytes" in facts, facts
            assert s.page.is_visible("#draftText") and s.page.evaluate("getComputedStyle(document.getElementById('draftText')).overflowY") == "auto"


@control
def D6():
    with Page() as s:
        stored = s.page.evaluate("JSON.stringify(localStorage)"); n = len(s.asked); s.open(identity=True); s.save(); s.page.wait_for_timeout(500)
        assert all(u.startswith("blob:") for u in s.asked[n:]), s.asked[n:]; assert s.page.evaluate("JSON.stringify(localStorage)") == stored and s.context.cookies() == []


@control
def D7():
    row = lambda i, n=1: {"id": f"id{i}", "name": "n" * n, "spec": "s"}
    big = [{"id": f"id{i}", "name": "ü" * 160, "spec": "ü" * 1000} for i in range(130)]
    for rows, ok, word in [([], False, "Add a reading point"), ([row(i) for i in range(200)], True, ""), ([row(i) for i in range(201)], False, "201"), (big, False, "256 KiB"), ([{"id": "x", "name": "bad \ud800", "spec": "s"}], False, "damaged character")]:
        with Page(ws(rows=rows)) as s:
            assert s.page.is_enabled("#draft") == ok, (len(rows), word); why = s.page.inner_text("#draftWhy") if not ok else ""; assert word in why, why
            if ok: s.open(); assert len(json.loads(s.save())["points"]) == 200
    with Page(ws(rows=[])) as s:
        s.page.click("#add"); s.page.fill("#rowName", "a"); s.page.fill("#rowSpec", "b"); s.page.click("#addForm button.primary"); assert s.page.is_enabled("#draft"); s.open(); s.page.click("#add"); s.page.fill("#rowName", "c"); s.page.fill("#rowSpec", "d"); s.page.click("#addForm button.primary")
        assert not s.page.is_visible("#draftPanel"), "an outdated preview stayed open"; s.open(); assert len(json.loads(s.save())["points"]) == 2


@control
def D8():
    for n, i in [("../../etc/passwd", EX["id"]), ("CON", "../a/b\\c.exe"), ("a\nb", ""), ("ü 🛹", "<x>")]:
        with Page(ws(name=n, id=i)) as s: s.open(); s.save(); assert re.fullmatch(r"sister-draft-[A-Za-z0-9]{1,9}\.json", s.name), s.name
    with Page() as s: s.open(); s.save(); assert s.name == "sister-draft-3f0c2b7e.json"


@control
def D9():
    r = subprocess.run([sys.executable, str(ROOT / "tests/controls.py"), "--source", A.source, "--register", A.register, "--site", str(SITE), *(["--browser", A.browser] if A.browser else [])], capture_output=True, text=True)
    assert "26 of 26" in r.stdout and "SISTER_P1=PASS" in r.stdout, r.stdout[-800:] + r.stderr[-300:]
    live = "976a9510f668eb8cd97a475b3ee348571f19a986"
    for f in ["records/index.json", "records/rlt-rl-001bd.json", "records.js"]:
        assert (SITE / f).read_bytes() == subprocess.run(["git", "-C", str(ROOT), "show", f"{live}:{f}"], capture_output=True, check=True).stdout, f


@control
def D10():
    long = ws(rows=EX["rows"] + [{"id": "l", "name": "w" * 160, "spec": "s" * 400}])
    for width in (320, 360, 390, 700, 701, 860, 861, 1280):
        with Page(long, width, 800) as s:
            g = s.page; assert g.evaluate("document.documentElement.scrollWidth<=innerWidth") and g.evaluate("(()=>{const t=document.querySelector('.tablewrap');return t.scrollWidth<=t.clientWidth})()"), f"sideways scrolling at {width}"
            cells = g.evaluate("""[...document.querySelectorAll('#rows tr')].map(r=>[...r.children].map(c=>{const b=c.getBoundingClientRect();return [c.dataset.label,c.textContent,b.left>=0&&b.right<=innerWidth&&b.width>40&&b.height>10,getComputedStyle(c,'::before').content]}))""")
            assert [[c[1] for c in r] for r in cells] == [[r["name"], r["spec"], "Draft", "—"] for r in long["rows"]] and all(c[2] for r in cells for c in r), (width, cells)
            head = g.get_by_role("columnheader"); assert head.count() == 4 and g.get_by_role("row").count() == 4 and g.get_by_role("cell").count() == 12
            if width <= 860: assert all(c[3].strip('"') == c[0] or "attr(" in c[3] for r in cells for c in r), cells[0]
            else: assert all(h.is_visible() for h in head.all())
            s.open(True); assert g.evaluate("document.documentElement.scrollWidth<=innerWidth"), f"panel at {width}"


@control
def D11():
    with Page() as s:
        s.open(True); d = json.loads(s.save()); assert d["reading_labels"] == ["Vague", "Nonfiction"]
        keys = set(); walk = lambda v: [keys.add(k) or walk(x) for k, x in v.items()] if isinstance(v, dict) else [walk(x) for x in v] if isinstance(v, list) else None; walk(d)
        assert keys == FORMAT | {"declared_identity", "id", "name", "source", "specification", "did", "handle", "ownership"}, keys
        panel = s.page.inner_text("#draftPanel").replace(s.page.inner_text("#draftText"), ""); assert not re.search(r"\b(registered|verified|proved|passed|accepted|valid|status|checked)\b", panel, re.I), panel
        assert "holds no result" in panel and "no evidence" in panel
    with Page(ws(admission={"fiction": True, "nonfiction": False})) as s: s.open(); assert json.loads(s.save())["reading_labels"] == ["Fiction"]


roster = [i for i, c in json.loads((H / "controls.json").read_text())["controls"].items() if c["step"] == "P2-A"]; assert set(CONTROLS) == set(roster), set(CONTROLS) ^ set(roster)
rows = {}
with sync_playwright() as pw:
    BROWSER = pw.chromium.launch(**({"executable_path": A.browser} if A.browser else {})); version = BROWSER.version
    for i in roster:
        if A.only and i not in A.only.split(","): rows[i] = {"result": "NOT_RUN"}; continue
        try: CONTROLS[i](); rows[i] = {"result": "PASS"}
        except Exception as e: rows[i] = {"result": "FAIL", "note": f"{type(e).__name__}: {e}"[:500]}
        print(f"{i:4}{rows[i]['result']:8}{rows[i].get('note', '')}")
    BROWSER.close()
r = [v["result"] for v in rows.values()]; v = "FAIL" if "FAIL" in r else "INCOMPLETE" if "NOT_RUN" in r else "PASS"; print(f"{r.count('PASS')} of {len(r)}\nP2_A={v}")
if A.out: Path(A.out).write_text(json.dumps({"verdict": v, "browser": version, "controls": rows}, indent=1, ensure_ascii=False) + "\n")
sys.exit(v != "PASS")
