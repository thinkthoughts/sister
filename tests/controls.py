#!/usr/bin/env python3
"""Run the SISTER-P1 controls. Needs git, Python 3.10+, the playwright package and Chrome or Chromium.

    python3 tests/controls.py --source INFINITYTWO_CLONE --register RLT_CLONE [--browser PATH] [--site DIR] [--only ID,ID] [--out FILE]

--site names another copy of the site, for the runs that must fail. All test records are made here and live in temporary folders.
SISTER_P1=PASS needs every id in controls.json. The page is served from 127.0.0.1; requests to other hosts are answered here.
"""
import argparse, copy, gzip, hashlib, http.server, importlib.util, io, json, re, shutil, sys, tarfile, tempfile, threading
from functools import partial
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("--source", required=True); p.add_argument("--register", required=True); p.add_argument("--browser")
p.add_argument("--site", default=str(HERE.parent)); p.add_argument("--only"); p.add_argument("--out")
A = p.parse_args()
SITE = Path(A.site).resolve()
SHIPPED = [f for f in ["index.html", "app.js", "records.js", "style.css", "records/index.json", "records/rlt-rl-001bd.json"] if (SITE / f).exists()]
sha = lambda b: hashlib.sha256(b).hexdigest()
CONTROLS = {}
control = lambda f: CONTROLS.setdefault(f.__name__, f)
NOTE = "Recorded result. This page ran no checker."


# ---- builder
def builder():
    spec = importlib.util.spec_from_file_location("build_record", SITE / "tools/build_record.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def refused(files, pins=None, because=None):
    b = B
    try:
        b.outputs(files, pins or b.PINS)
    except b.Refused as e:
        assert because is None or because in str(e), f"refused for another reason: {e}"
        return str(e)
    raise AssertionError("accepted")


def repack(change=lambda e: e, remake_manifest=True, raw=None, manifest_edit=None):
    """The archive with its members changed, and receipt and pins recomputed to agree with it."""
    entries = []
    with tarfile.open(fileobj=io.BytesIO(FILES["archive"]), mode="r:gz") as t:
        for m in t:
            entries.append((m.name, t.extractfile(m).read()))
    entries = change(entries)
    if remake_manifest:
        entries = [e for e in entries if e[0] != "SHA256SUMS"]
        entries.append(("SHA256SUMS", "".join(f"{sha(d)}  ./{n}\n" for n, d in entries).encode()))
    if manifest_edit:
        entries = [(n, manifest_edit(d) if n == "SHA256SUMS" else d) for n, d in entries]
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as t:
        for n, d in entries:
            i = tarfile.TarInfo(n); i.size = len(d); t.addfile(i, io.BytesIO(d))
        for i in raw or []:
            t.addfile(i)
    archive = gzip.compress(buf.getvalue(), mtime=0)
    pins = dict(B.PINS, archive=sha(archive))
    if remake_manifest:
        pins["manifest"] = sha(dict(entries)["SHA256SUMS"])
    receipt = FILES["receipt"].decode().replace(B.PINS["archive"], pins["archive"]).replace(B.PINS["manifest"], pins["manifest"]).encode()
    return dict(FILES, archive=archive, receipt=receipt), pins


@control
def I1():
    made = B.outputs(FILES)
    assert {f.name for f in (SITE / "records").iterdir()} == set(made)
    for n, b in made.items():
        assert (SITE / "records" / n).read_bytes() == b, n
    f, pins = repack(remake_manifest=False)     # the repacking used below is itself accepted when nothing changes
    B.outputs(f, pins)
    return "both files identical"


@control
def I2():
    a = bytearray(FILES["archive"]); a[len(a) // 2] ^= 1
    return refused(dict(FILES, archive=bytes(a)), because="archive digest")


@control
def I3():
    return refused(*repack(remake_manifest=False, manifest_edit=lambda d: (b"0" if d[:1] != b"0" else b"1") + d[1:]), because="manifest digest")


@control
def I4():
    first = "S01-SOURCE.log"
    edit = lambda e: [(n, d + b"x" if n == first else d) for n, d in e]
    link = tarfile.TarInfo("extra"); link.type = tarfile.SYMTYPE; link.linkname = "/etc/hostname"
    keep = dict(remake_manifest=False)
    return [refused(*repack(edit, **keep), because="digest differs"), refused(*repack(lambda e: [x for x in e if x[0] != first], **keep), because="files and manifest"),
            refused(*repack(lambda e: e + [("added.txt", b"x")], **keep), because="files and manifest"), refused(*repack(lambda e: e + [e[0]], **keep), because="listed twice"),
            refused(*repack(raw=[link], **keep), because="regular files"), refused(*repack(lambda e: e + [("../out.txt", b"x")], **keep), because="outside the archive root")]


@control
def I6():
    f, pins = repack(lambda e: [(n, d.replace(b"S11-REPLAY\tPASS", b"S11-REPLAY\tFAIL") if n == "stages.tsv" else d) for n, d in e])
    return refused(f, pins, because="a sealed stage says otherwise")


@control
def I7():
    out = [refused(dict(FILES, receipt=FILES["receipt"].replace(b"commit e6", b"commit e7")), because="receipt"),
           refused(dict(FILES, register=FILES["register"].replace("RLT-RL-001B–D2 ACCEPTED".encode(), "RLT-RL-001B–D2 AWAITING".encode())), because="register")]
    try:
        B.git(A.source, "0" * 40, B.FILES["receipt"]); raise AssertionError("missing commit accepted")
    except B.Refused as e:
        return out + [str(e)]


# ---- page
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


class Site:
    """One copy of the site, served; edit(folder) may change the copy first. Its page logs every request."""
    def __init__(self, edit=None, **context):
        self.dir = Path(tempfile.mkdtemp(prefix="sister-")); self.context_options = context
        for f in SHIPPED:
            (self.dir / f).parent.mkdir(exist_ok=True); shutil.copy(SITE / f, self.dir / f)
        if edit:
            edit(self.dir)
    def __enter__(self):
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(self.dir)))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/"
        self.context = BROWSER.new_context(**self.context_options); self.page = self.context.new_page(); self.page.set_default_timeout(5000)
        self.requests = []; self.external = []; self.console = []
        self.context.on("request", lambda r: self.requests.append(r)); self.page.on("console", lambda m: self.console.append(m.text))
        self.context.route(lambda u: not u.startswith(self.url), self._outside)
        return self
    def _outside(self, route):
        self.external.append(route.request)
        route.fulfill(status=200, headers={"access-control-allow-origin": "*"}, content_type="application/json", body='{"did":"did:plc:testtesttest"}')
    def __exit__(self, *a):
        self.context.close(); self.server.shutdown(); shutil.rmtree(self.dir)
    def record(self):
        self.page.goto(self.url + "#evidence"); self.page.wait_for_selector("#record .panel"); return self.page.inner_text("#evidence")
    def enter(self, name="Test space", who=""):
        self.page.goto(self.url); self.page.fill("#entryName", name); self.page.fill("#entryDid", who); self.page.click("#enter")
        self.page.wait_for_selector("#workspace:not([hidden])"); return self.page
    def add(self, name, spec):
        self.page.click("#add"); self.page.fill("#rowName", name); self.page.fill("#rowSpec", spec); self.page.click("#addForm button.primary")


