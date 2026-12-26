# Research lead — arXiv:2610.37635

Recorded: 2026-12-26  
Status: exploratory lead; no RLT formalization, experimental result, or collaboration is claimed.

- **Paper:** Atul Mantri, *Classical Verification of Quantum Computation Beyond the Polynomial Hierarchy*, arXiv:2610.37635 (2026-10-27).
- **Source:** https://arxiv.org/abs/2610.37635
- **Initial public comment (user-supplied link):** https://x.com/Precedent_Vice/status/2136786473412341880
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv), [quantum repository](https://github.com/thinkthoughts/quantum).

## Connection to reciprocal verification

The paper establishes an oracle-relative result: there exists a classical oracle O and a language in EQP^O outside PH^O with a public-coin interactive proof, a classical polynomial-time verifier, an efficient quantum honest prover, perfect completeness, and soundness error at most 1/4. The construction uses a variant of recursive Fourier sampling.

A possible RLT collaboration would begin with the formal specification and independent Lean replay of a narrowly scoped completeness or soundness lemma, explicitly representing oracle access, verifier randomness, and the prover model. This would not establish the full complexity separation, unconditional verification of arbitrary quantum computations, or any physical-device result.

**Epistemic boundary:** Kernel replay can establish the stated mathematical relationship under its formal premises; it cannot remove the oracle qualification or establish that a physical quantum computation implements the modeled protocol.

The linked social discussion (including AI-generated commentary) is outreach context, not proof or experimental evidence.
