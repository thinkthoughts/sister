# Research lead — arXiv:2610.17708 (QEDIA)

Recorded: 2026-12-26  
Status: exploratory lead; independent RLT replay is proposed, not performed.

- **Paper:** Yuanjie (Collin) Ren, Zhicheng Zhang, Junyi Liu, Jinzheng Li, Yidi Qi and Mingsheng Ying, *QEDIA: Quantum Program Verification in Lean*, arXiv:2610.17708v2 (2026-12-06).
- **Source:** https://arxiv.org/abs/2610.17708
- **Upstream repository:** https://github.com/qedia/quantum-formal-verification
- **Public discussion:** [Initial comment](https://x.com/Precedent_Vice/status/2136806497120334036); [refinement](https://x.com/Precedent_Vice/status/2136806830206812194).
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv).

## Connection to reciprocal verification

The authors report a Lean 4 mechanization of QHL+ for programs combining quantum operations, classical variables and measurement-driven control, including soundness for partial and total correctness. Their examples include repeat-until-success circuits and quantum phase estimation. These are author-reported results, not independently accepted by RLT.

A proposed initial collaboration would pin a small measurement-controlled program and its correctness theorem, audit the actual axiom dependencies, independently replay the proof using compatible checkers, and justify the correspondence between the intended program/specification and the formal semantics. Registered negative controls could alter a postcondition, measurement-dependent branch or termination assumption; each expected outcome must be justified in advance. No replay or controls have been executed.

## Epistemic boundary

- **Formal derivability:** Kernel acceptance establishes derivability relative to its formal rules and assumptions. Axiom hashes bind artifact identity, not axiom truth.
- **Semantic correspondence:** A meaning-preserving mapping between the intended claim and the formal statement must be independently justified, not merely listed. Different representations may correspond; identical syntax does not guarantee correspondence.
- **Physical correspondence:** Claims about devices or observed behavior require separate empirical records, calibration and uncertainty bounds where applicable.
- **Scope:** VERIFIED_PASS is restricted to the registered claim, requirements and evidence at every layer. Independent replay, axiom audits and negative controls strengthen evidence without eliminating foundational assumptions or proving the adequacy of untested models.

The Grok-generated illustrations in the linked discussion are conceptual, not QEDIA acceptance records. Their example hashes and generic derivation are illustrative, not measured or audited artifacts.
