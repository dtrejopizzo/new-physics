# Slew-limited temporal reference and continuous phase risk
## Record check
[GS](bibliography/), [screened row](../phase-2660-screened-diameter/LAW.md), [capture](../phase-2240-response-transfer/LAW.md), [normalized bandwidth](../phase-2018-bandwidth-threshold/LAW.md). Reopen 2660-6 with unnormalized physical capture and full two-bit records. Priority open.

## SA2661A · CONDITIONAL · Interface
Use HD2659's even modes e₀,…,e_p, fixed p≥2, sharp sea empty on the incident positive band, unitary Fourier transform in detuning units. Take density I/(p+1) on this span plus i(|v〉〈e₀|−|e₀〉〈v|), v=Σ θ_j e_j over j=1,…,p, ||θ||≤b<1/(p+1) with b>0. Positivity follows from perturbation eigenvalues ±||θ||. Time and energy densities are constant across this ball because both sets of profiles are real after carrier removal. Use known real Lipschitz screen D as in 2660, positive near (0,0), including e.g. equiprobable opposite spectator phases giving a cosine multiplier. The output one-body change is K_v of 2660B with L=1, purely imaginary antisymmetric.

Two disjoint time intervals feed independent capture levels as in RT2240C. A shrinking interval centered at zero has duration h. A fixed disjoint interval J is close enough for D(t,0)>0. Buffer and mix the levels by any passive two-port before reading both occupations. The remote coupling on J is real up to global phase. Both couplings vanish at endpoints and satisfy |k|≤P, |k′|≤S a.e. with absolute continuity and fixed P,S>0. Complex k allowed on the short arm. Fresh independent diagonal resets have both probabilities ≥κ>0. Fixed known equal transmission η in (0,1] precedes capture (vacuum replacement). All settings may adapt between independent shots, with no shared quantum memory. The known channel and controls are an oracle benchmark unless standards are explicitly counted. No access to unused fields.

## SA2661B · PROVED · Sharp aperture envelope
In carrier frame the linear Markov equation dc/dt=−|k|²c/2+k a_in(t) integrates to the retained initial level times exp(−∫|k|²/2) plus the field row w(t)=k(t) exp(−∫_t^end |k|²/2). The row convention absorbs conjugation into the programmed coupling. Its squared norm τ=1−exp(−∫|k|²) by differentiation. In physical time k has units time^(−1/2), S time^(−3/2). On [0,h] the pointwise maximum envelope is min(P,St,S(h−t)). Its integral A and squared integral B (integral of the square) are

    h≤2P/S: A=S h²/4, B=S² h³/12,
    h≥2P/S: A=P h−P²/S, B=P² h−4P³/(3S).

Integrate the two ramps and plateau. The real envelope attains both, so τ≤1−exp(−B) sharply. For any Lipschitz complex profile F on the centered interval, the supremum of |∫conj(w) F| lies between

    A [exp(−B/2)|F(0)|−Lip(F) h/2] and A [|F(0)|+Lip(F) h/2].

The upper follows by integration. Use the real envelope for the lower and subtract the variation. For a fixed real remote row g use F(s)=∫_J g(t) K_v(t,s) dt. Up to conjugation the cross-coherence change is η times this integral. Opposite phase balanced outputs read twice its modulus in mean difference after baseline subtraction. For F(0)≠0 the optimal mean change therefore has leading coefficient η S |F(0)|/2 times h². This optimizes the short pulse for fixed row and direction, not the entire receiver.

## SA2661C · PROVED · Attainable continuous rate
The p real functions −i K_{e_j}(t,0) are independent on J by SD2660B. Choose p real smooth compactly supported probes with nonsingular response using density in real L². Each probe f is physically available up to a nonzero scale: for small α use k=α f/√(1−α²∫_t^end f²), which obeys both caps and gives w=α f by B. Fix these rows. Use the short tent and measure the imaginary cross term by a balanced mixing with relative phase π/2. The p by p matrix of mean differences divided by h² converges entrywise to a nonsingular matrix by B (integrate the variation and bound exponential error by B/2). For small h its inverse norm before scaling is O(h⁻²).

Split N shots evenly across rows and, within each, between θ and a known θ=0 standard. Subtract mean occupation differences, bounded in [−1,1] per shot. For N≥4p the sum of variances is O_p(1/N) by independence. Invert the exact known slope matrix and project onto the ball. The zero estimate covers smaller budgets. Worst expected squared Euclidean error is O(min(b²,1/(N h⁴))) for fixed parameters and small h. Only intercept calibration is paid here.

## SA2661D · PROVED · Converse for all adaptive two-bit settings
Write x,y for level means and z for their joint occupation before mixing. With the short coupling off the state is a product of a reset and the remote level, with minimum eigenvalue ≥κ² exp(−P²|J|) since the remote level retains at least exp(−P²|J|) of its reset population and vacancy. Switching on the short coupling changes x and z by at most τ each: cross terms with a single reset annihilator vanish and each is a convex interpolation with the normalized captured mode. The remote y is unchanged. The one-particle off-diagonal has magnitude ≤√τ by CAR. Thus the density changes in operator norm by ≤2τ+√τ using entries (1−x−y+z,x−z,y−z,z) and the one-particle coherence. All reported probabilities have a common positive floor for sufficiently small h, uniformly over passive rotations.

Between θ and θ′ write δ=||θ−θ′||, the incident trace distance by A. Remote y agrees exactly because g is real up to phase. Differences in x and z are ≤τδ by the same interpolation and trace distance contraction. Cross-coherence difference is ≤C A δ by compact band boundedness of the finite family and Cauchy–Schwarz on J. No Wick assumption on z is needed. Thus every word probability changes by ≤(2B+C A)δ. The relative entropy per trial is bounded by the sum of squared probability differences divided by the comparison probabilities (log t≤t−1), hence ≤C₁ h⁴δ². The chain rule sums the same conditional bound over histories with a common policy.

Choose opposite points along one coordinate separated by min(2b,1/√(2C₁Nh⁴)). Pinsker bounds total variation by 1/2. Nearest-point decoding from any estimator incurs average error probability at least 1/4, and on errors squared loss is at least one quarter of separation squared. Together with C this proves minimax order Θ(min(b²,1/(Nh⁴))) as h decreases. This uses the full word law and permits biased estimators.

## SA2661E · NUMERICAL · Controls
[Checks](checks/), [output](experiments/control.txt). Exact ramp cases and one small-h floor test. For κ=1/4 and remote retention at least 1/2 the unperturbed floor is ≥1/32. At S=2,P=1,h=1/64 the perturbation is below 1/64. These are dimensionless examples only.

## SA2661F · NO-GO · Universality
Allow complex remote rows. On J alone the real profiles U,V cannot be proportional for nonzero v by analyticity and orthogonality. Thus K_v restricted to J² is nonzero: D is positive in a neighborhood of the diagonal and U is nonzero on some open subinterval. Polarization and smooth density give a complex test with nonzero expectation. The resulting real linear forms separate all θ, hence p suffice. Scale as in C. Remote occupations alone now give O(1/N) risk independent of h. Therefore the h⁴ penalty cannot be a universal detector ceiling. Ground-state reset, unknown gain and constrained phase synthesis also require separate analysis.
