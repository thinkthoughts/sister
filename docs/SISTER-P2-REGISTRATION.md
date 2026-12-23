# SISTER-P2 — Hand a draft from sister.now to Studio: registration for review

Prepared 2026-12-22. **State: PROPOSED, for Dan's review. No code is written.** Phase 2 of the [integration roadmap](https://github.com/thinkthoughts/rlt/blob/rlt-priority-register-001/plans/SISTER-STUDIO-INTEGRATION-ROADMAP.md). It takes effect when Dan approves it; later changes are logged as amendments.

## Aim

A person writes a reading point on sister.now, downloads it as a file, and opens that file in RLT Studio on their own machine. Studio shows it as an unfinished registration, and the person supplies what is missing. **A draft carries a question. It carries no verdict, and importing it runs nothing.**

## Bases

| Part | Repository | Base |
|---|---|---|
| Download | `thinkthoughts/sister` | site files as deployed at `976a9510f668eb8cd97a475b3ee348571f19a986` |
| Import | `thinkthoughts/rlt-rv` | `1ce59ddcb6811c83fde614ace26968620033bde8`, the accepted O2 candidate, with Studio 0.1.0.dev3 and SDK 0.1.0.dev5 |

The unaccepted O3, F1 and F1-C1 branches are left out of the base.

## Order of work and gates

| Step | Work | Gate |
|---|---|---|
| **P2-0** | Studio baseline: a re-based acceptance procedure for the current Studio, before any change to it | independent VPS run, then Dan's acceptance |
| **P2-A** | "Download draft" on sister.now | controls pass; Dan reviews, then decides on deployment |
| **P2-B** | "Open a sister.now draft" in Studio | P2-0 accepted; controls pass; independent VPS run |

P2-A can proceed before P2-0, because it leaves Studio alone. If P2-A goes live first, the page says that Studio's import is still to come.

### Why P2-0 comes first

Studio was accepted as dev1. Today's dev3 differs from it only in version labels and tests, and its suites passed inside SDK-004C acceptance. The full Studio procedure has no run on dev3, **and a plain rerun would fail by design**: its stage S07 requires every file outside Studio to equal commit `d432ab1`, and the accepted SDK-004B, 004C, O1 and O2 work changed 26 of those files.

P2-0 therefore registers a new procedure. It keeps S01–S06 and S08 as they are, and replaces S07's comparison base with `1ce59dd` and its nested SDK-002 run with the sealed SDK-004C, O1 and O2 acceptance records. The original script and its dev1 result stay unchanged.

## The draft file

`sister-draft/1`: UTF-8 JSON, at most 256 KiB, one workspace, 1 to 200 reading points.

```json
{
 "format": "sister-draft/1",
 "workspace": {"id": "…", "name": "…", "source": "…"},
 "reading_labels": ["Vague", "Nonfiction"],
 "points": [{"id": "…", "name": "…", "specification": "…"}]
}
```

- **Left out:** the handle and DID, unless the person ticks a box that is empty at first. The box adds `"declared_identity": {"did": "…", "handle": "…", "ownership": "unauthenticated"}`.
- **Impossible to express:** status, result, verdict, acceptance, commands, paths, web addresses to fetch, checker choice. Any field outside the format makes the file unreadable.
- Before saving, the page lists exactly what the file will contain.

## What Studio does with it

1. Reads the file under its existing upload rules, and shows its contents as text with its SHA-256.
2. The person picks **one** reading point.
3. Studio fills an editable registration text:

| Registration field | Filled from |
|---|---|
| `title` | the point's name |
| `question` | the point's specification |
| `pins` | the versions this Studio runs, shown as such |
| `limitations` | one line: "Started from a sister.now draft, SHA-256 …" |
| `id`, `budget`, `artifacts`, `obligations` | `null`, each listed under "Still needed" |

4. The person completes it and registers it through the **existing** step and the **existing** SDK validator. `null` in a required field is refused there, so an unfinished draft cannot become a workspace.

Reading labels are displayed and stay out of the registration. They describe how to read a sentence, and are no evidence.

## Boundaries that stay

