# Research lead — arXiv:2612.13595 (Quantum Spectral Verification)

Recorded: 2026-12-26  
Status: exploratory lead; independent RLT formalization proposed, not performed.

- **Paper:** Malte Schade, Rolando D. Somma, Guang Hao Low, Ryan Babbush, Scott Keating, Cyrill Bösch and Andreas Fichtner, *Experimentally Certifiable Quantum Advantage for Oscillator Model Verification*, arXiv:2612.13595v1 (2026-12-08).
- **Source:** https://arxiv.org/abs/2612.13595
- **Public discussion:** https://x.com/Precedent_Vice/status/2137027398331990230
- **Related projects:** [quantum.sister.now](https://quantum.sister.now/), [RLT-RV](https://github.com/thinkthoughts/rlt-rv).

## Connection to reciprocal verification

The authors report a quantum spectral verification method for coupled oscillator networks, using classically processed experimental responses to certify a spectral truncation threshold and a conditional a priori quantum runtime upper bound. They distinguish a quantum oracle separation against a restricted comparison class, conditional end-to-end complexity claims under favorable certified parameters and classical hardness assumptions, and worst-case BQP-completeness for succinctly described networks.

Proposed collaboration: formalize one spectral threshold certificate and its connection to the runtime bound; pin the mathematical model and data inputs; register uncertainty, actual dependencies, threshold conditions and numerical enclosure requirements; independently replay the bound and test registered adverse changes to the threshold or cost assumptions. No such proof replay or controls have been performed.

**Epistemic boundary:** An input measurement, a valid mathematical certificate and a runtime upper bound are distinct records. Neither a certified bound nor oracle separation nor BQP-completeness demonstrates measured quantum advantage. An empirical comparison would require comparable end-to-end measurements under matched access, accuracy and confidence requirements. VERIFIED_PASS applies only to registered claims and evidence. The discussion is conceptual, not a QSV acceptance record.
