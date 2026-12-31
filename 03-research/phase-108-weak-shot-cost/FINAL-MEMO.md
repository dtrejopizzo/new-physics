# CLOSED · Finite cost of excluding a common instrument

## Record check

[Protocol](DESIGN.md), [sources](bibliography/), [WCT1–2](../phase-107-weak-channel-test/FINAL-MEMO.md), [TBB1–3](../phase-104-two-bath-bases/FINAL-MEMO.md), [MIX2](../phase-106-mixed-disk-threshold/FINAL-MEMO.md). The target is channel certification. This does not invalidate the estimation comparison with a receiver discarding the bath.

## WSC1 · PROVED · A close physical parent

Use the sharp gauge-invariant quasifree sea, empty register, SCI1 common intensity 0.96, fixed angles within SCI1 tolerances, and ideal signal controls. Allow all inputs in the CD1 disk of radius R≤1/sqrt(72). The two selectable bath measurements are exactly TBB1 occupations and the phase-aligned balanced basis with both single-sector outcomes recorded separately. Give the receiver the entire label before any per-copy signal POVM. No access to the bath beyond that label or collective quantum memory.

The captured diagonal occupations are each 0.48. Write r for the modulus of the off-diagonal contraction. Wick expansion gives double occupation 0.48²−r², hence single probability P=0.4992+2r² and conditional visibility v=2r/P. Use MIX2 coordinates c=cos h, s=sin h>0. Remove the known common phase, restoring it in both models. In the single sector the target phase multipliers are c±i s in setting A and x_±=(c±v)/(1±cv) in B with probabilities q_±=(1±cv)/2. These are full conditional disk states for every input w, with coherence multiplied by the indicated complex number. Indeed A reads a gate eigenvector, and in B the two branch likelihoods coincide since the interference terms have conjugate phases ±h. Thus both rail populations stay equal. All three complementary pairs in CD1 acquire the same multiplier in occupied-row convention.

Construct a single physical instrument by sampling charge first with the true probabilities and retaining the exact empty and double phases. For single charge draw independent labels i=±1 fair and j=± with probabilities q_j. Put L=0.77 and apply the random rail phase

    z_ij = t_j + i_unit i sqrt(1−t_j²),    t_j=c+L(x_j−c),

where i_unit is the imaginary unit. Report i in A and j in B. The phase is valid by convexity, and the rule is independent of w. In A its horizontal component averages to c and its vertical magnitude after averaging over j is s m, where

    m = (1/2) sum_{±} sqrt((1±cv(1−L))²−L²v²).

This follows by expanding q_j²(1−t_j²). In B the mean is t_j. Thus the squared multiplier discrepancies averaged over single-charge labels are exactly

    A = (1−c²)(1−m)²,
    B = (1−L)² v² (1−c²)²/(1−c²v²).

The second identity follows from x_±−c=±v(1−c²)/(1±cv). The parent exists on the whole disk. It changes both settings slightly instead of matching one and ignoring the other.

## WSC2 · PROVED · Continuum bounds for the receipt

All constants are enclosed in the [rational check](checks/). For the normalized trapezoid use normalizer below 1.0014. The constant-mode sharp overlap in TBB3 equals sqrt(2) J/(2π²) where J is the integral of (1−cos u)/u from 0 to 2π, by reflection and integration by parts with primitive (1−cos(2πx))/(2π). Increase the endpoint to twice the upper π bound. The cosine expansion integrated through index 13 bounds J above since the remaining alternating terms decrease.

For the taper correction, the imaginary part of P_negative o at x has modulus at most

    [2π sqrt(2) + |o(x) log(x/(1−x))|]/(2π) ≤ 1.5 sqrt(2).

Indeed subtract o(x) inside the Cauchy integral of TBB3, bound the difference quotient by the Lipschitz constant, and use |o(x)|≤2π sqrt(2) min(x,1−x) and max(−u log u)=1/e<1/2. The real contraction vanishes by reflection. Multiply by the taper's missing area δ and the capture intensity as in the check. This gives r<0.171984, P<0.558357 and v<0.616036 since 2r/P increases throughout this range.