REAL = json.loads((SITE / "records/rlt-rl-001bd.json").read_text()) if (SITE / "records").exists() else None
WORDS = re.compile(r"ACCEPT|AWAIT|PARTIAL|DEVELOPER|WITHDRAWN|\bPASS|\bFAIL|DEVIATION|UNSUPPORTED|TIMEOUT|INCONCLUSIVE|BLOCKED|INCOMPLETE|NOT_RUN|VERIFIED|PROVED")


def with_record(change):
    """A site whose record and digest are both replaced, so that only the page's reading rules decide."""
    r = copy.deepcopy(REAL); change(r)
    def edit(d):
        b = json.dumps(r, ensure_ascii=False).encode(); (d / "records/rlt-rl-001bd.json").write_bytes(b)
        (d / "records/index.json").write_text(json.dumps({"format": "sister-records/1", "records": [{"file": "rlt-rl-001bd.json", "sha256": sha(b)}]}))
    return Site(edit)


def unreadable(site):
    with site as s:
        t = s.record()
        assert "no status is shown" in t and not WORDS.search(t), t
        assert not WORDS.search(s.page.inner_text("body"))


def awaiting(r):
    r.update(id="TEST-O3", title="Test record awaiting acceptance"); r["acceptance"]["state"] = "AWAITING INDEPENDENT ACCEPTANCE"
    r["run"].update(result="DEVIATION", kind="developer"); r["run"]["checks"][0]["outcome"] = "DEVIATION"


