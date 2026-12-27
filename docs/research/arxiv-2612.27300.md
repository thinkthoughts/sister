# Research lead — arXiv:2612.27300 (EquaCert)

Recorded: 2026-12-26  
Status: exploratory lead; independent RLT replay is proposed, not performed.

- **Paper:** Xiaoning Bian, Sarah Meng Li, John van de Wetering, and Yuan Feng, *EquaCert: Verifying Completeness Results for Quantum Circuits in Agda*, arXiv:2612.27300v1 (2026-12-16).
- **Repository:** https://github.com/qc-outreach/EquaCert (README explicitly links the paper and proof guides).
- **Paper-listed proof archive:** https://doi.org/10.5281/zenodo.24562505 (archive not independently retrieved).
- **Source:** https://arxiv.org/abs/2612.27300
- **Proof and code archive (reported in the paper):** https://doi.org/10.5281/zenodo.24562505 (version 1.0.0).
- **Initial public comment (user-supplied link):** https://x.com/Precedent_Vice/status/2136791389287678059
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv), [quantum repository](https://github.com/thinkthoughts/quantum).

## Connection to reciprocal verification

The authors report formalizing the main results of sixteen papers, correcting errors in two, and establishing completeness of seven equations (with structural wire laws) for four-bit reversible circuits over X, CX, and CCX. They provide an Agda framework and a Lean version whose theorem statements use Mathlib definitions.

Recommended priority: high for artifact intake and an independently registered replay study. A possible RLT collaboration would pin the archive and toolchain identities; inventory the actual theorem and proof artifacts in each system; compare their statements, circuit semantics, rules, and assumptions with the papers and each other; audit Lean axiom and Agda postulate dependencies; and run separately registered negative controls. Any cross-kernel correspondence claim requires evidence rather than inference from the existence of two implementations. The archive has not yet been downloaded or examined for this record.

**Epistemic boundary:** Acceptance by a proof assistant certifies a formal statement under its dependencies. Correspondence to the published claim, independent replay, and negative-control effectiveness are separate evidential obligations. No RLT VERIFIED_PASS verdict is claimed.

The linked social discussion (including AI-generated commentary) is outreach context, not proof or experimental evidence.

## Public discussion refinement — 2026-12-26

The [initial X discussion](https://x.com/Precedent_Vice/status/2136791389287678059) led to a Grok-generated conceptual diagram, refined through two corrections. The final wording is recorded here as research discussion, not as an EquaCert result or a normative change to RLT-RV.

**Cross-kernel agreement does not by itself establish semantic equivalence.**

| Proposed evidence obligation | Meaning |
| --- | --- |
| Statement correspondence | Establish an explicit correspondence between the meanings of the statements and disclose differences. Identical syntax or form is not required. |
| Dependency identity | Identify, pin, and audit each proof's actual dependencies, including axioms or postulates. Dependencies need not be identical across kernels. |
| Independent replay | Replay the specified proof artifacts using the pinned checkers and toolchains, with the independence and scope documented. |
| Registered negative controls | Pre-register altered or non-corresponding cases and expected outcomes; verify that the relevant checks reject them. |

A replay verdict is scoped to the registered obligations and evidence. Passing negative controls demonstrates rejection of those tested cases, not universal detection of every possible discrepancy. Semantic correspondence needs its own justification, which may include a formally checked translation or bridge theorem when feasible.

The final diagram is an AI-generated conceptual illustration only. No archive intake, cross-system equivalence proof, or RLT acceptance run has yet been performed. The original X link above is the thread reference; individual follow-up post URLs were not supplied.
