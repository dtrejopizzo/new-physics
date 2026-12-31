# CLOSED · A lagged finite-transit gate on a positive band

## Record check

[697-1](../phase-697-finite-ramp-synthesis/FINAL-MEMO.md) permits causal filtering. Phases [005](../phase-005-detector-response/PRICE.md) and [014](../phase-014-background-floor/DIRECT.md) addressed capture commands. [Search limits](bibliography/README.md). The tolerances, energy floors and projected Hamiltonian comparison were added during analysis. [Exact constants](checks/line.py), [receipt](experiments/line.txt). No hardware calibration or priority claim.

## CPL1 · CONDITIONAL · A bounded inverse command

Use dimensionless time t in units L, energy in ℏ/L and a single isolated fresh line per shot initially at rest. The sign convention of the driven arm is chosen by voltage polarity. Model a spatially tapered phase shifter traversed in d time units. The line voltage y in phase units solves a y′+y=u with positive lag a. At exit time t the phase is φ(t)=∫₀¹ k(s)y(t−sd) ds with k(s)=30s²(1−s)² on [0,1], zero outside. Direct integration gives mass one and symmetry gives mean 1/2. This assumes calibrated integrated gain independent of transit, linear dispersion and no reflection. The static quadrature offset is external. Set a₀=1/4, d₀=1/5, with both absolute deviations at most 4×10⁻⁵. The ten commands of [FRS1](../phase-697-finite-ramp-synthesis/FINAL-MEMO.md) are chosen before the shot.

For intercept A and normalized slope B prescribe r(t)=A+B(t+d₀/2) on [−1−d₀,1]. Join each endpoint to rest in four units via the cubic of FRS4, reversing time and velocity on the left. Set r zero elsewhere. Endpoint magnitude ≤.8 and slope magnitude ≤.5 give |r|≤.8+8/27 since max s(1−s)²=4/27. The basis derivative bounds in FRS4 give |r′|,|r″|≤.8 almost everywhere, with continuous first derivative. Use u=r+a₀r′, supported on [−5.2,5]. Thus |u|<1.3 and |u′|≤1. The selected command must be available by −5.2. This prices line slew in phase units per L. It assumes independent shots, with no shared residual voltage or overlapping electronic tails across trials.

Let H_a be convolution with the causal probability kernel exp(−t/a)/a on t≥0. Then y−r=(a₀−a)H_a r′, so on [−1,1] the phase error is at most .8|a₀−a|+.4|d−d₀|≤.000048 by comparing the two transit integrals on r. Also y=(a₀/a)r+(1−a₀/a)H_a r. Thus both derivatives through order two are bounded by .8g with g=2a₀/(a₀−.00004)−1. These bounds hold globally including exponential tails. The line alone has angular half-power frequency 1/(aL). Transit adds a separate averaging response.

## CPL2 · PROVED · Uniform spectral spill and an exact obstruction

On the full retarded time line let D=i∂_t be self-adjoint on H¹ by Fourier multiplication with kernel exp(−iνt) for synthesis. Write P for its positive spectral projection, Q=I−P and R for frequency ≥b>0. For a bounded multiplier m with two bounded weak derivatives,

    ||Q m R|| ≤ ||m″||∞ / b².

To see this, write X=QmR between the two spectral spaces. Its Sylvester difference D_Q X−X D_R is Q i m′ R on the restricted domains by the product rule. Differentiate exp(sD_Q) X exp(−sD_R) in matrix elements on domain vectors for s≥0. The product decays in norm at least as exp(−bs) times ||X||. Integration and density give ||X||≤||Q m′ R||/b. Repeat with m′. This proof needs no smoothness of the envelope or pointwise lower bound on its density.

For m=exp(±iφ), ||m″||∞≤C=.8g+(.8g)². Thus positive projection after multiplication changes the driven unit packet by at most C/b², below 26 parts per million in norm at b=240. Treat the complementary outcome as a miss. At nominal lag the phase has compact support. For any nontrivial command (m−1) times a nonzero compact-band packet is compactly supported and nonzero since the packet is entire and m differs from one on an interval. Its transform is entire and cannot vanish on the negative half-line. Thus even exact ramp tracking generates nonzero negative-frequency weight in this full-line model. Projection after the gate is a mathematical loss instrument, not a causal energy filter.

