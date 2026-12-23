# SISTER-P1 deployment, 2026-12-22

**Deployed and checked.** Commit `976a9510f668eb8cd97a475b3ee348571f19a986`, replacing `8bba67fe1be6397865a2a68107af2fdeaee4e243`.

| Who | What | Record |
|---|---|---|
| Dan Hawkley, on the server | `tools/deploy.py install`: DEPLOYED | [output as reported](vps-output.txt) |
| Claude, over the public internet | [tests/live.py](../../../tests/live.py): 8 of 9 checks PASS, 1 NOT_RUN | [live.json](live.json) |
| Claude, in a signed-out browser on another network | the ninth check, source links: all three open | below |

## Findings

| Check | Result |
|---|---|
| Six site files | byte-identical to the commit |
| Security headers | all five on every file and on a missing page |
| Addresses | http redirects to https; `www` serves the same page and headers |
| quantum.sister.now | page digest `92dd7da2cfce…` as measured before the deployment, last changed 2026-12-17, none of the new headers |
| Evidence record, 1280 px and 390 px | complete text, all 12 stage descriptions, no sideways page scrolling |
| Privacy | reading the record leaves storage empty and contacts sister.now only |
| Workspace, both sizes | enter, handle, add, customize, reload, views, back and clear work; new rows say `Draft` |

**Source links.** The automated run could not open the InfinityTwo pages, because its own network refuses them, and recorded NOT_RUN. In the second browser, the register page shows the acceptance, the publication page shows both digests from the card, and the replay page shows the instructions.

Screenshots: [desktop](live-desktop-evidence.png), [mobile](live-mobile-evidence.png).

## Limits and notes

- Chrome and Chromium only. The mobile view is an emulated phone. The test answered the handle lookup itself, so Bluesky's live answer was not exercised.
- On a phone, the workspace table scrolls inside its own frame, and its Observation column starts out of view. This was so before phase 1, and a correction is proposed for phase 2.
- The replay page still opens with "held for independent acceptance". It shows the instructions as they stood in the accepted candidate; the publication page holds the result.
- The backup is on the server at `/var/backups/sister/before-976a951`. Its contents were not inspected from here.