@control
def I5():
    d = Path(tempfile.mkdtemp(prefix="sister-"))
    text = (SITE / "records/rlt-rl-001bd.json").read_text().replace("ACCEPTED (scope-qualified)", "ACCEPTED (without limits)")
    shutil.copy(SITE / "records/index.json", d); (d / "rlt-rl-001bd.json").write_text(text)
    argv, sys.argv = sys.argv, ["build_record.py", "--source", A.source, "--register", A.register, "--check", "--records", str(d)]
    try:
        assert B.main() == 1
    finally:
        sys.argv = argv; shutil.rmtree(d)
    unreadable(Site(lambda d: (d / "records/rlt-rl-001bd.json").write_text(text)))
    unreadable(Site(lambda d: (d / "records/rlt-rl-001bd.json").write_text((SITE / "records/rlt-rl-001bd.json").read_text().replace('"PASS"', '"FAIL"', 1))))


@control
def P1():
    with Site() as s:
        s.enter(); s.add("a", "b"); s.page.click("nav >> text=Evidence"); s.page.wait_for_selector(".card")
        for v in ["Prove", "System", "Workspaces"]:
            s.page.click(f"nav >> text={v}")
        assert not s.external and all(r.url.startswith(s.url) for r in s.requests), [r.url for r in s.external]
        return f"{len(s.requests)} requests, all to the site"


@control
def P2():
    with Site() as s:
        s.enter("Private name", "@Example.test"); s.add("secret row", "secret spec")
        assert len(s.external) == 1; r = s.external[0]
        assert r.url == "https://public.api.bsky.app/xrpc/com.atproto.identity.resolveHandle?handle=example.test" and r.method == "GET" and not r.post_data, r.url
        assert "referer" not in r.headers and "cookie" not in r.headers
        assert "Ownership not authenticated" in s.page.inner_text("#didDisplay")
    with Site() as s:
        s.enter("x", "did:plc:abc"); assert not s.external
        s.page.goto(s.url + "#home"); assert "public.api.bsky.app" in s.page.inner_text("#identityHint")


@control
def P3():
    with Site() as s:
        s.record(); assert s.page.evaluate("localStorage.length+sessionStorage.length") == 0 and s.context.cookies() == [] and s.page.evaluate("document.cookie") == ""


@control
def P4():
    with Site() as s:
        s.enter("To clear", "did:plc:abc"); s.add("a", "b"); old = s.page.inner_text("#workspaceId"); s.page.click(".brand"); s.page.click("#clear")
        assert s.page.evaluate("localStorage.length") == 0 and s.page.input_value("#entryName") == s.page.input_value("#entryDid") == "" and not s.page.is_visible("#clear")
        assert s.page.inner_text("#entryId") != old; s.page.goto(s.url + "#workspace"); s.page.reload(); assert s.page.is_visible("#entrance")
        assert "To clear" not in s.page.content(); s.enter("Again"); assert s.page.locator("#rows tr td").count() == 1


@control
def P5():
    for f in SHIPPED:
        m = re.search(r"127\.\d+\.\d+\.\d+|localhost|\[::1\]|0\.0\.0\.0", (SITE / f).read_text()); assert not m, f"{f}: {m[0]}"
    return f"{len(SHIPPED)} files"


@control
def P6():
    t = "".join((SITE / "records" / f).read_text() for f in ["index.json", "rlt-rl-001bd.json"])
    for bad in [r"[\w.+-]+@[\w-]+\.\w+", r"/(home|root|Users|srv|tmp)/", r"srv\d+", r"PRIVATE KEY|gh[pousr]_|Bearer"]:
        assert not re.search(bad, t), bad
    assert set(re.findall(r'"(?:by|operator)": "([^"]+)"', t)) == {"Dan Hawkley"}
    assert t.count("Swanagon") == 1 == REAL["credit"].count("Dr. David Swanagon"), "the author is named once, in Credit"


@control
def P7():
    with Site() as s:
        s.page.goto(s.url)
        s.page.evaluate("()=>{const e=document.createElement('script');e.textContent='window.injected=1';document.body.append(e);const i=document.createElement('img');i.src='https://example.com/x.png';document.body.append(i);}")
        assert s.page.evaluate("window.injected") is None
        assert s.page.evaluate("fetch('https://example.com/').then(()=>'sent',()=>'blocked')") == "blocked" and not s.external
    with Site() as s:
        s.record(); s.enter(); assert not [c for c in s.console if "Content Security Policy" in c], s.console


