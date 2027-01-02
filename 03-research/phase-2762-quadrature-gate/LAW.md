# A separate phase probe and a balanced complex exterior source
## Record check
[Screen](bibliography/). Resume [2761-7](../phase-2761-packet-wall/LAW.md). Change both the test setting and the real-profile restriction. The underlying aperture, detector plane, two outputs, matched normal kernels and second-pair budget remain fixed. Priority open.

## QG2762A · CONDITIONAL · Resources
Use the feasible graph of [2755](../phase-2755-exterior-strength/LAW.md), n=1/2, η=.8. Replace the real second exterior test by a complex one with equal positive and negative spectral norms after balancing. This keeps the matched restrictions opposite but the normalized second aperture mode need not have sea mean 1/2. Use an arbitrary upper bound .8 on its post-loss mean. Assume known response except for a common phase-sensitive contraction H, independent fresh trials, a stable source across settings and control of the signed rotation. Price 90000 probe trials and 10000 operating trials separately. The first pair must have finite energy but its cost is not included in the second-pair cap.

## QG2762B · PROVED · A dark mode
Use [2757B](../phase-2757-energy-wall/LAW.md) with complex test r, log profile φ and L=9.5. The unitary cross formula gives ||J*P₊r||=||Kφ||/2 before spectral normalization, independent of reality. Choose a unit complex combination of the first seven Dirichlet sine modes on [−L,L], extended by zero. Impose orthogonality of r to both incident line profiles and of J*P₊r to their two aperture restrictions and the two detector modes x,y. Six complex equations leave a nonzero solution. Since ||φ'||≤7π/(2L), Jensen gives

    ||J*P₊r|| ≥ sech(7π²/(2L))/2 > .0262.

Indeed sech²(π√s) is decreasing convex on s≥0 because the magnitude of its derivative is π² sech²(v) tanh(v)/v for v=π√s, a decreasing product. Apply this to the spectral probability of squared angular frequency.

## QG2762C · PROVED · Finite energy and balance
In the notation of EW2757E put D(u)=2(cosh u−1). Change variables and integrate the cross term by parts to obtain

    T²||r'||² = ∫ |D φ'+sinh(u)φ|²
              = ∫ D²|φ'|² − (sinh²u+D cosh u)|φ|².

The Dirichlet endpoints vanish and u=0 represents infinity with decaying physical profile. Bound D² by exp(2|u|). Even and odd components decouple. In each parity block bound the positive derivative form by its trace. Each normalized mode of frequency k=jπ/(2L) contributes at most

    (2 exp(2L)/L) k² ∫₀^∞ exp(−2v) cos²(kv) dv
    = (2 exp(2L)/L) k²(1+1/(1+k²))/4.

Thus T∫|ν||r̂|²≤T||r'||/(2π)<920 by [control](checks/control.py).

If the two spectral norms differ, add a unit exterior vector supported far away, orthogonal to both spectral components of r and satisfying the six homogeneous constraints, concentrated in the deficient sign. Such vectors can have arbitrarily small dimensionless energy. Take a smooth compact bump dilated to width m²T and translated beyond the aperture, with signed carrier 1/(mT). Its spectrum concentrates on the selected side by Fourier scaling, its energy tends to zero and it converges weakly to zero by escaping support. Correct the finite constraints using fixed smooth exterior preimages as in DN2758E, then normalize. Its aperture projection tends to zero because it is exterior and the wrong spectral tail vanishes in norm. If the original squared norms differ by d and the correction has signed dominance λ→1, multiply it by √(d/λ). The balanced common squared norm c² is at least 1/2 and at most 1+o(1). Divide the positive and negative components separately by c to obtain unit electron and sea modes. The second-pair energy in h/T units is the corrected spectral first absolute moment times T/(2c²), hence below 1000 for sufficiently large m by the triangle inequality for the square root seminorm. The restricted electron g₂ has norm β>.026. The sea restriction is −g₂. No auxiliary readout or exterior observation is used.

## QG2762D · PROVED · Compatibility with the first pair
Choose the first test after fixing the second. In ES2755B the unnormalized residual r₁=P₊Jx−Fβ₁−Jw, w=(I−A)x−Uβ₁, is already orthogonal to both spectral components of the balanced test. Indeed x and w lie in the span of the two detector modes and the two restricted profiles. For w this uses the graph equation Y D₀(A)=S₀W₀ in the spectral representation of Paper 02: the coefficient of λ in D₀ is invertible, so AY lies in span(Y,S₀). Pair the displayed residual with each component and use the six nulls and the opposite restrictions. Add these two orthogonalities to the finite corrections of ES2755D. Its density and balancing proof is unchanged, yielding first overlap above .332 and finite energy.

No orthogonality between the two restricted source columns themselves is needed. With z=g₂/β and g₂ orthogonal to x,y and the packet span, the extra wedge term in the x,z contraction vanishes. The global source pairs are orthogonal and all normal changes cancel on restriction. Thus H can be aligned above .8·.332·.026>.0069. The global two-passive-counter ceiling is unchanged by CP2753E.

## QG2762E · PROVED · Operating decision
At w=tan θ=.0016 rotate x toward z creation and keep y, guessing plus on 10. With post-loss mean A_z the [2755F](../phase-2755-exterior-strength/LAW.md) calculation replaces .6 by 1−A_z. Its penalty coefficient t(1−A_y)+u(A_x−1+A_z) is below .96 using the interval outputs and A_z≤.8. The feasible unrotated trial lies within 10⁻¹⁵ of the passive upper bound. For H≥.001 the increment over that upper bound is at least

    .30239 (2·.81768 H w−.96 w²)/(2(1+w²)) − 10⁻¹⁵ > 0.

For the aligned construction it exceeds .000002358. This is a model-based lower bound. Over 10000 operating shots the guaranteed increment in expected correct decisions is only about .024. This does not establish appreciable operational value.

## QG2762F · NUMERICAL · Counted probe
At ±π/4 with a fresh private fair sign, mark a success if the first occupation clicks for positive sign or does not click for negative sign. The two conditional means are (A_x+1−A_z)/2 ± H, so the marked probability is 1/2+H. The common baseline cancels. Allow systematic error at most .00010 in this probability relative to the operating H. Under the no-gain null E implies H<.001. Under the constructed alternative H>.0069. Hence the endpoints .50110 and .50680 suffice. Reject at 45356 or more marks out of 90000. [Exact outward binomial sums](experiments/control.txt) bound false rejection by .04363184 and misses by .04362073. The remaining 10000 trials are independent operation, not reused for inference. The rational checks also certify B–C and E by Taylor bounds and the Machin identity.

## QG2762G · OPEN · Boundary
The test uses a different angle and a complex balanced test, so it does not overturn JP2761. The common baseline is paid for by randomization but the response identity, gate transfer tolerance, phase alignment and absence of sign leakage are trusted. The source construction gives no bound on total duration, first-pair cost or joint receiver bandwidth. Next price these assumptions or exhibit a competing preparation at a macroscopic margin. No full-pillar closure follows.
