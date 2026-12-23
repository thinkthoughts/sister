#!/usr/bin/env python3
"""Do the P2-A controls bite? Runs them on altered copies of the page. Same arguments as download_controls.py."""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent
CASES = [  # name, file, old, new, control that must fail
    ("identity included without the box", "app.js", "if(withIdentity&&data.did)", "if(data.did)", "D3"),
    ("box remembers an earlier choice", "app.js", '$("withIdentity").checked=false;', "", "D3"),
    ("identity called authenticated", "app.js", 'ownership:"unauthenticated"', 'ownership:"authenticated"', "D4"),
    ("preview leaves identity out", "app.js", '$("draftText").textContent=t;', '$("draftText").textContent=draftText(false);$("draftText").dataset.t=t;', "D4"),
    ("preview hides the source", "app.js", "new Blob([$(\"draftText\").textContent]", 'new Blob([$("draftText").textContent.replace("doi:","DOI ")]', "D5"),
    ("a status field in the draft", "app.js", '{format:"sister-draft/1",', '{format:"sister-draft/1",status:"Draft",', "D11"),
    ("labels moved onto the points", "app.js", "specification:s(r.spec)}", "specification:s(r.spec),labels:1}", "D11"),
    ("panel says registered", "index.html", "It is an unfinished draft: it holds no result.", "It is a registered draft: it holds no result.", "D11"),
    ("text changed on the way", "app.js", "name:s(r.name),specification", "name:s(r.name).trim().replace(/\\s+/g,\" \"),specification", "D2"),
    ("download reports home", "app.js", 'a.href=url;a.download=draftName();', 'a.href=url;a.download=draftName();fetch("records/index.json");', "D6"),
    ("download changes stored data", "app.js", 'a.href=url;a.download=draftName();', 'a.href=url;a.download=draftName();data.source="x";save();', "D6"),
    ("no limit on points", "app.js", "if(data.rows.length>DRAFT_POINTS)", "if(false)", "D7"),
    ("no limit on size", "app.js", "if(bytesOf(t)>DRAFT_BYTES)", "if(false)", "D7"),
    ("damaged characters let through", "app.js", "if(/\\\\ud[89a-f]/.test(", "if(/never/.test(", "D7"),
    ("outdated preview stays open", "app.js", '$("rows").append(tr);}closeDraft();}', '$("rows").append(tr);}$("draft").disabled=!!draftProblem();}', "D7"),
    ("file named after the id as typed", "app.js", '.replace(/[^A-Za-z0-9]/g,"")', "", "D8"),
    ("indent of two spaces", "app.js", "JSON.stringify(draft,null,1)", "JSON.stringify(draft,null,2)", "D1"),
    ("phone table scrolls sideways", "style.css", "@media(max-width:860px){table{min-width:0}", "@media(max-width:1px){table{min-width:0}", "D10"),
    ("phone table without labels", "style.css", "content:attr(data-label)", "content:none", "D10"),
]
tmp = Path(tempfile.mkdtemp(prefix="sister-p2-bite-")); ok = True
for n, (name, f, old, new, i) in enumerate(CASES):
    d = tmp / str(n); shutil.copytree(ROOT, d, ignore=shutil.ignore_patterns(".git", "__pycache__", "docs"))
    t = (d / f).read_text(); assert t.count(old) == 1, (name, t.count(old)); (d / f).write_text(t.replace(old, new))
    r = subprocess.run([sys.executable, str(ROOT / "tests/p2/download_controls.py"), *sys.argv[1:], "--site", str(d), "--only", i], capture_output=True, text=True)
    m = re.search(rf"^{i} +(\w+) *(.*)", r.stdout, re.M); good = bool(m) and m[1] == "FAIL"; ok &= good
    print(f"{'caught' if good else 'MISSED'}  {i:4}{name}: {(m[2] if m else r.stderr[-200:])[:90]}")
shutil.rmtree(tmp); print(f"{len(CASES)} altered copies\nP2_A_BITE={'PASS' if ok else 'FAIL'}"); sys.exit(not ok)