- sister.now and Studio never contact each other. The person moves the file.
- Studio's address, `Host`, `Origin` and session-key rules, its consent steps and its API answers for existing requests stay as accepted. One new reading request is added, which writes no workspace and starts no checker.
- `rlt_sdk`, `rlt_rv`, outcome specification v1.0.0 and all accepted evidence stay byte-identical.
- The Evidence record on sister.now is unchanged.

## Controls

Draft ids; they are frozen on approval. The example workspace and its expected file (D1, T1) are committed then, before any code. Every control names its expected result before code exists, and a control that did not run makes the result INCOMPLETE.

### P2-0 · Studio baseline

| Id | Case | Required result |
|---|---|---|
| B1 | S01–S06 and S08 on `1ce59dd` | PASS, with no stage skipped |
| B2 | files outside the new procedure and its records | byte-identical to `1ce59dd` |
| B3 | the original procedure on `1ce59dd` | fails at S07 for the stated reason, and is kept as a record |
| B4 | the new procedure on a tree with one altered SDK file | FAIL |

### P2-A · Download on sister.now

| Id | Case | Required result |
|---|---|---|
| D1 | download with two points | the file equals the registered example for that workspace, byte for byte |
| D2 | text with quotes, line breaks, emoji, right-to-left text and HTML | returns unchanged when read back |
| D3 | handle resolved, box left empty | the file holds neither handle nor DID, and the preview agrees |
| D4 | box ticked | identity is present and marked `unauthenticated` |
| D5 | preview | lists every value in the file |
| D6 | download | makes no network request and leaves stored data as it was |
| D7 | no points, or more than the limits | the button explains why it is unavailable |
| D8 | file name | made of letters, digits and hyphens only, whatever the workspace is called |
| D9 | Evidence view and all 26 phase 1 controls | still pass; the record file is byte-identical |
| D10 | workspace table at 360 px | all four columns readable without sideways scrolling |

### P2-B · Import in Studio

| Id | Case | Required result |
|---|---|---|
| T1 | registered example | shown in full; the chosen point fills title and question; "Still needed" lists the four gaps |
| T2 | registering without completing it | refused by the existing validator; no workspace exists afterwards |
| T3 | each single gap left open | refused each time |
| T4 | the same draft completed by hand | registers, and the workspace equals one registered from that text directly |
| T5 | a draft with `status`, `result`, `verdict`, `accepted`, `command`, `path` or `backend`, at any level | unreadable |
| T6 | duplicate keys, a wrong format label, invalid UTF-8, oversized file, too many points, wrong types, deep nesting | unreadable each time, with a stable error code |
| T7 | one byte changed after download | a different SHA-256 is shown, and the page explains that it identifies the bytes only |
| T8 | HTML, scripts and control characters in every text field | shown as text |
| T9 | import | starts no job, uses no checker, writes no workspace and makes no outside request |
| T10 | request from another origin, or without the session key | refused, as for every request |
| T11 | declared identity present | shown as unauthenticated, and absent from the operator field and the registration |
| T12 | reading labels | shown at import, absent from the registration |
| T13 | existing Studio suites and the P2-0 procedure, with its base moved to the candidate | PASS |

### End to end

| Id | Case | Required result |
|---|---|---|
| E1 | a point written on sister.now, downloaded, imported, completed, executed with consent, frozen and replayed | the result comes from the pinned kernel; sister.now still says `Draft` |
| E2 | the same for a false statement | the refusal or failure is shown, and nowhere becomes a pass |

### Do the controls bite?

Altered copies must each be caught: identity included without the box (D3); preview omitting a value (D5); unknown fields accepted (T5); a placeholder text in place of `null` (T2, T3); import registering at once (T9); labels copied into the registration (T12); text set as HTML (T8).

## Outside this phase

Sending results from Studio back to sister.now (phase 3), several evidence records, accounts, hosted Studio, uploads to sister.now, a merge to `rlt-rv` main, SDK-004D, OXI O4, F1-C1, Veil and CSLib.

## Decisions for Dan

1. **Approve P2-0's re-based procedure** as the way to bring today's Studio under acceptance.
2. **Choose the order.** Suggested: P2-0 joins the VPS queue after O3 and F1, and P2-A is built meanwhile and held undeployed until P2-B is accepted, so the public page never offers a file that nothing opens.
3. **Confirm that identity is left out by default** and reading labels stay out of the registration.
4. **Confirm D10**, a small layout correction that is separate from the handoff.
