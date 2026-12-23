# SISTER-P1 — Candidate for review

2026-12-22. **Approved by Dan Hawkley subject to two wording corrections, which are applied** ([amendment 001](SISTER-P1-REGISTRATION.md#amendment-001-2026-12-22-before-the-change)). Registration: [SISTER-P1-REGISTRATION.md](SISTER-P1-REGISTRATION.md) at `86fbf6f`, committed before the implementation. The deployed commit and its live checks are recorded in the [Priority Register](https://github.com/thinkthoughts/rlt/blob/rlt-priority-register-001/plans/RLT-PRIORITY-REGISTER.md).

## Result

| Run | Outcome |
|---|---|
| Registered controls | 26 of 26 PASS ([results](SISTER-P1-results.json)) |
| Record rebuilt from the pinned public commits | byte-identical |
| Deployment rehearsal on a private nginx, `tests/deploy_rehearsal.sh` | PASS |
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
git clone https://github.com/thinkthoughts/sister && cd sister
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

## Deployment

`tools/deploy.py` runs on the server from a clean clone of the exact commit. `plan` shows the changes and makes none. `install` then:

1. keeps the previous files and nginx configuration in a backup folder outside the web root;
2. writes the six site files, `index.html` last;
3. adds one include line to the server block of sister.now, for the headers in [sister-headers.conf](../tools/sister-headers.conf);
4. tests the configuration, reloads nginx, and compares every live file and header with the commit;
5. compares quantum.sister.now before and after.

A failed check puts the previous deployment back by itself. `rollback --backup DIR` does the same later. Use this tool for later deployments too, because it writes into the web root directly.

## Limits

- Tested on Chrome only. Firefox, Safari and screen readers are untested.
- The page's digest check catches a damaged or partly updated record. Someone able to change every file on the server could change the check too; the rebuild from pinned commits is what catches that.
- The acceptance state is a copy taken at register commit `2bfd49b`. If the register changes, the record must be rebuilt.
