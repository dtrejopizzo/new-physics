# CLOSED · Uniform aperture tomography without a particle cap

## Record check

[919 MEAR2](../phase-919-many-electron-aperture-rate/) synthesizes band sine modes. Its fixed-sector constants cannot be taken uniform. [917](../phase-917-energy-counter-resolution/) distinguishes an energy budget and hard support. Here all moments are estimated before sector inversion and pairing is an explicitly priced-in-assumptions resource. [Search](bibliography/). Priority pending.

## UPTM1 · PROVED · Consistency threshold

Keep 919's compact band, fixed a,M>0, vacuum-loss aperture and total anchored time second moment ≤M². Remove the particle cap. Take N independent copies, at most k≥1 simultaneous counters per copy, arbitrary settings across copies and expected source half trace distance. Compare two models:

* G: gauge invariant normal densities and passive counting.
* P: parity invariant normal densities and counting after calibrated finite-dimensional real special orthogonal rotations of aperture Majoranas, including rotations mixing creation with annihilation. A shared phase convention with the source is supplied. Extra uncounted modes are allowed in the rotation.

Put L=log N/log log N for sufficiently large N. For fixed a,M there are positive constants c,C such that

    c max(k^(−3), L^(−1)) ≤ risk G ≤ C max(k^(−1), L^(−1/2)),
    c max(k^(−3/2), L^(−3/4)) ≤ risk P ≤ C max(k^(−1), L^(−1/2)).

Thus in both matched models uniform consistency is equivalent to k tending to infinity. Passive counting alone on P has a strictly positive floor even without any bank cap. The rates within these brackets remain open. This is not a physical realization of a superconducting reference.

## UPTM2 · PROVED · Uniform upper bound

Retain the first d≤k sine modes at the source. Their true marginal extended by vacuum has error O_M(1/d) by the omitted count argument of 919, independent of sector and valid for parity coherences. The form sum controls the tail by the Dirichlet eigenvalues even for unbounded particle number, by monotone finite sums.

On these d modes each matrix unit is an ordered creation string times ∏(1−n_j) times a reverse annihilation string. Expand into ≤2^d normal products, dropping terms with repeated creation or repeated annihilation. Each has ≤d fields of either kind. Only charge-balanced entries in G and even total degree in P are needed. For each input sine replace it by R*g from MEAR2 with accuracy exp(−B d) for a sufficiently large fixed B. This strengthened version follows from the same proof with Taylor degree ceil(Hd), choosing H so H log(2H/(eπ))>B+2 and doubling that degree plus another copy for the moment cutoff. The synthesis norm stays ≤exp(C_(a,B) d log(d+1)). CAR field norms and telescoping bound the error of each normal product by 2d exp(−Bd)(1+exp(−Bd))^(2d). This estimate is on the full Fock space. No small unmeasured probability is multiplied by an inverse singular value. As in 919 the substituted moments equal normal aperture moments since the lost input complement is vacuum.

For G use 919's polarization with ≤3^d settings per product and estimator magnitude ≤(2 max(1,max_j ||g_j||))^(2d). For P work in an orthonormal basis of the span of all d tests. Each field is a linear combination of 2d self-adjoint Majoranas c_(2j−1)=a_j+a_j*, c_(2j)=i(a_j*−a_j) with coefficient sum ≤2√d max_j ||g_j|| by Cauchy–Schwarz. Expand every even product and reduce repeats by the CAR. Each resulting even string of distinct Majoranas, up to a known phase, is a product of ≤d occupation signs after rotating them in ordered pairs onto canonical axes (−i c_(2j−1)c_(2j)=1−2n_j). Complete the real orthonormal frame with positive orientation, reversing a measured axis and correcting its sign if necessary. This uses at most 2^(2d) string settings and coefficient sum ≤exp(C d² log(d+1)). The rotation is a valid even unitary operation since exponentials of c_i c_j times half angles implement plane rotations by the CAR and plane rotations generate the special orthogonal group by elimination.

There are ≤4^d matrix entries. Use equal fresh-copy allocation over at most exp(Cd) settings, estimating bounded real and imaginary components by sample averages. Summing standard deviations times coefficient magnitudes and using unit trace norm of matrix units gives expected trace norm error at most

    8^d 2d exp(−Bd)(1+exp(−Bd))^(2d) + exp(C' d² log(d+1))/√N.

Choose B>log 8+2. Fit a nearest marginal density with the specified symmetry (or a finite 1/d net), and extend by vacuum. Taking d=min(k,floor(c₀√L)) with c₀ sufficiently small proves the upper bounds. This argument permits rare high sectors to contribute exactly to measured low-mode moments.

## UPTM3 · PROVED · Counter and symmetry obstructions

In G use the two disjoint Slaters of 919 MEAR4 with m=k+1. Their first 2m sine levels cost at most C m³, allowing a common mixture weight at least c_M m^(−3). The same argument gives the k bound. The one-electron sample lower bound there remains valid.

In P take m=2k+2 and the first m orbital Slater V. The states √(1−p)|vac⟩ ± √p V with p=min(1/4,M²/(π²m³)) satisfy the moment constraint because each occupied level costs ≤π²m²/4. Their source distance is 2√(p(1−p)). Every k-output pattern is a polynomial of degree ≤2k in aperture fields, even after the allowed rotations. Pulling through vacuum loss does not increase degree, so the charge gap m makes every cross element vanish. Induction on the classical transcript gives equal adaptive laws. This proves the k bound by triangle inequality. For purely passive measurements every effect is charge invariant, so already m=2 works for all k. The obstruction concerns full density loss in a fixed phase convention, not estimation modulo gauge.

## UPTM4 · PROVED · Collective sample obstruction from many-body coherence

For even m choose m orthonormal orbitals in the span of the first 2m sines cancelling the first m polynomial moments each (codimension ≤m). Use their Slater V with the same vacuum superpositions and p as above. Their cost is ≤pπ²m³. Each restricted orbital has norm at most b_m=√(2a/π) a^m/m! by the exponential remainder of 601. The vacuum-to-Slater cross term after discarding the exterior is exactly vacuum against the wedge of all restricted orbitals: every term containing any exterior particle traces to zero. By the Gram determinant bound this wedge has norm ≤b_m^m. Consequently the two aperture states have distance ≤2√p b_m^m. Even joint measurements on N copies have variation distance ≤2N√p b_m^m by telescoping and contraction. Choose the smallest even m≥3√L. Then m log b_m ≤−m² log m+O_a(m²) and m² log m/log N tends to 9/2. Thus the variation distance tends to zero. Integrating the source triangle inequality over the common outcome mass gives risk ≥√(p(1−p))(1−2N√p b_m^m), proving the sample bound.

The parity sample exponent rules out extending the fixed-cap one-electron rate uniformly to these parity states. It does not show an advantage of pairing on identical gauge invariant sources. Next determine whether the many-body coherence obstruction is sharp under the total time moment and what phase calibration it requires.
