# Research lead — arXiv:2612.27300 (EquaCert)

Recorded: 2026-12-26  
Status: exploratory lead; independent RLT replay is proposed, not performed.

- **Paper:** Xiaoning Bian, Sarah Meng Li, John van de Wetering, and Yuan Feng, *EquaCert: Verifying Completeness Results for Quantum Circuits in Agda*, arXiv:2612.27300v1 (2026-12-16).
- **Source:** https://arxiv.org/abs/2612.27300
- **Proof and code archive (reported in the paper):** https://doi.org/10.5281/zenodo.24562505 (version 1.0.0).
- **Initial public comment (user-supplied link):** https://x.com/Precedent_Vice/status/2136791389287678059
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv), [quantum repository](https://github.com/thinkthoughts/quantum).

## Connection to reciprocal verification

The authors report formalizing the main results of sixteen papers, correcting errors in two, and establishing completeness of seven equations (with structural wire laws) for four-bit reversible circuits over X, CX, and CCX. They provide an Agda framework and a Lean version whose theorem statements use Mathlib definitions.

Recommended priority: high for artifact intake and an independently registered replay study. A possible RLT collaboration would pin the archive and toolchain identities; inventory the actual theorem and proof artifacts in each system; compare their statements, circuit semantics, rules, and assumptions with the papers and each other; audit Lean axiom and Agda postulate dependencies; and run separately registered negative controls. Any cross-kernel correspondence claim requires evidence rather than inference from the existence of two implementations. The archive has not yet been downloaded or examined for this record.

**Epistemic boundary:** Acceptance by a proof assistant certifies a formal statement under its dependencies. Correspondence to the published claim, independent replay, and negative-control effectiveness are separate evidential obligations. No RLT VERIFIED_PASS verdict is claimed.

The linked social discussion (including AI-generated commentary) is outreach context, not proof or experimental evidence.
