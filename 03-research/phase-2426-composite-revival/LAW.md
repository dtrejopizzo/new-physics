# Composite repulsive exchange with common pulse errors
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reuse [RV2407B](../phase-2407-repulsive-revival/LAW.md), changing the pulse word and the observed statistic. [SN2425](../phase-2425-sector-noise/LAW.md) is a comparison, not a noise model assumed here.

## CR2426A · CONDITIONAL · Interface
Keep [FM2424A](../phase-2424-four-mode-threshold/LAW.md) at k=4 with clean passive settings available. Assume lossless loading of the two selected orbitals of each rail into the two flavors of one site of a two-site register. The order is left flavors 1,2 then right flavors 1,2. Assume isolated number-preserving dynamics, exact occupation readout on all four modes, and exact local phase controls. Each signal or matched pilot use has an independent random scale 1+δ, |δ|≤1/20, common to hopping and interaction and constant throughout that use. Its law is unknown, identical across settings and independent of source and visibility. No assumption about a chip satisfying these conditions is made.

## CR2426B · PROVED · Pulse word
Use depth n≥1, L=2^n, r=1/(2L). Each pulse has integrated Hamiltonian divided by ℏ
    π(1+δ)[2r Σ_i n_i1 n_i2 + σ √(1−r²)/2 Σ_f (a_Lf† a_Rf + h.c.)],
with i over sites and σ=±1. Use a common scalar envelope of integral one per pulse. In the sector with one of each flavor, order creators by flavor as in RV2407B. In the symmetric pair and symmetric separated basis the generator is θ[rI+rZ+σ√(1−r²)X], θ=π(1+δ). The antisymmetric pair acquires phase exp(−2irθ), the antisymmetric separated state is dark. Same-flavor pairs cannot hop by exclusion. Other number sectors cannot yield an exact two-particle record.

Start with one positive pulse. At each recursion append a copy with all signs reversed. Strip the common symmetric phase exp(−irθ) per pulse. Write the remaining word after j recursions as aI−i(xX+yY+zZ) with real unit quaternion coefficients and β=√(x²+y²). The next word is ZWZW, since sign reversal conjugates by Z. Direct multiplication gives
    a'=1−2z², z'=2az, β'=2|z|β.
Initially z=r sin θ, β=√(1−r²)|sin θ|. Thus |z_j|≤2^j r π|δ| and
    β_n ≤ (π|δ|)^(n+1) 2^(−n(n+1)/2).
This is a uniform amplitude bound. The error channel transfers population only between one symmetric separated direction and the symmetric pair. It is not isotropic replacement.

## CR2426C · PROVED · Phase selection
Report S=+1 on exact left double occupation, −1 on exact right double occupation and zero otherwise. In the symmetric and antisymmetric pair basis this is X. After the word the pulled-back off-diagonal there is
    c=(a_n+i z_n) exp(−i Lrθ).
In the original pair basis the left-right matrix element is −i Im c. Put h=−Im c. Since a_n≥1−2(π/80)², |z_n|≤π/40 and Lrθ=π/2+πδ/2, h≥(1−2(π/80)²)(1−(π/40)²/2)−(π/40)²>0.98.

Before the word apply exp(iφ N_R) with φ uniform on five equally spaced angles. The left-right element picks up exp(2iφ). All other number differences are 0, ±1 or −2. Therefore the score −i exp(−2iφ) S has mean h times the expectation of T in FM2424C conditional on δ. Averaging gives contrast H=E h. The second absolute moment after phase averaging is at most the two input pair probabilities plus β_n² times the split probability: the squared observable pulls back to the antisymmetric pair projector plus the evolved symmetric pair projector, with the pair-split cross term removed. This holds for arbitrary coherences and all retained sectors.

## CR2426D · PROVED · Pilot and risk
Split M matched pilots equally up to rounding. Apply RD2417C to estimate visibility γ clipped to [b,1]. On the other pilots the phase-filtered mean is Hγ/4 by the same trusted source. Four times its real sample mean clipped to [0.98b,1] estimates Hγ with squared error O(1/M). Use their ratio γ̂/(Hγ)̂ clipped to [1,1/0.98] to correct the cross entry. Its squared error is O(1/(Mb²)) by subtracting the true ratio before division.

For the AP2423E projected cross score, C and the weighted split calculation of SN2425B give variance O(D+β_bound² D^(3/2)), with β_bound from B. Choose β_bound²≤D^(−1/2). To avoid square-root amplification of the pilot error in a rank-one fit, first use the uncorrected projected cross entry together with the two ordinary projected diagonals to estimate relative phase only. Specifically estimate the two projected moduli by square roots of the positive parts of the diagonal estimates divided by γ̂, and set relative phase by the argument of the complex cross estimate (arbitrary at zero). The positive contrast correction above leaves this argument unchanged and can be omitted.

Indeed conditional on the independently fitted lines let the true projected moduli be p,q. Before visibility division the two modulus squared errors for estimating √γ p,√γ q are bounded by absolute diagonal errors using the square-root inequality. Relative phase squared chord error times γ min(p²,q²) is at most 4 times absolute cross error divided by H: compare unit directions by triangle inequality and cap the chord at two, using min(p²,q²)≤pq. Place the phase error on the smaller component by common rotation. Squared triangle and the entry standard deviations therefore cost O(√(D/N)) before division. RD2417C's pilot division adds O(1/(Mb²)). No amplitude floor is needed. The second pilot batch is optional for this loss.

Keeping all other FM2424E settings gives the same minimax order min(1,U) there for 0<s<1/2. Its lower bound allows arbitrary retained effects, including these. This assumes the control depth can grow. No improvement of the unrestricted joint bound is asserted.

## CR2426E · PROVED · Control price
It suffices to take the smallest positive integer n with 2^(2n(n+1))≥D. Then L=2^n grows subpolynomially since n≤1+√(log₂(D)/2). Total nominal interaction area per site is π, while absolute hopping area per flavor is Lπ√(1−r²)/2. For example, a duration τ per pulse with envelope (1−cos(2πt/τ))/τ on [0,τ] has zero endpoint slope. Each physical angular-frequency coefficient has amplitude ≤2π(1+1/20)/τ and slew ≤2π²(1+1/20)/τ². The train lasts Lτ excluding loading, phase setting and readout. This requires decreasing interaction strength as L grows. A fixed coherence deadline or a fixed interaction-to-hopping ratio could preclude the construction.

## CR2426F · NO-GO · Independent mismatch
At depth one let the first pulse be exact and the second have scale error δ. The first stripped propagator is −I so the final leakage is exactly (1−r²) sin²(πδ) in probability, quadratic rather than quartic at zero. Indeed sin x/x tends to one with error ≤x²/6. Independent symmetric ±δ errors contain opposite signs with probability one half; on those paths the X component alone has magnitude 2√(1−r²)|sin(πδ) cos(πδ)| by multiplication. Thus the common-error cancellation cannot be applied to arbitrary independent pulse jitter. This does not rule out other controls.

## CR2426G · NUMERICAL · Controls
[Exact controls](checks/control.py) verify quaternion identities on rational points, the contrast floor and integer depth budgets. No experimental inputs.