@control
def V1():
    with Site() as s:
        t = s.record(); i = REAL["identity"]
        for w in ["ACCEPTED (scope-qualified)", NOTE, "PASS · 12 of 12 checks PASS", "Independent replay on a separate machine", "2026-12-22", "Dan Hawkley", i["candidate"], i["publication"], i["archive_sha256"], i["manifest_sha256"], *REAL["scope"], REAL["claim"], REAL["credit"]]:
            assert w in t, w
        told = json.dumps({k: v for k, v in REAL.items() if k != "run"}); assert "engine" not in told.lower() and told.lower().count("replay configuration") == 3
        s.page.click("summary"); u = s.page.inner_text("#record details"); assert all(f"{c['id']}: {c['outcome']}. {c['text']}" in u for c in REAL["run"]["checks"])
        assert [a.get_attribute("href") for a in s.page.locator("#record a").all()] == [REAL["acceptance"]["source"], REAL["links"]["publication"], REAL["links"]["replay"]]


@control
def V2():
    with with_record(awaiting) as s:
        t = s.record(); assert "AWAITING INDEPENDENT ACCEPTANCE" in t and NOTE in t and "ACCEPTED" not in t and "Developer run" in t and "DEVIATION · 11 of 12" in t, t


@control
def V3():
    def c16(r):
        r["acceptance"]["state"] = "PARTIAL — AWAITING INDEPENDENT ACCEPTANCE"; r["run"].update(kind="developer")
        r["run"]["checks"].append({"id": "C16", "outcome": "FAIL", "text": "contract and executed program disagree"})
    with with_record(c16) as s:
        s.record(); dd = s.page.locator("#record dl div", has_text="Result").first; assert "C16: FAIL. contract and executed program disagree" in dd.inner_text() and "12 of 13 checks PASS" in dd.inner_text() and dd.is_visible()


@control
def V4():
    for w in ["UNSUPPORTED", "TIMEOUT", "NOT_RUN", "INCOMPLETE"]:
        def change(r): awaiting(r); r["run"]["result"] = w; r["run"]["checks"][0]["outcome"] = w
        with with_record(change) as s:
            t = s.record(); assert f"{w} · 11 of 12 checks PASS" in t and f"S01-SOURCE: {w}." in t, t


@control
def V5():
    def at(path, value):
        def change(r):
            *a, b = path
            for k in a: r = r[k]
            r[b] = value
        return change
    cases = [at(["run", "result"], "VERIFIED"), at(["run", "checks", 0, "outcome"], "pass"), at(["acceptance", "state"], "ACCEPTED"), at(["run", "kind"], "constructor"), at(["verdict"], "PASS"),
             at(["links", "replay"], "https://example.com/x"), at(["links", "replay"], "javascript:alert(1)"), at(["acceptance", "source"], "https://github.com/thinkthoughts/../other/x"), at(["run", "checks"], []), at(["identity", "candidate"], "e6cea62")]
    for c in cases: unreadable(with_record(c))
    return f"{len(cases)} cases"


@control
def V6():
    x = '<img src=x onerror="window.hit=1"><b>bold</b>'
    def change(r): r.update(title=x, claim=x); r["scope"][0] = x; r["run"]["checks"][0]["text"] = x
    with with_record(change) as s:
        t = s.record(); assert t.count(x) >= 3 and s.page.locator("#record img, #record b").count() == 0 and s.page.evaluate("window.hit") is None


@control
def V7():
    unreadable(Site(lambda d: (d / "records/rlt-rl-001bd.json").unlink())); unreadable(Site(lambda d: (d / "records/index.json").unlink())); unreadable(Site(lambda d: (d / "records/index.json").write_text("{")))
    with Site(java_script_enabled=False) as s:
        s.page.goto(s.url + "#evidence"); assert not WORDS.search(s.page.inner_text("body")) and "needs JavaScript" in s.page.inner_text("body")


@control
def V8():
    for f in SHIPPED:
        assert "Registered" not in (SITE / f).read_text(), f
    with Site() as s:
        s.enter(); s.add("one", "spec"); assert [c.inner_text() for c in s.page.locator("#rows td").all()] == ["one", "spec", "Draft", "—"]
    with Site() as s:
        s.page.goto(s.url); s.page.evaluate("""()=>localStorage.setItem("sister.workspace.preview.v1",JSON.stringify({id:"00000000-0000-4000-8000-000000000000",name:"Earlier",source:"doi",rows:[{id:"1",name:"old",spec:"saved before"}],admission:{fiction:false,nonfiction:true},did:"",handle:""}))""")
        s.page.goto(s.url + "#workspace"); s.page.reload(); t = s.page.inner_text("#workspace"); assert "Earlier" in t and "saved before" in t and "Draft" in t and "Registered" not in t


