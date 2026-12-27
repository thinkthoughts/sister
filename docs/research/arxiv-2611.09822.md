# Research lead — arXiv:2611.09822

Recorded: 2026-12-27  
Status: exploratory lead; independent RLT verification proposed, not performed. Outreach invitation sent 2026-12-27; awaiting reply.

- **Paper:** Sergey Shirobokov, Ben Jaderberg, Katerina Hristova et al., *Discovering formally verified quantum programs with AI*, arXiv:2611.09822.
- **Source:** https://arxiv.org/abs/2611.09822
- **Repository:** https://github.com/google-deepmind/formal-quantum-computation (README explicitly cites the paper).
- **Discovered programs:** https://github.com/google-deepmind/formal-quantum-computation/tree/discoveries/QuantumComputationDiscoveries
- **RLT fork:** https://github.com/thinkthoughts/formal-quantum-computation (GitHub confirms fork, parent and source).
- **Public X discussion:** https://x.com/Precedent_Vice/status/2137291995806904435 (user-supplied).
- **Related projects:** [Quantum Sister Outreach](https://quantum.sister.now/outreach/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv).

## Proposed reciprocal verification

The authors describe agent-generated quantum algorithms checked against formal specifications for correctness and cost in a Lean 4 library based on quantum Hoare logic. The upstream README distinguishes its core framework, specification library and discovered programs on the discoveries branch. Software is Apache-2.0; other materials are CC BY 4.0 according to the README.

Select one discovered program; pin the source, spec, cost model and toolchain; audit actual dependencies; independently replay the proof; document the correspondence between the intended problem, formal specification and cost metric; and register deliberately altered proof/specification/resource-bound controls before execution. Check whether the fork contains the discoveries branch before beginning. No build, replay, negative controls or acceptance run has been performed.

## Public discussion refinement

The X exchange distinguished proof validity, specification correspondence, resource guarantees and empirical quantum advantage. Axiom audits identify foundational assumptions; hashes and audits do not establish their truth. Resource guarantees are scoped to the registered cost model. Empirical advantage requires reproducible results against a matched classical baseline. The AI-generated diagram and subsequent textual corrections are conceptual discussion only, not an acceptance record.

The outreach invitation sent to the corresponding authors proposes independent work on public artifacts without requiring author time or immediate collaboration.
