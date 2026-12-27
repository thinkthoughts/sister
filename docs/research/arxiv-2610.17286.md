# Research lead — arXiv:2610.17286 (BB84)

Recorded: 2026-12-26  
Status: exploratory lead; independent RLT replay proposed, not performed.

- **Paper:** Maor Ben Shahar, Jonathan Morag, Dirk Englund and Kfir Sulimany, *Quantum Cryptography and Autoformalization in Lean*, arXiv:2610.17286v1 (2026-10-12).
- **Repository:** https://github.com/maorbenshahar/QCryptLean (linked by the coauthor's project announcement: https://kfirsuli.github.io/news/2026-machine-verified-qkd/).
- **Source:** https://arxiv.org/abs/2610.17286
- **Public discussion:** https://x.com/Precedent_Vice/status/2137024207343235337
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv).

## Connection to reciprocal verification

The authors report composable finite-key security for idealized entanglement-based BB84 against coherent attacks using a formal LOCC program and postselection. Their security definition compares real and ideal channels in diamond norm (Eq. 12); their bound includes the error-verification contribution and a postselection-weighted sum of privacy amplification, smoothing and parameter-estimation contributions (Eq. 19). Robustness is registered separately as an abort-probability obligation under the specified honest-input model (Sec. IV.C). A secure protocol can still always abort unless robustness is established separately.

Proposed collaboration: pin a complete proof artifact and the intended protocol; replay security and robustness statements independently; audit actual dependencies; justify the correspondence of protocol, finite-key bounds and formal statements; register negative controls for altered assumptions and bounds before execution. All claims are author-reported, not independently accepted by RLT.

**Epistemic boundary:** Neither composable security nor robustness in the idealized model certifies a deployed physical device. Physical correspondence requires separate evidence about how the implementation satisfies relevant assumptions. The Grok diagram is a conceptual illustration, not an acceptance record or an independently checked proof dependency graph.
