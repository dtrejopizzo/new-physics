# CLOSED · Finite aperture separation

## Record check

[Pulse](../phase-125-quartic-loading/FINAL-MEMO.md), [thermal comparator](bibliography/). Priority OPEN.

## CTL1 · PROVED · Contrast

Use dimensionless x=k_B Θ t/ℏ at positive temperature. On L²(R) take self-adjoint h=−i∂ on H¹(R) by Fourier multiplication by real frequency on its maximal domain. Extend by zero on two register modes. The gauge invariant quasifree input has covariance F(h), F(u)=1/(1+exp u). Choose four consecutive disjoint open intervals of length L=4000, starting at s=0,L,2L,3L. On each use the normalized packet

    sqrt(2/L) sin(π(x−s)/L) exp(i ε x)

extended by zero, with respective ε=−e,e,−e,e for A and B, e=ln 4. Zero endpoint values ensure H¹ membership. The residual (h−ε)f is orthogonal to all selected modes by sine-cosine integration and disjoint supports and has norm r=π/L. Write P for the six-mode projection. The compressed covariance differs from the diagonal input of phase 125 by norm ≤r/2 since each packet column differs by ≤r/4 by spectral calculus and |F′|≤1/4, and the two register columns are exact. Thus every number conserving quadratic rotation on P has b≤3/5+r by the extremal Rayleigh quotients. This persists under randomized choice.

Apply the swap and pulse of QTL2 in this plane. After the swap, the forward and reverse configurations differ in register charge, so their coherence vanishes since B is now an independent fair pair and they differ in B+ occupation. At full rotation even this coherence condition is unnecessary. Each pattern probability is a determinant with occupied columns from the four-mode covariance and vacant columns from its complement. Indeed expand vacant factors as one minus occupation and apply the quasifree determinant rule to each subset. Each column has norm at most one and changes by ≤r/2. Telescoping and Hadamard bound each determinant error by 2r. The initial swapped imbalance errs by ≤r. Hence |b−81/125|≤5r.

## CTL2 · PROVED · Work including the exterior

Let D be final minus initial one-body covariance. Even local unitaries commute with exterior observables so QDQ=0 for Q=1−P. Define dimensionless mean work by the finite form pairing

    W = tr(P h P P D P) + 2 Re tr((Q h P)* Q D P).

This is the bare energy change obtained by replacing h with bounded spectral truncations and pairing with finite rank D, then passing to the limit on the six domain vectors. Equivalently for each bounded truncation compress further to increasing finite spaces containing P, where second quantization gives this change directly, and take the strong limit first. No infinite sea energies are subtracted. Since D is a difference of positive contractions and QhP has four singular values r, the second term costs at most 8r in absolute value. The first equals e b exactly. The swap puts the fair pair into B, raising compressed energy by e times the swapped imbalance, and the pulse preserves compressed energy minus e Z by its two connected configurations.

Using π<4 and ln 4<1.39 (sum the exponential series through order six at 1.39), W≤1.39·0.653+0.008<0.92. Thus at this cap the pulse gives b>0.643 versus b<0.601 for every quadratic loader on the same modes. The full swap alone is feasible by the same work estimate.

## Scope

This is an ideal interaction-picture unitary on stored packets in an aperture of duration 16000 ℏ/(k_B Θ). It compares normalized branch contrast, not success probability. Arbitrary access outside P, capture and reset costs, pulse synthesis, and interacting input baths remain uncontrolled. Next quantify tolerance to imperfect causal storage and release.
