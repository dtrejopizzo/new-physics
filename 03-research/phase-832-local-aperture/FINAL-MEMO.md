# CLOSED · Finite spatial aperture excludes uniform prefix readout

## Record check

[831](../phase-831-transition-band/FINAL-MEMO.md) allows arbitrary bounded spatial synthesis. [830](../phase-830-energy-factor-access/FINAL-MEMO.md) uses a tensor prefix repeated on an infinite suffix. Here support is imposed before compression to the energy band. [Search limitations](bibliography/). Priority pending.

## LAP1 · PROVED · A summable contrast budget

Use the positive band of TBW1, velocity v>0, interval I of length l>0 and free interaction picture. The free restriction to I at time t is

    (R_t ψ)(x) = ∫band exp(i E (x/v−t)/ℏ) ψ(E) dE / sqrt(2πℏv).

Plancherel makes R_t a contraction. Its squared Hilbert–Schmidt norm by integration of the squared kernel is D=l Δ/(2πℏv). Use an arbitrary initially independent pointer, purified with ready vector η, and absorb all pointer-only dynamics into the frame. Require the interaction in angular frequency units to be

    G_t = (R_t* ⊗ I) B_t (R_t ⊗ I),     B_t=B_t*,   ||B_t||≤b(t),
    g_t=∫₀ᵗ b(s) ds,    g=g_T<∞.

Here B_t acts on aperture wave functions and memory, with measurable bounded-operator dynamics (assume norm measurability). This permits arbitrary mixing inside the interval and includes spatial multiplication. Band compression itself is nonlocal. The price is on the precompression operator and cannot be inferred from the compressed norm. No postselection or separate measurement on the outgoing particle is allowed. Pointer POVMs include the failure flag. Mixed ready states work by tensoring everything with identity on the purifier.

For any orthonormal input family ψ_j let p_j be the final pointer law and p₀ the law with coupling off (use indices j≥1). With TV the supremum event difference,

    sum_j TV(p_j,p₀) ≤ D (g+g²).

Proof. Write u_j=ψ_j tensor η, U_t for the interaction propagator and e_j(t)=(U_t−I)u_j. Norm integrability gives the unitary propagator by the convergent time-ordered series (order n bounded by g_t^n/n!, unitarity by differentiating products with the adjoint and inverse evolution). The backward Duhamel identity e_j(t)=−i∫₀ᵗ U(t,s)G_s u_j ds and Minkowski give

    (sum_j ||e_j(t)||²)^(1/2) ≤ sqrt(D) g_t.

Indeed sum_j ||R_s ψ_j||²≤D by Bessel. For any finite selection of indices choose separate self-adjoint pointer contractions F_j, lifted by identity on the particle. In the forward identity e_j(T)=−i∫₀ᵀ G_s(u_j+e_j(s)) ds use Cauchy–Schwarz across j. The aperture norms of F_j u_j have squared sum ≤D, and those of u_j+e_j(s) have root sum of squares ≤sqrt(D)(1+g_s). Hence

    sum_j |⟨F_j u_j,e_j(T)⟩| ≤ D(g+g²/2).

Expand each final expectation about u_j. Twice this cross bound plus the squared error sum is ≤2D(g+g²). Choosing F_j equal to twice a pointer event effect minus identity and taking event suprema separately proves the assertion, then take increasing finite sums. Thus at most D(g+g²)/γ orthogonal inputs can each differ from baseline by TV at least γ>0 under this one fixed protocol. This counts departures from baseline, not reliably decodable symbols.

## LAP2 · PROVED · Trace ideal and exact uniform error

For a fixed event with induced band effect E and baseline probability p, the self-adjoint difference C=E−pI has trace norm at most D(g+g²). Indeed on any finite orthonormal system the sum of absolute diagonal entries is bounded by LAP1. Positive and negative spectral spaces outside any gap around zero must have finite dimension by this test, so C is compact by spectral truncation. Applying the bound to eigenvectors gives the trace norm assertion.

Let X be a prefix effect in N_k, with smallest and largest prefix eigenvalues a,b. Each occurs on an infinite orthonormal suffix family. Along either family the event probabilities of any local protocol tend to the same p. Consequently

    ||E−X|| ≥ max(|a−p|,|b−p|) ≥ (b−a)/2.

A pointer-only coin with probability (a+b)/2 attains the last bound. In particular a nontrivial prefix projection has optimal uniform error exactly 1/2. Any exact prefix-valued POVM in this class is state independent, since every event is scalar. Even protocols with arbitrarily large but individually finite g cannot improve the uniform binary optimum. The triviality concerns the intersection of two measurement classes. Local effects outside the prefix algebra can be informative.

## LAP3 · PROVED · A finite replication test and the prior loophole

On m orthogonal copies of each extreme prefix eigenvector, suppose the same binary protocol has probability error ≤ε on every copy. The triangle inequality for each pair gives

    m max(0,b−a−2ε) ≤ D(g+g²).

This is a falsifiable resource condition for a specified set of test inputs, without taking an infinite suffix. At fixed peak precompression energy Λ and duration T one can substitute g≤ΛT/ℏ. Neither a lower bound on average error for the EFA prior nor an impossibility of all local inference follows. For example finite-rank compressions P_n X P_n with P_n increasing strongly to I approximate X in expectation on each normal state by trace-class approximation, and in prior mean by bounded convergence. They satisfy the scalar-plus-compact form but may have divergent trace budget. This observation does not implement them locally.

## OPEN

Quantify prior-weighted readout loss using the actual time-dependent concentration operator and a fixed action budget, allowing effects outside the prefix algebra. The result here rules out the specific uniform simulator. It does not establish a universal thermodynamic ceiling or decide power stability for the physically accessible experiment.
