#!/usr/bin/env python3
"""Do the controls bite? Runs them on the page as it was and on altered copies of the new one. Same arguments as controls.py."""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
CASES = [  # name, file, old text, new text, controls that must fail
    ("status words unchecked", "records.js", "if(!RECORD_OUTCOMES.includes(c.outcome))fail();", "", "V5"),
    ("developer run may claim acceptance", "records.js", '&&r.run.kind!=="independent")fail();', "&&false)fail();", "V10"),
    ("digest unchecked", "records.js", "if(digest!==row.sha256)", "if(false)", "I5"),
    ("text set as HTML", "records.js", "for(const c of [content].flat())e.append(c);", "for(const c of [content].flat())typeof c==='string'?e.insertAdjacentHTML('beforeend',c):e.append(c);", "V6"),
    ("failed checks hidden", "records.js", "const result=others.length?", "const result=false?", "V3"),
    ("any link allowed", "records.js", r"!/^https:\/\/github\.com\/thinkthoughts\/[A-Za-z0-9._\/-]+$/.test(s)", "false", "V5"),
    ("unreadable record shown as PASS", "records.js", "so no status is shown.", "last result PASS.", "V7"),
    ("note removed", "records.js", "Recorded result. This page ran no checker.", "Verified.", "V1"),
    ("rows say Registered", "app.js", '"Draft"', '"Registered"', "V8"),
    ("handle lookup on load", "app.js", "sync();route();\n", 'sync();route();resolveIdentity("a.example");\n', "P1"),
    ("record view stores data", "records.js", 'place.dataset.shown="yes";}', 'place.dataset.shown="yes";localStorage.setItem("seen","1");}', "P3"),
    ("clear leaves the data", "app.js", "localStorage.removeItem(key);", "", "P4"),
    ("no content security policy", "index.html", 'http-equiv="Content-Security-Policy"', 'name="x"', "P7"),
    ("narrow card", "style.css", "nav[hidden]+div{grid-column:1/-1;max-width:820px}", "", "V9"),
    ("dim text", "style.css", "--muted:#a5b1c2", "--muted:#5a6575", "V9"),
    ("builder accepts a failed stage", "tools/build_record.py", 'need(all(c["outcome"] == "PASS" for c in checks)', 'need(all(True for c in checks)', "I6"),
    ("builder skips file digests", "tools/build_record.py", "need(sha(got[n]) == d,", "need(True,", "I4"),
    ("builder skips the register", "tools/build_record.py", "need(len(row) == 1 and", "need(True or", "I7"),
]
args = sys.argv[1:]
tmp = Path(tempfile.mkdtemp(prefix="sister-bite-")); ok = True


def run(site, only, expect):
    r = subprocess.run([sys.executable, str(ROOT / "tests/controls.py"), *args, "--site", str(site), "--only", only], capture_output=True, text=True)
    return {i: re.search(rf"^{i} +(\w+)", r.stdout, re.M)[1] for i in only.split(",")} if "SISTER_P1=" in r.stdout else {"error": r.stderr[-300:]}


def report(name, got, want):
    global ok
    good = got == want; ok &= good; print(f"{'as expected' if good else 'UNEXPECTED '}  {name}: {got}")


base = tmp / "base"; base.mkdir()
(base / "index.html").write_bytes(subprocess.run(["git", "-C", str(ROOT), "show", "8bba67fe1be6397865a2a68107af2fdeaee4e243:index.html"], capture_output=True, check=True).stdout)
report("the page before this change", run(base, "P5,V8", None), {"P5": "FAIL", "V8": "FAIL"})
for n, (name, f, old, new, only) in enumerate(CASES):
    d = tmp / str(n); shutil.copytree(ROOT, d, ignore=shutil.ignore_patterns(".git", "__pycache__", "docs"))
    t = (d / f).read_text(); assert t.count(old) == 1, (name, t.count(old)); (d / f).write_text(t.replace(old, new))
    report(name, run(d, only, None), {only: "FAIL"})
shutil.rmtree(tmp)
print(f"{len(CASES) + 1} cases\nSISTER_P1_BITE={'PASS' if ok else 'FAIL'}"); sys.exit(not ok)
