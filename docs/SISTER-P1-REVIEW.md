# SISTER-P1 — Candidate for review

2026-12-22. **Developer result, awaiting Dan's review. Nothing is merged or deployed.** Registration: [SISTER-P1-REGISTRATION.md](SISTER-P1-REGISTRATION.md) at `86fbf6f`, committed before the implementation.

Candidate: `11a1e5dd8aad25d30e510232a4452304c5d6e892`

## Result

| Run | Outcome |
|---|---|
| Registered controls | 26 of 26 PASS ([results](SISTER-P1-results.json)) |
| Record rebuilt from the pinned public commits | byte-identical |
| The page before this change | fails P5 and V8, as registered |
| 18 altered copies of the site or builder | each caught by its named control |

## What changed on the page

- **Evidence** shows RLT-RL-001B–D2. It opens from the entrance, with or without a workspace.
- Rows say `Draft`, including rows saved earlier. The button says "Add draft".
- Both `127.0.0.1` links are gone.
- The handle field names the service it asks, `public.api.bsky.app`.
- "Clear stored data" removes the workspace from the browser.
- Script and style moved to their own files, so the content security policy can refuse inline code.

The controls found one defect in the earlier page as well: a long workspace name made a phone screen scroll sideways. It is fixed here.

## Review

```sh
git clone -b sister-p1-evidence-record https://github.com/thinkthoughts/sister && cd sister && git checkout 11a1e5dd8aad25d30e510232a4452304c5d6e892
git clone -b rlt-rl-001-publication https://github.com/thinkthoughts/InfinityTwo ../InfinityTwo
git clone -b rlt-priority-register-001 https://github.com/thinkthoughts/rlt ../rlt
python3 -I tools/build_record.py --source ../InfinityTwo --register ../rlt --check     # RECORD_CHECK=MATCH; needs git and Python only
python3 -m http.server 8000 --bind 127.0.0.1                                           # then open http://127.0.0.1:8000/#evidence
```

The full suite also needs `pip install playwright` and Chrome or Chromium:

```sh
python3 tests/controls.py --source ../InfinityTwo --register ../rlt --browser PATH     # SISTER_P1=PASS
python3 tests/bite.py --source ../InfinityTwo --register ../rlt --browser PATH         # SISTER_P1_BITE=PASS
```

Please read the title, claim, scope and credit on the card: they are the only sentences written for this page, and no control can judge them.

## If you deploy it later

- Publish these six files only: `index.html`, `app.js`, `records.js`, `style.css`, `records/index.json`, `records/rlt-rl-001bd.json`. Upload them together, because the page is unstyled without its new files.
- Have nginx send `X-Content-Type-Options: nosniff` and `Content-Security-Policy: frame-ancestors 'none'`. A page cannot set the second one for itself.
- Keep the current `index.html` as the way back.

## Limits

- Tested on Chrome only. Firefox, Safari and screen readers are untested.
- The page's digest check catches a damaged or partly updated record. Someone able to change every file on the server could change the check too; the rebuild from pinned commits is what catches that.
- The acceptance state is a copy taken at register commit `2bfd49b`. If the register changes, the record must be rebuilt.
