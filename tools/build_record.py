#!/usr/bin/env python3
"""Build the evidence record shown on sister.now from pinned public commits, or check the committed one.

    python3 -I tools/build_record.py --source INFINITYTWO_CLONE --register RLT_CLONE [--check]

Both clones are only read, at the commits pinned below. Statuses are copied from the receipt, the sealed stage table and the
Priority Register. The summary texts come from SUMMARY below. --check builds in memory and compares with the committed files.
Needs git and Python 3.10 or later, and nothing else.
"""
import argparse, hashlib, io, json, re, subprocess, sys, tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/thinkthoughts/InfinityTwo"
REGISTER_REPO = "https://github.com/thinkthoughts/rlt"
FOLDER = "RLT-RL-001BD-ACCEPTANCE/publication/2026-12-22"
PINS = {
    "publication": "19f30a24434deee43df8b206fbe811c46d0a37cd",
    "candidate": "e6cea62a198a6f485364864ce99bd822a8c86321",
    "archive": "2ee3949d00f14f65e38654d124bcb68e76c99b6da834b420fc3bc1c78a656a55",
    "manifest": "4080e2b804ed99fcf59cc392f9acc2155d8ad2329cb103781e17b8fb99bfb13a",
    "sealed_files": 36, "stages": 12,
    "register": "2bfd49b211f2b2e3561eb303b06162b3179af2e7"}
STATE = "ACCEPTED (scope-qualified)"
FILES = {"readme": f"{FOLDER}/README.md", "receipt": f"{FOLDER}/rlt-rl-001bd-vps-receipt.txt", "archive": f"{FOLDER}/rlt-rl-001bd-vps.tar.gz"}
SUMMARY = {
    "title": "Finite exchange trajectories in the Relational Lysis archive",
    "claim": "The registered finite exchange calculations reproduce exactly on a second machine. All 4,727 exported Lean records were accepted by three replay configurations: OxiLean, pinned Nanoda and patched Nanoda.",
    "scope": [
        "Covers the exact finite calculations that were registered, including the unit start with fractional values.",
        "In that bounded calculation, no dependence on an infinite type or a named axiom was detected. Its link to rational arithmetic still uses the larger theory.",
        "All three replay configurations share Lean's type theory. One of them, the patched Nanoda build, is a sensitivity check and shares its code with another.",
        "Whether Lean itself is free of infinitary commitments stays open, and so does the general foundational question."],
    "expected_rejections": "One proof was exchanged on purpose. Each replay configuration rejected exactly that one, as registered.",
    "credit": "The original Relational Lysis validation archive is the work of Dr. David Swanagon. RLT conducted the supplementary formalization and independent verification. No endorsement by the original author is implied."}