For the angle, upper bound b_e by the constant trial times the squared normalizer since the kernel is positive pointwise. Integrate the sinc upper polynomial through degree four, using mean squared and fourth coordinate differences 1/6 and 1/15. The squared Fourier amplitude of o at ν is 2 sin²(πν)/(π²(1−ν²)²) by elementary integration. Dropping the denominator factor (1−ν²)² and using sin² x≥x²−x⁴/3 on this band gives the lower bound on b_o. Thus c>0.619794 by the cosine lower polynomial through degree six, and c<0.74 by STR2. All π enclosures follow from the alternating arctangent series and π/4=4 atan(1/5)−atan(1/239), verified by tangent addition in the first quadrant.

For m take the largest v and c in the radicals. At fixed Lv the sum decreases with cv(1−L) by concavity of sqrt(x²−(Lv)²) on x>Lv, and increasing Lv also decreases the sum. Bound the leading 1−c² by the smallest c. B increases with v and decreases with c since (1−u)²/(1−uv²) decreases for 0≤u≤1. Integer square roots round downward.

## WSC3 · NO-GO · Even 107000 weak shots cannot meet the specified test

For any per-copy signal POVM the outcome density against its center law is 1+u·z for disk vector z, with ||u||≤1 as in SBC3. For two vectors of norm ≤R their relative entropy is at most their squared distance divided by 2(1−R). Indeed apply the scalar Taylor remainder for x log x with curvature at most 1/(1−R) to the two densities, integrate and cancel the linear normalization term in the Bregman divergence. The label probabilities coincide. Conditional on history the divergence per shot is therefore at most

    P R² max(A,B) / [2(1−R)].

Classical randomized choices of input, setting and label-dependent measurement are allowed, as their conditional decision rules given a history coincide under both laws. Factor the transcript likelihood into conditional likelihoods and take expected logs to sum the bounds, padding early stops with dummy data. At N=107000 the check gives total divergence below 4.41 nats. A rejection event of probability ≥0.99 under the target and ≤0.01 under every parent would imply at least 0.98 log 99 > 4.41 by grouping into that event and its complement (convexity of x log x, then monotonicity of binary divergence). This contradicts the exhibited parent. The intermediate 142 denominator in the code is a scaling convention undone by the factor (71/72)/0.88, using R<0.12 for the final general POVM bound.

## WSC4 · CONDITIONAL · Matching radius exponent, loose sufficient budget

With trusted ideal axes, source isolation and fixed stationary target, use the STR2 contrast with b in [c+0.030,c+0.031] and t=0.030. Define C=2+1/(2t). Randomly choose preparation σR with σ=±1 having probabilities (1±R)/2 privately, and choose A with probability 1/(2tC), B with probability 2/C independently. In A take Z=σ C Y with aligned parity Y. In B take Z=σ C 1_event (Y−b)/2. Then |Z|≤C. By signed affine extrapolation,

    E Z = R [ M − b q + (1−2f)/(2t) ]

where the right side uses the extrapolated unit input. This holds conditionally even for a history-dependent parent fixed before the private choices. Its mean is at most R/(2t) by TBB2. For the nominal target it exceeds that by at least R times 0.032 by STR2 without noise. Reject above the midpoint of these two bounds for the sample mean. Conditional Hoeffding bounds each error by exp(−N R² 0.032²/(8 C²)), using interval length 2C and multiplying conditional centered exponential moment bounds. At the largest radius a billion trials suffice at one percent errors. This deliberately loose upper bound is not a recommended experiment. Together with WSC3 it establishes inverse-square scaling as R decreases for these fixed hypotheses. No claim of a sharp finite constant.

## Decision

The weak-only two-basis test fails the 100000-shot gate. The bright-standard test changes the input resource. Next investigate a different bath observable or a matched multi-copy interaction, and keep reconstruction risk distinct from certification power.
