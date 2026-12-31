# Resolving an even Pauli ambiguity with a partner quadrature
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SC2021](../phase-2021-spectral-collision/LAW.md), [EC2020](../phase-2020-equilibrium-capture/LAW.md). The dispersionless collision of SC2021F is retained. Partner readout changes the experiment. Settings, carrier depth, trial split and concentration bounds below are post-design choices. No measured data or novelty claim.

## PQ2022A · PROVED · Two independent sources
Use the fixed semibounded sea D=40,c=30 of EC2020 on all rails. Units are angular detunings in 2/T about the original carrier. Supply one normalized signal and one normalized partner, one per distinct rail, above the sea. Define x in [−1,1], y in [1,2], v=2y−3, r=√3/2, b=√7 and
    fθ(x)=(1−x²)[1+r exp(iθ)(7x²−1)]/√(32/15),
    gτ(y)=(1−v²)(1+iτ b v)/√(16/15),    τ=±1.
Extend by zero. With weight (1−x²)² normalized on the symmetric interval, second and fourth moments are 1/7 and 1/21. Thus the two real signal components are orthogonal with equal norm including r. The partner normalization uses dy=dv/2. Both packets have finite squared duration by zero endpoint values. For the signal the separate normalized component derivative norms squared are 5/2 and 51/2 by integration. The derivative cross integral before normalization is ∫(−2x)(16x−28x³)dx=8/15. Hence ||fθ′||²=14+(√3/4)cos θ<16. A draft sign error in this cross term was corrected by direct integration before closure.

The signal intensities in energy and time are unchanged by θ↦−θ because both components are real even and so are their Fourier transforms. The ray distance is |sin θ| by orthogonality. The partner spectra |gτ|² are identical for both settings. Use a fixed scattering unitary exp(ix y²), the w=1,t=z=0 setting of SC2021. It conserves each free energy. The extra partner preparation, its selectable coherent phase and the collision are resources.

## PQ2022B · PROVED · Actual joint effects
After collision use the real constant converter u=√0.9, v_converter=√0.1 and count the first rail and the previously discarded partner. Both counters use e(t)=cos(πt/2) on [−1,1], zero outside, with fixed respective carrier offsets 0 and 3/2. Each saturates the minimum rms bandwidth π/T about its own carrier. The partner carrier is an additional fixed frequency reference. Include the vacuum completion of EC2020 and independent efficiency η=0.8 for each count. No event is discarded.

Let L be SC2021B's real even Fourier weight. On the incident one-electron spaces the count effects before loss are
    E=α I+0.9 |L(x)〉〈L(x)|,     H=β I+|L(y−3/2)〉〈L(y−3/2)|.
Indeed projecting the single occupation onto the input sector gives the band rank-one term. The exterior contraction gives the filled mass, and the empty paired input gives 0.1 times the signal gate band mass in α. Other terms change occupation of an independent sector and vanish. β is the partner gate filled mass. Independent exterior and converter rails and even local effects give the tensor product E⊗H on the joint incident sector, even for an entangled packet. Put Sθ and Pτθ for the expectations of the two rank-one projectors up to their actual squared norms, i.e. of the displayed unnormalized outer products. Sθ is independent of τ by tracing the partner. Pτθ depends on f only through |fθ|². It is independent of τ because at −x the partner amplitude with reversed τ is the complex conjugate at x, and |fθ|² is even. Thus the joint click probability is
    Jθτ=η²[αβ+α Pτθ+0.9β Sθ+0.9 Iθτ],
where Iθτ is the squared joint projection onto the two gate weights. Sθ also equals S−θ by evenness of the signal components and the real converter. Hence both individual marginals are blind to the sign in this experiment.

## PQ2022C · PROVED · Exact continuous contrast
Define A,B,C,D₁ by integrating
    L(x)L(v/2)(1−x²)(1−v²) cos(x y²) dx dy
against 1, (7x²−1), v and (7x²−1)v respectively. The sine term vanishes by x parity. Put Z=(32/15)(16/15). Then
    Iθτ=|A+r exp(iθ)B+iτ b(C+r exp(iθ)D₁)|²/Z,
    (Jθ,+−Jθ,−)/2 = G sin θ,
    G=0.9η² √21 (BC−A D₁)/Z.
This follows by expanding the cross term. The τ-average at θ=π/2 before gain and backgrounds is I₀=(A²+r²B²+b²C²+r²b²D₁²)/Z. At arbitrary θ it is at most 2I₀ by the squared triangle inequality. The sign difference is a change in connected coincidence since both count marginals agree. Dividing by the nonzero reference contrast identifies sin θ, and thereby θ on [−π/2,π/2]. No full-sphere tomography follows.

