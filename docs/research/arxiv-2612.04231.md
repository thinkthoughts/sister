# Research lead — arXiv:2612.04231 (LuWu)

Recorded: 2026-12-26  
Status: exploratory lead; independent RLT verification proposed, not performed.

- **Paper:** Tao Zhang, Linghui Chen and Hui Zhai, *An Efficient, Universal and Scalable Quantum Circuit Optimizer*, arXiv:2612.04231v2 (2026-12-07).
- **Source:** https://arxiv.org/abs/2612.04231
- **Upstream repository:** https://github.com/ZhangTao1999/LuWu_Quantum_Compiler
- **Public discussion:** https://x.com/Precedent_Vice/status/2137031440722465134
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv).

## Connection to reciprocal verification

The authors report a deterministic optimizer discovered through human-AI collaboration, restricting graph edits to a sandbox of 17 elementary ZX rules. Its structural distance D tracks whether the diagram is directly readable as a circuit; D=0 is a structural criterion, not an independent certificate of semantic equivalence. The authors report exact unitary equivalence by construction and publish source code and benchmarks.

Proposed collaboration: pin a small unitary circuit and its optimized output; formalize the intended exact ZX semantics including phases and scalars; audit rule preconditions, boundary maps and input/output translations; obtain or instrument concrete rewrite traces and replay them independently; register deliberate invalid-rule, phase and boundary mutations before testing. Trace availability and replay completeness must be established rather than assumed. Numerical comparisons can complement, but do not replace, exact proof evidence.

**Epistemic boundary:** Sound rewrite rules do not establish correctness of an arbitrary implementation or rule instance. D=0 does not establish semantic preservation. Formal circuit equivalence does not establish hardware behavior, and performance benchmarks must be separately reproduced. No RLT method has yet been executed on LuWu; VERIFIED_PASS is not claimed.