## CPL3 · CONDITIONAL · Dynamics confined to the positive sector

There is a distinct number-preserving one-electron realization. Label characteristics by exit time t. In laboratory time s the interaction-picture potential on the full line is multiplication by

    V_s(t)=y(s) k((t−s)/d)/d.

Indeed a trajectory exiting at t occupies the gate for s in [t−d,t]. Integrating V_s gives φ(t). This is the free chiral translation picture with velocity absorbed into the coordinate. Reverse voltage if required. On the positive subspace use P V_s P, a bounded self-adjoint perturbation in the interaction picture. Equivalently conjugate it back by free evolution and add D restricted to P H¹, self-adjoint there by bounded perturbation. Strong measurability follows from interval translations. Since ∫||V_s|| ds≤10.2×1.3×(15/8)/d=:J by kernel normalization and command support, the time-ordered integral series converges in norm estimates by Jⁿ/n! and gives unitary evolution by differentiating inner products and solving backwards. Compression is spatially nonlocal. Causality here concerns the control line and forward laboratory evolution.

The full evolution up to s multiplies by exp(−i φ_s), with φ_s(t)=∫₀¹ k(v)y(t−vd) 1_{t−vd≤s} dv. A first attempt with a uniform rectangular gate was discarded because a moving cutoff can create a kink at intermediate times. The taper avoids that problem.

Write φ_s as convolution of y restricted to the past with the rescaled taper. Since k and k′ vanish at both endpoints, differentiating the kernel gives bounds F=1.3×(15/4)/d and G=1.3×30/d² on the first and second derivatives. Indeed k is unimodal of height 15/8 and |k″|=|60(1−6v+6v²)|≤60 on the interior, so the L¹ bound on k″ requires further care. Its derivative k′=60v(1−v)(1−2v) has one positive maximum and its negative reflection. With x=1−2v the maximum is 15 max x(1−x²)=10/sqrt(3) on [0,1]. Hence total variation of k′ is 40/sqrt(3)<30.

Let ψ_s denote full evolution from a unit input in R. Then ||Qψ_s||≤(G+F²)/b² at every time by CPL2. The equation for Pψ_s differs from compressed evolution by the forcing P V_s Qψ_s. Variation of constants and unitarity bound the final difference between compressed and full vectors by

    [C + J(G+F²)]/b².

The C term is final spill. At b=120000 the error is below 14 parts per million. This large sufficient energy is not an onset threshold. It applies to the driven rail after all frequency translations. A filled sea is absent.

## CPL4 · CONDITIONAL · Score transfer

Retain FCL2–3 and FRS1–2, including .30 bin floors before the gate, stable common drift and isolated signal and reference packets. Apply the phase on one balanced rail, followed by the static quadrature measurement. Assume the reference arm and clock aligned, and no frequency-dependent loss except the modeled projection. Compare to ideal unprojected multiplication by the actual waveform. A unit driven-packet norm discrepancy l gives at most l/sqrt(2) on the balanced spinor. For any unit real direction of the vector score, the corresponding observable has norm at most 5/4 before signed weighting. Expanding the difference of quadratic forms between vectors of norm at most one bounds the mean score change by (5/4)sqrt(2) l. A missing component scores zero. The ideal full-line phase error adds (5/4)×.000048. Both bounds precede the weight factor 40/31. No neutral loss or independence of the projection event is needed. The score second moment still uses the pointwise bounded outcomes.

Thus the FRS2 recursion applies with effective tolerance ≤.000048+1.5 C/240² < .000086 in either model at its respective floor. The normalized joint mean square error is below .010556 for 50000 signal and 50000 reference shots, preserving the .11 ℏ/L root mean square energy guarantee. The bounds concern dimensionless ratios. They are not experimental specifications verified on a device.

## OPEN

The very large unitary energy floor may reflect bounding the entire transient negative sector by its worst norm. Seek a less conservative estimate and an explicit many-electron comparison with occupied negative modes. The two projected models need not agree at low energies.
