# Research lead — arXiv:2612.13173 (Qatlib)

Recorded: 2026-12-26  
Status: exploratory lead; independent RLT replay is proposed, not performed.

- **Paper:** Ming-Yang Tan, Guo-Ping Guo, and Zhao-Yun Chen, *Containing error propagation across quantum algorithm papers: from rebuilding proofs to formalization*, arXiv:2612.13173v1 (2026-12-08).
- **Source:** https://arxiv.org/abs/2612.13173
- **Repository:** https://github.com/quantum-atlas-ai/qatlib
- **Project documentation:** https://quantum-atlas-ai.github.io/qatlib/en/
- **Public social discussion:** None required; direct research outreach.
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv), [quantum repository](https://github.com/thinkthoughts/quantum).

## Connection to reciprocal verification

The authors report that composition errors involving mismatched hypotheses account for approximately three quarters of the cases in their study whose main conclusions were weakened or refuted. Their Lean 4 library Qatlib uses unified mathematical definitions to support the reuse of quantum algorithm results. Its documentation describes a three-layer, one-way dependency architecture: foundations, reusable concepts, and paper-specific results.

Recommended priority: high for a narrowly scoped artifact intake, not a full-library build. A possible collaboration would select one documented cross-paper reuse or correction, pin its repository and dependency versions, compare formal statements and assumptions with the source papers, audit actual axiom dependencies, and independently replay the proof with pre-registered negative controls. No Qatlib artifact has been independently checked during this intake.

**Epistemic boundary:** A theorem's kernel acceptance does not, by itself, establish that it accurately represents a cited result or that a downstream application meets the original hypotheses. Claim correspondence and valid composition require their own evidence.

The numerical findings above are author-reported, not RLT replication results.
