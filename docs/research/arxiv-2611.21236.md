# Research lead — arXiv:2611.21236 (QECLean)

Recorded: 2026-12-27  
Status: existing RLT research; outreach invitation sent 2026-12-27; awaiting reply.

- **Paper:** Stavan Jain, Nithin Raveendran and Aws Albarghouthi, *Specifying & Verifying Quantum Error-Correcting Codes*, arXiv:2611.21236.
- **Source:** https://arxiv.org/abs/2611.21236
- **Paper library:** https://github.com/QECLean/QECLean (the paper names the earlier Stavan-Jain/QECLean URL).
- **Companion source:** https://github.com/QECLean/bb-distance-lean, pinned for the RLT audit at `a83cafad4d041427af4ddb54085493d3f9dd02d2`.
- **RLT fork of companion:** https://github.com/thinkthoughts/bb-distance-lean (GitHub parent and source confirmed).
- **Public X discussion:** https://x.com/Precedent_Vice/status/2125579911025004953 (user-supplied).
- **RLT research:** [registration](https://github.com/thinkthoughts/rlt/blob/6514e29a59e2805b7feded176763318afe05b1d5/docs/RLT-QEC-001.md), [002a census](https://github.com/thinkthoughts/rlt/blob/6514e29a59e2805b7feded176763318afe05b1d5/docs/RLT-QEC-002a.md), [002b boundary witnesses](https://github.com/thinkthoughts/rlt/blob/6514e29a59e2805b7feded176763318afe05b1d5/docs/RLT-QEC-002b.md).

## Existing evidence

RLT-QEC-001 registered the 90-qubit base-complex logical-floor target. QECLean was pinned at `f51011bd6d1af9e225a19a5d5ff672000f3c9d94`. The accepted and merged RLT-QEC-002a independently enumerated all 46 cycles of weight at most 7 (zero and 45 weight-6 cycles), and matched the pinned source set. RLT-QEC-002b checked boundary witnesses, both boundary-map ranks of 41, homology dimension 8, and a nontrivial weight-10 cycle, establishing the X-sector interval 8 ≤ d_X ≤ 10 at the evidence levels stated in the report. The reports include independent execution audit records. These are computational certificate results, not a new Lean proof or independent verification of the full paper.

The exact minimum, other sector, and the full 360-qubit distance-24 theorem are outside that accepted scope. Physical error correction and device performance are separate empirical obligations. No author endorsement or collaboration is claimed.

## Outreach

The invitation was sent to Stavan Jain, sharing the existing accepted reports without asking for immediate time commitment. Future extension requires a new registered scope and independent acceptance procedure.
