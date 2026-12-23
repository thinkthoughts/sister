# SISTER-P2-A — Draft download: candidate for review

2026-12-22. **Developer result, awaiting review. Undeployed, and held until P2-B is accepted.** [Registration](SISTER-P2-REGISTRATION.md) with amendment 001 at `ca6cefc`, committed before the code. Candidate: `c3a5942`.

## What it does

- **Download draft**, beside "Add reading point", opens a panel with the exact text of the file. Save writes that text, byte for byte.
- **Handle and DID stay out** unless a box is ticked. The box is empty each time the panel opens.
- **Reading labels** have their own field and are described as no evidence. The file holds no status of any kind.
- **Phone layout:** each reading point becomes a small labelled block, so all four columns are readable without sideways scrolling. The same layout now covers narrow windows up to 860 px.

## Result

| Run | Outcome |
|---|---|
| P2-A controls D1–D11 | 11 of 11 PASS ([results](SISTER-P2-A-results.json)) |
| Phase 1 controls, inside D9 | 26 of 26 PASS; evidence record byte-identical to the deployed one |
| Altered copies of the page | 19 of 19 caught; phase 1's 19 cases still caught |

Controls found two defects during development, both fixed: the table still scrolled sideways between 700 and 860 px, and a very long specification broke the word "Draft" across lines.

## Try it

```sh
git clone -b sister-p2-draft-handoff https://github.com/thinkthoughts/sister && cd sister
python3 -m http.server 8000 --bind 127.0.0.1        # open http://127.0.0.1:8000, make a workspace, add a point, press Download draft
python3 tests/p2/download_controls.py --source INFINITYTWO_CLONE --register RLT_CLONE --browser PATH      # P2_A=PASS
python3 tests/p2/bite.py --source INFINITYTWO_CLONE --register RLT_CLONE --browser PATH                   # P2_A_BITE=PASS
```

Please read the panel's sentences; no control can judge whether they are clear.

## Limits

- Chrome only. Phone widths are emulated; saving a file on a real phone is untested.
- Studio cannot open the file yet. That is P2-B.
- The workspace's own name, source and points go into the file as typed. A handle written into those fields is therefore included, and the preview shows it.
