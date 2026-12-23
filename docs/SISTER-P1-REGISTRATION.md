# SISTER-P1 — One accepted record, read-only: registration

Registered 2026-12-22, before implementation. Base: `main` at `8bba67fe1be6397865a2a68107af2fdeaee4e243`. Approved by Dan Hawkley on 2026-12-22 as phase 1 of the [integration roadmap](https://github.com/thinkthoughts/rlt/blob/rlt-priority-register-001/plans/SISTER-STUDIO-INTEGRATION-ROADMAP.md). **Stop line: a reviewable candidate on this branch. Merging and deployment are Dan's.**

## Deliverables

1. **One record file**, RLT-RL-001B–D2, built by a script from pinned public commits.
2. **An Evidence view** that shows it, readable without making a workspace.
3. **Corrections to the page:** workspace rows say `Draft`; both `127.0.0.1` links are removed; the service that resolves handles is named; stored data can be cleared; a content security policy applies.

## Source pins

| | |
|---|---|
| Repository | `https://github.com/thinkthoughts/InfinityTwo` (public) |
| Publication commit | `19f30a24434deee43df8b206fbe811c46d0a37cd` |
| Accepted candidate | `e6cea62a198a6f485364864ce99bd822a8c86321` |
| Archive SHA-256 | `2ee3949d00f14f65e38654d124bcb68e76c99b6da834b420fc3bc1c78a656a55` |
| Manifest SHA-256 | `4080e2b804ed99fcf59cc392f9acc2155d8ad2329cb103781e17b8fb99bfb13a`, 36 sealed files |
| Acceptance state | Priority Register, `thinkthoughts/rlt` at `2bfd49b211f2b2e3561eb303b06162b3179af2e7` |

## Rules

- **Statuses are copied.** The verdict comes from the receipt, stage results from the sealed `stages.tsv`, and the acceptance state from the register. Title, claim and scope are a written summary, marked as such in the file.
- **The site runs no checker, and says so.** Its own digest check shows that the record file is the one the site was built with, and nothing about the mathematics.
- **Anything unreadable shows no status.** This covers a missing, altered or malformed record and any status word outside the vocabulary.
- **Status words are plain text.** No tick, badge or colour carries a verdict.

Acceptance states: `ACCEPTED (scope-qualified)`, `AWAITING INDEPENDENT ACCEPTANCE`, `PARTIAL — AWAITING INDEPENDENT ACCEPTANCE`, `DEVELOPER RESULT`, `WITHDRAWN`.
Check outcomes: `PASS`, `FAIL`, `DEVIATION`, `UNSUPPORTED`, `TIMEOUT`, `INCONCLUSIVE`, `BLOCKED`, `INCOMPLETE`, `NOT_RUN`.

## Controls

Every control has a stable id in [controls.json](../tests/controls.json). A control that did not run makes the result INCOMPLETE.

### Integrity

| Id | Case | Required result |
|---|---|---|
| I1 | rebuild from the pins | byte-identical to the committed record |
| I2 | one byte changed in the archive | builder refuses |
| I3 | manifest altered and the archive repacked, with a matching archive digest | builder refuses |
| I4 | sealed file altered, missing, added, duplicated, a link, or outside the archive root | builder refuses each |
| I5 | a status edited in the committed record | rebuild check fails, and the page shows no status |
| I6 | a stage result changed to FAIL, with archive and manifest digests recomputed | builder refuses: receipt and stages disagree |
| I7 | receipt naming another candidate; missing commit; register without the acceptance | builder refuses each |

### Privacy

| Id | Case | Required result |
|---|---|---|
| P1 | open the page, enter, read the record | requests go to the site's own origin only |
| P2 | submit a handle, then a DID | the handle makes one request, to `public.api.bsky.app`, carrying the handle alone; the DID makes none |
| P3 | read the record without a workspace | storage and cookies stay empty |
| P4 | Clear stored data | the stored workspace is gone, and the form is empty |
| P5 | shipped files | contain no loopback address |
| P6 | record file | holds no e-mail address, home path, host name or key; the published operator name is the one personal detail |
| P7 | script injected into the page; a request to another site | blocked by the content security policy |

### Presentation

| Id | Case | Required result |
|---|---|---|
| V1 | the accepted record | shows state, scope, result, both digests, both commits, date and operator, and "Recorded result. This page ran no checker." |
| V2 | a record like O3, without independent acceptance | shows `AWAITING INDEPENDENT ACCEPTANCE`; `ACCEPTED` appears nowhere |
| V3 | a record with a failed check, like Velvet C16 | the FAIL and its id stand in the summary beside the result |
| V4 | `UNSUPPORTED`, `TIMEOUT`, `NOT_RUN`, `INCOMPLETE` | shown as those words |
| V5 | a status word outside the vocabulary, an unknown field, or a link to another site | record unreadable, no status shown |
| V6 | HTML in a text field | shown as text |
| V7 | record absent; JavaScript off | no status shown |
| V8 | workspace rows, new and saved by the earlier version | `Draft`; `Registered` appears nowhere on the site |
| V9 | widths 360 and 1280 | no sideways page scrolling, text contrast at least 4.5:1, every control reachable by keyboard |
| V10 | a record that claims acceptance from a developer run only | record unreadable, no status shown |
| V11 | reading labels Fiction, Vague, Nonfiction | absent from the Evidence view |

### Preserved behaviour

| Id | Case | Required result |
|---|---|---|
| U1 | enter, customize, add a row, reload | the workspace returns with its id, name, source and rows |

Do the checks bite? The suite is also run against the base commit's page, where V8 and P5 must fail, and against altered copies of the new page, listed in the evidence.

## Outside this phase

Contact with Studio, uploads, drafts sent to Studio, several records, accounts, hosted Studio, `rlt-rv`, OXI O4, SDK-004D, Veil and CSLib. Test records for V2 to V6 and V10 exist only inside the test program, so the site never holds an invented record.

## Amendment 001, 2026-12-22, before the change

Dan Hawkley approved phase 1 subject to two corrections of the card, and gave their text: a new **Claim**, and a new **Credit** that names the author of the original archive, Dr. David Swanagon. The narrative says "replay configurations" throughout.

- **P6** required the operator's name to be the only personal detail. It now also allows the author's name, once, in Credit. Everything else in P6 stays.
- **V1** also checks that the narrative says "replay configurations" and leaves the word "engine" to the recorded stage descriptions, which stay exactly as sealed.

The other 24 controls are unchanged.