## PQ2022D · PROVED · A matched classical null and its boundary
Consider any classical draw of y with the prescribed partner spectral law, the same spectral phase exp(ix y²) applied to the signal and the same signal count conditional on y. Allow arbitrary partner response probabilities depending on y and τ, with conditional product probabilities, or a refinement with further shared randomness for which the conditional signal response remains invariant under θ↦−θ. The conditional signal amplitude is a real linear combination of 1 and exp(iθ) because x is integrated symmetrically. Its squared modulus depends only on cos θ. Thus the entire classical record is identical for ±θ given any τ, provided the partner response has no access to the sign. In particular the four-setting contrast averaging στ J_{σπ/2,τ} over σ,τ=±1 vanishes. The quantum value is G. Even supplying the classical label does not distinguish the sign under this null.

This is a restricted channel comparison. Without the conditional response restriction a classical simulator can draw a pair of bits from the full joint table at each setting, a mixture of deterministic product laws. In fact only one fixed measurement per side is used after a common interaction. No Bell violation, universal nonclassicality, exclusion of every positive mixture or optimality over other spectral controls follows. The bound also does not cover a signal converter with unknown spectral phase.

## PQ2022E · NUMERICAL · Certified integral margins
[Code](checks/control.py) and [output](experiments/control.txt) give
    0.0106 < √21 (BC−A D₁)/Z < 0.011,    I₀ < 0.013,    G > 0.0061.
Here is the enclosure justification. For K(x)=√(2π)L(x), expand each cosine in ∫cos(πt/2)cos(xt)dt through degree 22. The π bracket follows by the alternating arctangent series in Machin's identity. The integral absolute error is below 10^(−13) by the degree-23 Taylor remainder (odd coefficients vanish), the π bracket and the bound two on each approximate cosine. For cos(xy²) use degree 34 with error below 10^(−10) by the degree-35 remainder. The script integrates these polynomials exactly, including the factor 1/(2π) evaluated at the lower π bracket. Since both exact K factors are bounded by two, both approximants by three, the integration area is two and the polynomial multiplier has modulus ≤6, each reported integral differs from its rational center by less than 10^(−8) by telescoping products. Rational centers have modulus below one. Each product or square then changes by less than 3·10^(−8). Propagating the four coefficients in I₀ and the two products in the contrast costs less than the 10^(−6) padding in the script. No input was inferred from the rounded output.

## PQ2022F · PROVED · Finite protocol with references
Use 20000 independent preparations per reference cell (σ,τ), θ=σπ/2. Let R be the average over 80000 attempts of στ times the joint-click indicator. Declare a positive reference only for R>0.0044. Use 10000 attempts per partner setting for the unknown θ. Let U average τ times the joint-click indicator over those 20000 attempts. On positive reference report sign U and optionally clip U/R to [−1,1] as a sine estimate. Count failure to pass reference and ties as errors on the proposed alternative. The test uses 100000 signals including references and 100000 partners. Balanced signs cancel offsets so no additional off subtraction is needed. Source shapes, real constant converter and efficiency model are assumptions, not a separate certification of the hardware.

Under D, the independent reference trials have mean contrast zero and each signed variable has range length one. The upper tail is at most exp(−2·80000·0.0044²)<0.05. Indeed the log moment generating function of a bounded variable centered at its mean has second derivative equal to a tilted variance ≤1/4, yielding this exponent by optimization. For the actual model, the mean click probability bounds the average variance. The exterior tails satisfy α≤π²/(4·30²)+0.1·2/π<0.067 and β≤π²/(4·31.5²)<0.0025 by the gate second moment. Also Sθ≤2/π<0.64 and Pτθ≤1/π<0.32 by support lengths and the Fourier sup bound. Substitution in B and C bounds the reference average variance by 0.023 and the unknown average by 0.031.

For independent centered signed bits of modulus ≤1, the one-sided mean deviation bound at t>0 is exp(−n t²/[2(V+t/3)]) with V an upper bound on average variance. Expand the exponential and use j!≥2·3^(j−2) for j≥2 and absolute moments bounded by variance, then take exponential parameter t/(V+t/3). At reference margin G−0.0044 and unknown margin 0.6G the two exponents exceed four by E and the rational checks. Hence for |sin θ|≥0.6 the combined miss or wrong-sign probability is below 2 exp(−4)<0.05. Under equal prior signs with fixed magnitude, every procedure in D has error at least 1/2. This is a finite test for a restricted class and a specified apparatus, not the Grand Goal comparison against all marginal or signal-plane strategies.

## PQ2022G · NO-GO · Removing partner coherence
If only the spectral label survives, every admissible conditional response in D is sign blind. If the partner is simply traced out, SC2021G supplies the matched simulation even with quantum memory. Neither test survives as a general claim about all physically admissible classical channels. A sign-sensitive extra spectral mask on the signal can break the conditional symmetry and is outside the comparison.

## PQ2022H · NUMERICAL · Audit trail
[Controls](checks/control.py) use exact rational arithmetic. An exploratory midpoint grid with 100 points per axis, b=2.65 and r=0.85 compared t=−1,−0.5,0,0.5,1 at w=1 and suggested t=0. This motivated the exact normalized quadrature choices. No grid output enters the certificate or constitutes an optimization proof.
