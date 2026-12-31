# CLOSED · Multimode stability through lossy binary measurement dilations

## Record check

[765](../phase-765-detuning-reversal/FINAL-MEMO.md) cannot minorize nonparallel one-click effects. Replace pointwise domination by a comparison of whole-record risks. [Search limits](bibliography/README.md), [check](checks/stability.py), [receipt](experiments/stability.txt). Duration, bounds and comparison margins selected after design. Priority open.

## MLS1 · PROVED · Separate the transverse error

Use exactly the static local charge sectors, initially empty dots and sign-reversed trapezoids of REV1. Take ΔT≥10⁷, |λ|T≤.08, r=.00002, A=π/c. All times in this proof are scaled to [0,1]. The amplitude bound from REV1 gives

    δ=.08²/8+2rA+.734[4A+(2A+.08)A]/10⁷ < .001.

Let w be the single-particle row from the rail into the dot, viewed as a ket. Then |⟨g,w⟩|²≥1−δ². We need a smaller bound on its excited component, since a small change of measurement direction can affect coherent inputs to first order.

Evolve the final dot backwards in the rotating frame of the common ground energy. The rail generator is diagonal with excited symmetric frequencies of absolute value at least ΔT, and the dot shifts by at most .08. With the reversed pulse z and irrelevant reversed signs, write b(u) for dot amplitude and ψ for the whole one-particle solution. First truncate to finitely many rail modes without renormalizing f. Differentiating the evolution, the derivative solves the same homogeneous equation with forcing bounded by A|z'|. Since z starts at zero, ||ψ'||≤.08+4A<19. From the dot equation |b'|≤.08+A<5 and

    ∫|b''|≤.08·5+A(4+19)<107.

Here b' is continuous at the corners. The function z b vanishes at both endpoints. Extend it by zero. Its second distributional derivative has total variation at most 6/r+2·4·5+107≤6/r+300. More explicitly the initial ramp has slope −1/r then zero, the negative exit and positive entry share slope +1/r, and the final ramp has slope −1/r. Including the jumps to and from zero there are six jumps of magnitude 1/r, so a safe bound is **6/r+300**. Use this latter bound throughout.

The excited amplitudes are Fourier integrals of z b times A and the corresponding coefficients of f, by variation of constants. Two integrations by parts including the endpoint slope jumps thus yield

    ||(I−|g⟩⟨g|) w|| ≤ θ=A(6/r+300)/(ΔT)².

The estimates pass to the continuum because truncating the bounded contact changes its norm by at most the discarded L² tail times A|z|, hence propagators converge on the initial dot by Duhamel with free evolution retained on omitted modes. This argument never differentiates the discontinuous spatial profile.

## MLS2 · PROVED · Uniform comparison even for entangled inputs

In each rail charge sector the actual click effect before terminal loss is pP with p=||w||² and P the occupation projection of w/√p. Indeed pulling back dot occupation and taking its vacuum expectation removes all terms containing the initial dot. The reference effect is G, the ground occupation projection. Here 1−p≤δ² and ||P−G||≤θ/√p: decompose Fock space over the two-mode span and its complement. The projections agree on zero and double occupancy and have the usual one-particle angle on single occupancy. Write d=δ²+θ. Thus ||pP−G||≤d. These estimates do not grow with particle number.

For ordinary transmission q=.11 use binary effect square roots C=√(qp)P, B=I−(1−√(1−qp))P for click and no click. Subscript 0 denotes p=1 and P=G. Then ||C−C₀||≤.34d and ||B−B₀||≤.06d by the scalar derivative bounds on p≥.999999 and √p||P−G||≤θ. The stacked column (C,B) is an isometry. Define W=C₀C+B₀B and S=(W−W*)/2. Its skew part comes only from the product GP with coefficient at most .11+.06². As ||[G,P]||≤2||P−G||,

    K=−B₀⁻¹ S B₀⁻¹,     ||K||≤.14d.

K is skew-adjoint. The replacement B→exp(K)B changes no outcome effect, including when the measured input has an external reference. The new cross overlap W' satisfies

    ||I−W'|| ≤ (.34²+.06²)d²/2 + .14·.06 d² + .14²d²/2 ≤ d².

Indeed the Hermitian defect of W is half the squared column difference. The term B₀ K B₀ cancels S, leaving B₀ K(B−B₀) and a unitary Taylor remainder bounded by ||K||²/2. This use of the invertible no-click root is specific to lossy ports.

All count effects commute with total rail-plus-dot charges. Conditional on their joint values the rail effects factor, although each row can depend on the entire local charge vector. Dephasing those sectors leaves both sets of records and any external conditional memory states unchanged. The even local effects act on the ordered tensor product of fixed-number sectors. For k ordinary rails the tensor product cross overlap differs from identity by at most k d² by telescoping contractions. Consequently for any joint input purification the two dilated output vectors differ by at most √(2k)d. The same norm comparison holds in direct sums over sectors. It never grants the sector values to the reference estimator. Measurements are compared for a fixed strategy using the same reported outcomes. An estimator acting on surviving bypass memory can also be included by a common final isometry.

For transparent rails q=1, replace their effects first by ideal ground counts. On one rail the total variation change is at most d even with a retained reference: the two signed conditional memory changes are opposite, and the trace norm of one is at most d by testing against contractions on the reference. Telescoping gives at most d times the number of transparent rails. These replacements are made within each charge sector, keeping all other sector-dependent effects fixed.

## MLS3 · CONDITIONAL · Disk comparison with unrestricted passive orbital mixing

Use the 100000-slot experiment of REV2 with arbitrary global passive mixing before the contact, now including arbitrary longitudinal modes with finite total particle number. All ports are counted, no extra access to rejected modes or charging phases. The early raw bypass, preparation tolerances and independent .11 or 1 schedule remain as in [762](../phase-762-exceptional-modes/FINAL-MEMO.md) and REV2. The conditional shifts must obey the bound on every reachable sector of both arms. This may require a saturating shift law or a very small per-electron shift. No bound on the number of orbitals is imposed.

In the ideal ground-count reference the exceptional rank is at most twelve per transparent slot. ERM2 and the cosine prior of [758](../phase-758-unmasked-disk-risk/FINAL-MEMO.md) with a=.2 give a Bayes risk floor

    F=4/{100000(.11+.02+480·.00001)[1+1/(1−2a²)]+2π²/a²} > .0118².

This applies even to an estimator designed for the actual apparatus but used unchanged on reference data. For the prior comparison clip it to the prior square, decreasing prior risk and bounding loss by 8a². For the intermediate experiment with transparent rails replaced and ordinary rails actual, the root Bayes risk differs from reference by at most √(8a²·2·1200000)d<.00088. This follows by multiplying the two dilation vectors by the same square root of the loss effect and applying the reverse triangle inequality in the joint norm over prior, flags and outcomes. The expected transparent rail count is 12, so restoring those rails changes squared Bayes risk by at most 8a²·12d. Every actual estimator thus has worst-case risk at least

    (.0118−.00088)²−8a²·12d > .000115.

For the active receiver the chargewise transfer error still gives miss probability at most (.00252+δ)². The REV2 first-survivor argument gives risk below .000101. The improvement over the ground-input restriction costs a sufficient duration 100 times the previous minimum and a correspondingly tighter absolute drift bound. There is no assertion that this is necessary, that coherence lasts for this duration, or that arbitrary early measurements are beaten.

Next bound the required duration more sharply and test whether an extensive electrostatic shift law can respect the sector budget without assuming saturation.