class Refused(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Refused(why)


sha = lambda b: hashlib.sha256(b).hexdigest()


def git(repo, commit, path):
    r = subprocess.run(["git", "-C", str(repo), "show", f"{commit}:{path}"], capture_output=True)
    need(r.returncode == 0, f"{path} at {commit[:12]} is unavailable")
    return r.stdout


def read(source, register):
    """The four files, as bytes."""
    r = subprocess.run(["git", "-C", str(source), "cat-file", "-t", PINS["candidate"]], capture_output=True, text=True)
    need(r.stdout.strip() == "commit", "the candidate commit is unavailable")
    return {**{k: git(source, PINS["publication"], p) for k, p in FILES.items()},
            "register": git(register, PINS["register"], "plans/RLT-PRIORITY-REGISTER.md")}


def sealed(archive, manifest_sha, count):
    """The archive's files, each one checked against the manifest and the manifest against its digest."""
    got = {}
    try:
        with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as t:
            for m in t:
                name = m.name[2:] if m.name.startswith("./") else m.name
                if m.isdir():
                    continue
                need(m.isreg(), f"{name}: only regular files are expected")
                need(name and not name.startswith("/") and ".." not in name.split("/"), f"{name}: outside the archive root")
                need(name not in got, f"{name}: listed twice")
                got[name] = t.extractfile(m).read()
    except (tarfile.TarError, OSError, EOFError) as e:
        raise Refused(f"unreadable archive: {e}")
    manifest = got.pop("SHA256SUMS", None)
    need(manifest is not None, "no manifest")
    need(sha(manifest) == manifest_sha, "manifest digest differs from the receipt")
    want = {}
    for line in manifest.decode().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  (?:\./)?(\S+)", line)
        need(m and m[2] not in want, f"manifest line: {line!r}")
        want[m[2]] = m[1]
    need(set(want) == set(got), f"files and manifest differ: {sorted(set(want) ^ set(got))}")
    for n, d in want.items():
        need(sha(got[n]) == d, f"{n}: digest differs from the manifest")
    need(len(got) == count, f"{len(got)} sealed files, receipt says {count}")
    return got


def build(files, pins=PINS):
    receipt = files["receipt"].decode()
    want = (f"RL_ACCEPTANCE=PASS\ncommit {pins['candidate']}\nsealed files {pins['sealed_files']}\nmanifest sha256 {pins['manifest']}\n"
            f"archive acceptance.tar.gz\narchive sha256 {pins['archive']}\nseal VERIFIED\narchive VERIFIED\n")
    need(receipt == want, "the receipt differs from the pinned identities")
    need(sha(files["archive"]) == pins["archive"], "archive digest differs from the receipt")
    got = sealed(files["archive"], pins["manifest"], pins["sealed_files"])
    need(f"stages PASS\ncommit {pins['candidate']}\n" in got.get("result.txt", b"").decode(), "sealed result")
    checks = []
    for line in got.get("stages.tsv", b"").decode().splitlines():
        cells = line.split("\t")
        need(len(cells) == 3, "stage table")
        checks.append({"id": cells[0], "outcome": cells[1], "text": cells[2]})
    need(len(checks) == pins["stages"] == len({c["id"] for c in checks}), "stage count")
    need(all(c["outcome"] == "PASS" for c in checks), "receipt says PASS and a sealed stage says otherwise")
    m = re.search(r"^\*\*PASS — December 22, 2026\.\*\* Accepted candidate: \[`([0-9a-f]{40})`\]", files["readme"].decode(), re.M)
    need(m and m[1] == pins["candidate"], "publication page and candidate")
    need("Independent VPS operator: Dan Hawkley." in files["readme"].decode(), "publication page and operator")
    row = [r for r in files["register"].decode().splitlines() if r.startswith("| Readable-Law / InfinityTwo |")]
    need(len(row) == 1 and f"RLT-RL-001B–D2 {STATE}" in row[0] and f"candidate `{pins['candidate']}`" in row[0], "the register does not record this acceptance")
    tree = f"{REPO}/tree/{pins['publication']}/RLT-RL-001BD-ACCEPTANCE"
    return {
        "format": "sister-record/1", "id": "RLT-RL-001B-D2", "title": SUMMARY["title"], "claim": SUMMARY["claim"], "scope": SUMMARY["scope"],
        "expected_rejections": SUMMARY["expected_rejections"], "credit": SUMMARY["credit"],
        "text_origin": "Title, claim and scope are a written summary. Statuses, digests and commits are copied from the linked sources.",
        "acceptance": {"state": STATE, "by": "Dan Hawkley", "source": f"{REGISTER_REPO}/blob/{pins['register']}/plans/RLT-PRIORITY-REGISTER.md"},
        "run": {"result": "PASS", "kind": "independent", "operator": "Dan Hawkley", "date": "2026-12-22", "checks": checks},
        "identity": {"candidate": pins["candidate"], "publication": pins["publication"], "archive_sha256": pins["archive"],
                     "manifest_sha256": pins["manifest"], "sealed_files": pins["sealed_files"]},
        "links": {"publication": f"{tree}/publication/2026-12-22", "replay": f"{tree}/README.md"}}


def outputs(files, pins=PINS):
    record = (json.dumps(build(files, pins), indent=1, ensure_ascii=False) + "\n").encode()
    index = (json.dumps({"format": "sister-records/1", "records": [{"file": "rlt-rl-001bd.json", "sha256": sha(record)}]}, indent=1) + "\n").encode()
    return {"rlt-rl-001bd.json": record, "index.json": index}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--source", required=True); p.add_argument("--register", required=True); p.add_argument("--check", action="store_true")
    p.add_argument("--records", default=str(ROOT / "records"))
    a = p.parse_args()
    out = Path(a.records)
    try:
        made = outputs(read(a.source, a.register))
        if a.check:
            need({f.name for f in out.iterdir()} == set(made), "the records folder holds other files")
            for n, b in made.items():
                need((out / n).read_bytes() == b, f"{n} differs from the rebuilt file")
    except Refused as e:
        print(f"REFUSED: {e}"); return 1
    if not a.check:
        for n, b in made.items():
            (out / n).write_bytes(b)
    for n, b in made.items():
        print(sha(b), n)
    print("RECORD_CHECK=MATCH" if a.check else "written"); return 0


if __name__ == "__main__":
    sys.exit(main())
