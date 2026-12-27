# Research lead — arXiv:2610.30216 (Lean-QuantumAlg)

Recorded: 2026-12-27  
Status: exploratory lead; independent RLT verification proposed, not performed.

- **Paper:** Lei Zhang, Mingrui Jing, Yusheng Zhao, Jiahong Liu and Xin Wang, *Lean-QuantumAlg: A Framework for AI Agents to Produce Quantum Algorithms that Humans Can Trust*, arXiv:2610.30216 (2026-10-21).
- **Source:** https://arxiv.org/abs/2610.30216
- **Repository:** https://github.com/QudeLeap/Lean-QuantumAlg (README cites this paper; Apache-2.0 license recorded by GitHub).
- **RLT fork:** https://github.com/thinkthoughts/Lean-QuantumAlg (GitHub parent and source confirmed).
- **Public social discussion:** None required; direct outreach sent 2026-12-27.
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv).

## Connection to reciprocal verification

The authors describe an Algorithm–Solves–Problem contract tying correctness, success probability, borrowed-state restoration and quantum/classical resource accounting to one execution in an explicit formal model. The repository includes examples such as Grover search and quantum phase estimation.

Proposed independent research: select one small Grover search contract, pin upstream source and toolchain, justify correspondence between intended problem, formal specification and execution model, audit actual dependencies and independently replay the proof. Register negative controls for changed success bounds, resource accounting or restoration obligations, where applicable. No replay, correspondence validation or negative controls have been performed.

**Epistemic boundary:** A kernel-accepted contract establishes the registered formal statement, not necessarily a faithful specification of the intended problem or measured physical runtime. Resource counts and actual hardware performance are distinct. No RLT acceptance claim is made. Work may proceed independently from public artifacts without requiring author involvement.