CONTRAST = """()=>{const lum=c=>{const v=c.map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]},rgb=s=>s.match(/[\\d.]+/g).map(Number);
const bad=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(w.nextNode()){const e=w.currentNode.parentElement;if(!w.currentNode.data.trim()||!e.checkVisibility()||e.closest("button:disabled,script,noscript"))continue;
let b=e,bg=[0,0,0,0];while(b&&(bg=rgb(getComputedStyle(b).backgroundColor),bg[3]===0))b=b.parentElement;const x=lum(rgb(getComputedStyle(e).color)),y=lum(bg),r=(Math.max(x,y)+.05)/(Math.min(x,y)+.05);if(r<4.5)bad.push([w.currentNode.data.trim().slice(0,40),r]);}return bad}"""


@control
def V9():
    for width in (360, 1280):
        with Site(viewport={"width": width, "height": 900}) as s:
            def look(what):
                assert s.page.evaluate("document.documentElement.scrollWidth<=innerWidth"), f"{what} at {width}: sideways scrolling"
                bad = s.page.evaluate(CONTRAST); assert not bad, (what, width, bad)
            s.record(); s.page.click("summary"); look("record")
            box = s.page.locator(".card").bounding_box(); assert box["width"] > min(width * .85, 600), f"card is {box['width']} wide at {width}"
            s.page.goto(s.url + "#home"); look("entrance"); s.enter("n" * 160); s.add("w" * 160, "s" * 400); look("workspace")
            for start in (s.url, s.url + "#evidence"):
                s.page.goto("about:blank"); s.page.goto(start); s.page.wait_for_selector(".card" if "evidence" in start else "#enter")
                want = s.page.evaluate("""()=>{let n=0;for(const e of document.querySelectorAll("a,button:not(:disabled),input,summary"))if(e.checkVisibility())e.dataset.t=n++;return n}"""); seen = set()
                for _ in range(want + 3):
                    s.page.keyboard.press("Tab"); seen.add(s.page.evaluate("document.activeElement.dataset.t"))
                    assert s.page.evaluate("document.activeElement===document.body||getComputedStyle(document.activeElement).outlineStyle!=='none'"), "no focus outline"
                assert {str(i) for i in range(want)} <= seen, f"{start} at {width}: {want} controls, reached {seen}"


@control
def V10():
    unreadable(with_record(lambda r: r["run"].update(kind="developer")))


@control
def V11():
    with Site() as s:
        s.enter(); s.page.click("nav >> text=Evidence"); s.page.wait_for_selector(".card"); t = s.page.inner_text("#evidence"); assert not re.search("fiction|vague", t, re.I)


@control
def U1():
    with Site() as s:
        s.enter("First"); wid = s.page.inner_text("#workspaceId"); s.add("row", "spec"); s.page.click("#customize"); s.page.fill("#name", "Second"); s.page.fill("#source", "doi:1"); s.page.click("#customForm button.primary")
        s.page.reload(); t = s.page.inner_text("#workspace"); assert all(x in t for x in ["Second", wid, "doi:1", "row", "spec", "Vague · Nonfiction"]), t
        s.page.click("nav >> text=Evidence"); s.page.wait_for_selector(".card"); s.page.go_back(); assert s.page.is_visible("#workspace"); s.page.click(".brand"); assert s.page.input_value("#entryName") == "Second"


roster = json.loads((HERE / "controls.json").read_text())["controls"]
assert set(CONTROLS) == set(roster), set(CONTROLS) ^ set(roster)
rows = {}
B = builder() if (SITE / "tools/build_record.py").exists() else None
FILES = B.read(A.source, A.register) if B else None
with sync_playwright() as pw:
    BROWSER = pw.chromium.launch(**({"executable_path": A.browser} if A.browser else {}))
    version = BROWSER.version
    for i in roster:
        if A.only and i not in A.only.split(","):
            rows[i] = {"result": "NOT_RUN"}; continue
        try:
            note = CONTROLS[i](); rows[i] = {"result": "PASS", **({"note": note} if note else {})}
        except Exception as e:
            rows[i] = {"result": "FAIL", "note": f"{type(e).__name__}: {e}"[:300]}
        print(f"{i:4}{rows[i]['result']:8}{'' if rows[i]['result'] == 'PASS' else rows[i].get('note', '')}")
    BROWSER.close()
r = [v["result"] for v in rows.values()]
verdict = "FAIL" if "FAIL" in r else "INCOMPLETE" if "NOT_RUN" in r else "PASS"
print(f"{r.count('PASS')} of {len(r)}\nSISTER_P1={verdict}")
if A.out:
    Path(A.out).write_text(json.dumps({"verdict": verdict, "browser": version, "shipped": {f: sha((SITE / f).read_bytes()) for f in SHIPPED}, "controls": rows}, indent=1, ensure_ascii=False) + "\n")
sys.exit(verdict != "PASS")
