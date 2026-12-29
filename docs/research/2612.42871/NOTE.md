# Explicit rational amplification parameters for Fibonacci quantum automata

**RLT-QFA-NOTE-001 · v1 · 2026-12-29**

Reading Level Test — Reciprocal Verification (RLT-RV), Quantum Sister research note.
Prepared with AI assistance for Dan Hawkley's RLT research program.

**Status:** expository mathematical companion with an explicit conditional parameter certificate; not peer-reviewed, not a Lean formalization, not an independent acceptance record. No new complexity-class separation is claimed.

## Abstract

Cem Say's preprint [1] constructs a two-way quantum finite automaton recognizing the unary Fibonacci language with bounded error in quadratic expected time, and establishes a classical sublogarithmic-space impossibility result. We isolate the amplification step of its two-qubit construction and supply explicit rational choices for the finite cutoff, decision threshold, margin and repetition count. Assuming the preprint's trigonometric separation and sampling law, the resulting decision rule has error below one third. Exact rational arithmetic checks the numerical margins without floating-point tolerances. We also identify elementary periodicity obligations on the classical side and specify the remaining correspondence and replay obligations for a prospective reciprocal verification.

## 1. Scope and source assumptions

Fix the unary language with lengths in the Fibonacci sequence $F_0=0$, $F_1=1$, $F_{k+2}=F_{k+1}+F_k$. Write $\varphi=(1+\sqrt5)/2$ and, for $n\ge 1$,

$$f(n)=n^2\sin^2(\pi n\varphi).$$

The following are imported mathematical results or model assumptions from [1], not independently established here:

- **A1 (Lemma 8):** for Fibonacci lengths, $f(n)<\pi^2/4$; for other positive lengths, $f(n)>25/9$.
- **A2 (Theorem 9, Eq. 8):** a completed sampling trial of the two-qubit automaton has a binary outcome with probability

$$P_n=\frac{(2+3/n+1/n^2)f(n)}{1+4(1+1/n)f(n)}.$$

- **A3 (Theorem 9):** successive reset trials have the required independent Bernoulli law, and a trial has expected cost $O(n^2)$ in the specified ideal automaton model.
- **A4:** the standard real inequality $\pi<22/7$ and Hoeffding's bound for independent bounded random variables.

The result below certifies an implication from these premises. In particular, neither specifying $P_n$ nor checking arithmetic demonstrates that a concrete implementation realizes A2 or A3.

## 2. Sampling law and finite-length estimate

For context, put $q=1/(n+1)$ and $\theta=\pi n\varphi$. If $J$ is geometrically distributed on the positive integers with parameter $q$, then

$$\mathbb E[\sin^2(J\theta)]=\frac{1}{2}\left(1-\operatorname{Re}\frac{q e^{2i\theta}}{1-(1-q)e^{2i\theta}}\right)
=\frac{(2-q)\sin^2\theta}{q^2+4(1-q)\sin^2\theta}.$$

Here the first equality follows from summing the absolutely convergent geometric series. Substituting $q$ gives A2. This calculation concerns the stipulated trial law, not the transition-level implementation.

Introduce the increasing function

$$g(x)=\frac{2x}{1+4x},\qquad x\ge0.$$

For $n\ge1$, let $t=1/n$ and $x=f(n)$. Subtracting gives

$$P_n-g(x)=\frac{t x[(3+t)+4(1+t)x]}{(1+4x)(1+4(1+t)x)}.$$

This is nonnegative. The upper bound $3t/4$ follows after clearing positive denominators: the difference between three times the denominator and $4x[(3+t)+4(1+t)x]$ is

$$3+(12+8t)x+32(1+t)x^2\ge0.$$

Consequently,

$$0\le P_n-g(f(n))\le\frac{3}{4n}.$$

This is a restatement and elementary derivation of the uniform estimate used in [1, Eqs. 9–11], not a new asymptotic result.

## 3. A rational certificate

**Proposition.** Under A1–A4, for all $n\ge400$, the binary trial law admits the fixed decision parameters

| Parameter | Value |
|---|---:|
| Finite cutoff $N$ | 400 |
| Threshold $\tau$ | $457/1000$ |
| Guaranteed margin $\eta$ | $1/1000$ |
| Independent trials $K$ | 1,000,000 |
| Count threshold $T=K\tau$ | 457,000 |

With $C$ the number of outcomes of the type having probability $P_n$, accept precisely when $C\le T$. The error is less than $1/3$ for either input class.

**Proof.** For Fibonacci lengths, A1 and $\pi<22/7$ imply $f(n)<121/49$. Monotonicity gives $g(f(n))<242/533$. Thus for all $n\ge400$,

$$P_n<\frac{242}{533}+\frac{3}{1600}<\frac{456}{1000}=\tau-\eta.$$

For non-Fibonacci lengths, A1 and the lower estimate of Section 2 imply

