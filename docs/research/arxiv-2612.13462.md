# Research lead — arXiv:2612.13462 (PauliVerify)

Recorded: 2026-12-26  
Status: exploratory lead; no RLT formalization, replay, experimental result, or collaboration is claimed.

- **Paper:** Matthew Tremba, Paul Hovland, Jan Hückelheim, and Ji Liu, *Beyond Exact Equivalence: Verifying Approximate Quantum Compilation with Pauli Propagation*, arXiv:2612.13462v1 (2026-12-08).
- **Source:** https://arxiv.org/abs/2612.13462
- **Implementation:** The paper describes Julia with PauliPropagation.jl v0.7.3 as backend; a public PauliVerify artifact was not confirmed during intake.
- **Initial public comment (user-supplied link):** https://x.com/Precedent_Vice/status/2136797532693188661
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv), [quantum repository](https://github.com/thinkthoughts/quantum).

## Connection to reciprocal verification

PauliVerify calculates lower and upper bounds on process infidelity from Pauli-generator images and accounts for truncated propagation. If L <= I(U,V) <= U_bound and the permitted tolerance is eta, the decision policy is:

- ACCEPT if U_bound <= eta.
- REJECT if L > eta.
- INCONCLUSIVE otherwise.

This is a tolerance-scoped circuit-equivalence decision, not an assertion of exact equality or physical hardware fidelity. The authors report tests with injected compiler errors and verification of structured circuits with up to 128 logical qubits; these are reported results, not independent RLT results.

A possible collaboration would formalize a narrowly scoped infidelity bound or the three-way decision policy in Lean, explicitly capturing the interval enclosure, truncation error, arithmetic assumptions and tolerance, then independently replay the proof and exercise registered boundary cases. Where code and benchmarks are available, the correspondence between computed bounds and the mathematical enclosure could be investigated separately.

**Epistemic boundary:** A sound policy applied to a verified mathematical enclosure establishes only the stated tolerance-relative claim. A computed interval needs its own correctness evidence; physical hardware performance needs its own observations.

## Public discussion refinement — 2026-12-26

The AI-assisted X discussion identified potential registered controls: zero truncation, an interval straddling the tolerance, equality at the acceptance boundary, early rejection using a sufficient lower bound, and cases where the computed enclosure fails to contain a known reference infidelity.

These are proposed tests, not executed results. A proof of the three-way policy is conditional on a valid enclosure; truncation accounting and numerical implementation correspondence require separate evidence. The social exchange is outreach context, not acceptance evidence.

### Final conceptual refinement

The revised Grok-generated illustration in the linked public discussion identifies RLT-RV as **Reading Level Test — Reciprocal Verification** and labels all three checks as proposed, not completed. The truncation error delta is the error associated with discarded Pauli coefficients during propagation, not necessarily a series-tail bound.

| Proposed verification obligation | Evidence needed |
| --- | --- |
| Enclosure correctness | Justify that the computed interval [L,H] contains the process infidelity, under the stated arithmetic and circuit assumptions. |
| Truncation accounting | Justify the contribution of discarded Pauli coefficients to the enclosure, including accumulation through propagation. |
| Verdict correctness | Prove the conditional decision rule: accept when H <= eta, reject when L > eta, and otherwise return inconclusive. |

**Transferable principle:** A correct decision procedure cannot compensate for an incorrect enclosure. These obligations are separate but related; the verdict is conditional on the enclosure's validity.

The diagram remains conceptual only and is not a PauliVerify acceptance record. No new formalization, numerical replay, or acceptance evidence is claimed.
