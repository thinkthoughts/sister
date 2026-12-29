# Repository availability — Quantum Sister outreach

Reviewed: 2026-12-29. These are source-intake records, not build or verification results. Nine RLT forks are recorded, including the QECLean companion fork; their upstream identities have been checked.

| Paper / release | Public code or artifact located | Scope | RLT fork |
|---|---|---|---|
| 2612.16272 | None confirmed | Theory paper; public repository not located | — |
| 2610.37635 | None confirmed | Theory paper; public repository not located | — |
| 2611.37195 | None confirmed | Public repository not located | — |
| 2612.27300 | [EquaCert](https://github.com/qc-outreach/EquaCert), [paper-listed archive](https://doi.org/10.5281/zenodo.24562505) | Repo README explicitly links paper and Agda/Lean proofs; archive DOI is listed but not independently retrieved | [Fork](https://github.com/thinkthoughts/EquaCert) |
| 2612.13173 | [qatlib](https://github.com/quantum-atlas-ai/qatlib) | Paper library | [Fork](https://github.com/thinkthoughts/qatlib) |
| 2612.13462 | None confirmed | PauliVerify named in paper; public repository not located | — |
| 2612.41007 | [formal-quantum-computation](https://github.com/google-deepmind/formal-quantum-computation) | Related upstream Lean library/P450 specification; not the complete FeMoco-76 artifact | — |
| 2610.17708 | [quantum-formal-verification](https://github.com/qedia/quantum-formal-verification) | QEDIA library | [Fork](https://github.com/thinkthoughts/quantum-formal-verification) |
| 2610.17286 | [QCryptLean](https://github.com/maorbenshahar/QCryptLean) | Linked by coauthor's [project announcement](https://kfirsuli.github.io/news/2026-machine-verified-qkd/) | [Fork](https://github.com/thinkthoughts/QCryptLean) |
| 2612.13595 | None confirmed | Public repository not located | — |
| 2612.04231 | [LuWu_Quantum_Compiler](https://github.com/ZhangTao1999/LuWu_Quantum_Compiler) | Paper-linked implementation and benchmarks | [Fork](https://github.com/thinkthoughts/LuWu_Quantum_Compiler) |
| 2610.30216 | [Lean-QuantumAlg](https://github.com/QudeLeap/Lean-QuantumAlg) | Paper-linked Lean library | [Fork](https://github.com/thinkthoughts/Lean-QuantumAlg) |
| 2611.09822 | [formal-quantum-computation](https://github.com/google-deepmind/formal-quantum-computation) | Paper-linked library; discovered programs on the discoveries branch | [Fork](https://github.com/thinkthoughts/formal-quantum-computation) |
| 2611.21236 | [QECLean](https://github.com/QECLean/QECLean), [bb-distance-lean](https://github.com/QECLean/bb-distance-lean) | Main paper library and companion proof artifacts; existing RLT base-complex research | [Companion fork](https://github.com/thinkthoughts/bb-distance-lean) |
| Quantum Topology in Lean (2026-12-23) | [quantum-topology](https://github.com/formal-math-library/quantum-topology) | Research release; [bounded roadmap](https://github.com/thinkthoughts/quantum-topology/blob/e0e039ccfc308dedba60aa15e924b7b2c2702495/research/RLT-QTOP-001A/ROADMAP.md) proposed, NOT_RUN | [Fork](https://github.com/thinkthoughts/quantum-topology) |
| 2612.42871 | None confirmed | Paper-specific repository not located; [RLT conditional math note](2612.42871/NOTE.md) | — |

The seven previously recorded upstream GitHub repository identities were checked; QECLean is linked by the paper and current upstream README, and GitHub confirms the companion fork identity. For the nine RLT forks, including quantum-topology, GitHub reports the expected upstream relationship. The FeMoco row identifies the same upstream library as a related dependency, not a complete FeMoco artifact. Add future fork links only after confirming identity and upstream relationship. Check licensing and scope before new forks or artifact redistribution. No claim is made that unlocated repositories do not exist.

## Research intake policy

Keep fork default branches unchanged until a concrete research task is selected. Existing per-paper research records describe proposed scopes; these are not registrations or acceptance claims. When work is approved, use a dedicated RLT research branch, pin the upstream commit and toolchain, register one claim and its correspondence, replay or formalization procedure, dependency audit, registered negative controls and independent acceptance gate before implementation. Fork creation itself is not evidence of author participation or verification.

## QpiAI intake (2026-12-29)

| Research lead | Related platform | RLT research / fork |
|---|---|---|
| [2612.40595](arxiv-2612.40595.md) | [quantum-sdk](https://github.com/qpiai/quantum-sdk); not confirmed paper-specific | [Fork](https://github.com/thinkthoughts/quantum-sdk), RLT-QPI-001A registered |
| [2610.08185](arxiv-2610.08185.md) | Same platform; primary paper source lock pending | Same fork, RLT-QPI-002A registered, source gated |
| [Strategic SDG 5 outreach](qpiai-sdg5.md) | [anchor](https://github.com/qpiai/anchor), [retreval](https://github.com/qpiai/retreval) | [anchor](https://github.com/thinkthoughts/anchor), [retreval](https://github.com/thinkthoughts/retreval); technical proposals only |

Dan reports three forks. GitHub metadata confirms the three named RLT repositories exist; parent/source relationship was not exposed in the connector response. The SDK fork is pinned to commit 366788bb0c632aa85b0d943ada64fc403b55a759 for both registered protocols (NOT_RUN). Neither paper's implementation repository is confirmed; no verification or clinical outcome is claimed.