$$P_n>g(25/9)=\frac{50}{109}>\frac{458}{1000}=\tau+\eta.$$

Both rational comparisons are strict. Their slack is respectively $389/4264000$ and $39/54500$.

If $n$ is Fibonacci, an erroneous rejection entails $C/K>\tau$; otherwise an erroneous acceptance entails $C/K\le\tau$. In either case the corresponding one-sided Hoeffding bound is at most

$$\exp(-2K\eta^2)=\exp(-2)<1/3.$$

The last strict comparison follows from $e^2>1+2$. This proves the proposition. $\square$

Lengths below 400 are a finite exception table: accept exactly 0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233 and 377. This follows from the recurrence and strict increase from 1 onward (after the duplicate 1). The convention for length zero is explicit.

The cutoff and repetition count are constants independent of $n$. Assuming A3, the total expected time is therefore $O(n^2)$; a finite classical controller can count the fixed number of trials and outcomes. Its constant size is not optimized. The claim is an expected-time bound, not a deterministic time cap, hardware resource estimate or benchmark. The one-qubit cubic expected-time construction in [1, Theorem 10] is outside this note.

## 4. Classical-side obligations

Two elementary facts explain why an ultimately periodic unary language cannot capture Fibonacci membership.

**Periodic residues.** For a modulus $m\ge2$, the pair update

$$T(a,b)=(b,a+b)\pmod m$$

is a permutation of the $m^2$ residue pairs, with inverse $(a,b)\mapsto(b-a,a)$. Its orbit from $(0,1)$ therefore returns to that state within at most $m^2$ steps. Hence the Fibonacci sequence modulo $m$ is periodic from the beginning.

**Unbounded gaps.** For $k\ge2$, $F_{k+1}-F_k=F_{k-1}\to\infty$. Any infinite ultimately periodic subset of the nonnegative integers contains an infinite arithmetic progression of fixed positive step $p$. No such progression can be contained in the Fibonacci lengths: beyond a sufficiently large Fibonacci length, successive Fibonacci lengths are more than $p$ apart. In particular the positive unary Fibonacci language is nonregular.

The classical lower bound in [1, Theorem 12] needs more than nonregularity. It invokes a space-profile periodicity result and the bounded-error unary two-way probabilistic finite-automaton regularity result, and must connect those to the given worst-case $o(\log n)$ work-space model. Those reductions and their premises remain separate verification obligations. This note does not re-prove that lower bound.

## 5. Evidence and reciprocal verification plan

The accompanying [exact-arithmetic script](check_parameters.py) checks the two rational inequalities, the count threshold, rational exponent parameter, finite exception table, and residue-pair return for moduli 2–64. It also verifies that two deliberately unsuitable parameter choices fail the stated rational margin certificate. Those checks are exploratory author-side calculations, not preregistered negative controls or independent replay. The finite tests are not proofs of arbitrary-modulus periodicity.

| Obligation | Evidence now | Remaining |
|---|---|---|
| Numerical margin and count | Algebra above; exact arithmetic script | Independent replay and optional Lean proof |
| Trigonometric separation | Imported from [1], Lemma 8 | Independent formalization |
| Trial law | Geometric expectation derivation conditional on trial semantics | Transition-level correspondence, resets and independence |
| Expected cost | Imported model cost | Random-walk stopping-time proof and controller cost audit |
| Classical separation | Elementary periodicity and gap arguments above | Space-profile and bounded-error regularity reductions, matched model audit |
| Physical implementation | Not asserted | Only if a physical claim is undertaken: measured device correspondence and uncertainty |

A prospective RLT-RV acceptance should pin the paper revision, formal statement, actual dependencies, checker/toolchain and code; independently replay the proofs; register mutations before testing; and distinguish theorem validity, automaton correspondence and physical claims. A failed sufficient-margin certificate does not itself refute the underlying language-recognition theorem.

## 6. Conclusion

Explicit parameters replace an existential amplification choice with a small, replayable mathematical obligation. The note supplies a scoped conditional proof and exact numerical witnesses, while preserving the distinction between a theorem inside an ideal model, a concrete automaton implementing that model, and observed hardware behavior. The separation itself is credited to Say.

## References and outreach

1. Cem Say, *Polynomial-time quantum advantage in language recognition for all sublogarithmic space bounds*, [arXiv:2612.42871v1](https://arxiv.org/abs/2612.42871v1), especially Lemma 8 and Theorems 9, 10 and 12.
2. W. Hoeffding, *Probability inequalities for sums of bounded random variables*, JASA 58 (1963), 13–30.
3. [RLT-RV](https://github.com/thinkthoughts/rlt-rv) — Reading Level Test — Reciprocal Verification.
4. [Public X discussion](https://x.com/Precedent_Vice/status/2137926777825890679) and [conceptual infographic](infographic.webp). The illustration is AI-generated, not an acceptance record; its quadratic runtime label refers to expected time.
