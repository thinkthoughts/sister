# Research lead — arXiv:2612.41007 (FeMoco)

Recorded: 2026-12-26  
Status: exploratory lead; independent RLT replay is proposed, not performed.

- **Paper:** Hao Wu and Honghui Shang, *Reducing the Cost of Formally Verified Quantum Phase Estimation for FeMoco*, arXiv:2612.41007v1 (2026-12-24).
- **Source:** https://arxiv.org/abs/2612.41007
- **Upstream library and P450 specification:** https://github.com/google-deepmind/formal-quantum-computation
- **Artifact availability:** The authors state that their FeMoco-76 Lean specification and verified P450 and FeMoco circuit artifacts will be available upon publication or reasonable request (data and code availability, p. 5). Their artifacts have not been obtained for RLT replay.
- **Public social discussion:** None required; direct research outreach.
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv), [quantum repository](https://github.com/thinkthoughts/quantum).

## Connection to reciprocal verification

The authors report comparator-checked proofs of a capped RMS energy-readout error of at most 1 mHa for normalized eigenstates in a specified 113-electron sector of a fixed-point 76-orbital FeMoco Hamiltonian. They report a 9.02% reduction of T gates against their own baseline, to approximately 2.50 billion on 734 logical qubits. Their 6.454-hour magic-state supply estimate assumes four factories and the specified resource model.

A possible RLT collaboration would obtain and pin one complete verification artifact, reproduce the comparator run against the fixed specification, independently audit actual dependencies and check correspondence between the stated energy and cost claims and the formal statements. Registered controls could distinguish a changed energy specification, an altered cost claim, or a mismatched Hamiltonian from the original candidate. No such controls have been executed.

**Epistemic boundary:** A capped RMS bound for a fixed Hamiltonian and sector is not an uncapped per-shot error guarantee, a bound for the original molecule, or a physical hardware measurement. A verified logical-resource count is distinct from a physical runtime estimate under a particular factory architecture. Neither substitutes for physical correspondence evidence.

All numerical results are author-reported; this intake does not establish an RLT acceptance verdict.
