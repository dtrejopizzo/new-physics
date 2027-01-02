# The sign of a matched sea comparison
## Record check
[Design](DESIGN.md), [screen](bibliography/), [directional loss](../phase-2873-directional-loss/LAW.md), [reflection](../phase-2774-fisher-planes/LAW.md), [source](../phase-2777-source-geometry/LAW.md), [passive compression](../phase-2868-signal-price/LAW.md). Reopen 2873-7 by keeping excitation columns fixed, rather than dividing by a loss envelope. Exploratory real matrix scans suggested asymmetric filling. A draft scan used an incorrect one-particle score and was discarded. Only the diagonal rational examples below are evidence. The aperture radius was reduced using explicit Fourier tails.

## MS2874A · CONDITIONAL · Matched setting
At zero temperature inject the same two positive-band SG2777B Pauli partners f±=(U±iW)/√2 into either vacuum or a filled half-line below their support. Use the continuous mixture weights (1±y)/2 and local information at y=0. No herald advantage is present. For fixed two-row contraction K including η=.8 loss let u±=Kf± and A=KF K* for the chosen sea projector F. The endpoint covariances are A+u±u±*. Since the occupied band and both orthonormal orbitals are disjoint, A+u₊u₊*+u₋u₋*≤ηI. In each matched comparison K and the sources remain fixed. The asymmetric example uses a longer aperture and arbitrary passive row synthesis, not the priced star hardware.

## MS2874B · PROVED · Suppression under reflection
In a reflection-real row basis suppose A is real and u₋ is the conjugate of u₊. This includes the ideal LP2831 aperture before the circular readout since its rows are conjugate-reflection invariant up to the chosen basis and frequency occupations are real. Let S be the mean excitation covariance and s=tr S. Both endpoint determinants agree and so do the traces. Thus only the one-particle block carries score. Its derivative is imaginary skew Hermitian in the sense of i times a real antisymmetric matrix, with eigenvalues ±d. The real midpoint block anticommutes with that derivative up to its trace factor. As in FP2774B, J=4d²/p₁ with p₁ the common single mass, attained by circular counting. The numerator is unchanged by filling. For the vacuum p₁=s. For the sea,

    p₁−s = tr A−2 det A−2 tr(adj(A) S) ≥ (1−η) tr A,

because 2S≤ηI−A, adj(A) is positive and tr adj(A)=tr A. Therefore for nonzero signal contrast J_sea/J_empty ≤ s/[s+(1−η)tr A]. The inequality gives strict suppression for nonzero finite-window rows by LE2872D's Fourier argument. It is a statement about the ideal symmetry, not every error in the paid ball.

## MS2874C · PROVED · Fixed asymmetric receiver
Use two unit cosine profiles w₁,w₂ equal to A₁ translated to bands [−6,−4] and [−3,−1]. Define full-line analysis rows by the vectors

    √p f₊ + √.01 w₁ + √.12 w₂,     √p f₋,     p=.65.

The row Gram is diag(.78,.65)≤.8I. After division by √.8 a vacuum completion gives orthonormal rows, followed by independent loss. Change only the sea from empty to frequency ≤−3.5 to frequency ≤0. Then A=diag(a,0) for a=0,.01,.13 and the two excitation columns are unchanged. In order empty, first only, second only, both, the endpoint laws are

    X=(1−a−p,a+p,0,0),     Y=((1−a)(1−p),a(1−p),(1−a)p,ap).

The endpoints commute, so number counting is optimal. Fisher information at zero is Σ(X−Y)²/[2(X+Y)] omitting null terms. Coincidences occur only at the minus endpoint when the spectator is occupied, but the first-only outcome then has contamination. The two effects compete. The full counting distribution, including no click, is used.

## MS2874D · PROVED · Continuum and finite aperture
Restrict both analysis vectors to [−R,R] with R=50000 in SG2777 time units. Restriction preserves the contraction and the same vacuum completion procedure works for all three backgrounds. The actual restricted u± are identical across runs, though not exactly equal to the full-line values.

For the zero-extended cosine A_j on [−1,1] the distributional second derivative has total variation 2πj: the two derivative jumps contribute πj and the interior contributes (jπ/2)² times the absolute cosine integral 4/π. Twice integrating by parts gives Fourier tail amplitude ≤j/(2πt²) with the cycles convention, unchanged by translation in frequency. The effective index for either partner is at most ((7+24·9)/25+3)/√2<10. Thus each omitted partner tail has L² norm below 2R^(−3/2), and each omitted spectator tail below R^(−3/2). The sum of spectator coefficients is below one. The two-row HS perturbation is below 5R^(−3/2)<5·10⁻⁷.

For any incident endpoint covariance between zero and identity, the output covariance perturbation has HS norm ≤ twice the row perturbation by telescoping. Hence density trace norm error is ≤4√2 times the row perturbation by SP2868D, bounded by δ=3·10⁻⁶. This covers the filled continuum without a finite-sea approximation.

## MS2874E · PROVED · Singular stability
At y=0 write midpoint M and half difference H of the endpoint density matrices. The SLD satisfies (ML+LM)/2=H. In its eigenbasis |L_jj|≤1 on support since −M≤H≤M, taking zero off support. Hence the variational formula sup tr(2HL−ML²) can restrict to Hermitian contractions. Both M and H change in trace norm by at most δ. Thus the optimized score changes by at most 3δ. The same holds for fixed counts by applying the argument after dephasing. No minimum eigenvalue or inverse of a zero probability is needed.

## MS2874F · NUMERICAL · Sign reversal
The [rational check](checks/control.py) gives [full-line values and finite bounds](experiments/control.txt). The full-line scores are 13/20, 1183949/1821971 and 87737/133223 respectively. With the same finite receiver the first filling **decreases** information by more than .00016 versus empty, while the second **increases** it by more than .0085 versus empty. Both signs hold separately for number information and SLD information. Optimality of the fixed counters after truncation is not claimed. This disproves universal suppression at fixed excitation columns. The gain is local, modest and specific to a receiver, with no claim of beating the optimized empty-background experiment.

## MS2874G · OPEN · Physical comparison
The long aperture changes the physical resources relative to the short-window objective. Determine whether a positive SLD gain is possible at the original unit aperture for these same orbitals under arbitrary two-row contraction and .8 loss. The reflection result covers only a subset. No non-Gaussian witness, hardware validation or priority clearance follows.
