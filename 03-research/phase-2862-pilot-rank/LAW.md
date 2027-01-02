# A pilot-only witness for loss of a second drive direction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [upper-band removal](../phase-2861-band-removal/LAW.md), [pilot bounds](../phase-2848-coupled-slopes/LAW.md), [one direction](../phase-2824-ray-counts/LAW.md). Reopen 2861-7 with an observable lower test for large deletions. Unlike 2824, allow a complex scalar waveform and nonzero transverse coupling, but require a common receiver. Numerical test thresholds chosen from the certified population bounds.

## PR2862A · CONDITIONAL · Comparison
Use the two independent 22500-shot groups of CS2848 at ±.8. Record + or − for either exclusive click and zero otherwise, including failed heralds. The reference may be either certified bank of BR2861. The rival has the same blank star geometry, fixed-direction bright port, independent .8 transmission and any fixed passive output rotation. No dark mixing during capture, extra incident ports, dark noise or pilot-dependent controls. All nuisance parameters may differ between devices within their contracts. The test needs no known nuisance values.

## PR2862B · PROVED · Observable rank
Let P₀ have the two group laws as rows restricted to the two exclusive outcomes. Write p for row sum and μ for signed mean, with group subscripts + and −. By CS2848C, Q=.060214≤p≤P=.060690, |p₊−p₋|≤.000252 and μ₊−μ₋≥1.6·.035025 after orientation. Hence

    |det P₀| = |μ₊p₋−μ₋p₊|/2 ≥ (Q·1.6·.035025−.000252P)/2.

Form H by taking entrywise square roots. The two determinant cross products of H sum to at most P by Cauchy. Their difference times their sum is det P₀. Since the largest singular value is at most √(2P), the smaller singular value exceeds .079 by [arithmetic](checks/control.py). Row and column swaps do not matter.

## PR2862C · PROVED · Weak direction
Suppose a fixed complex unit vector w in the two dark slots satisfies ∫|w* d(t)|dt ≤1.000001·.013 for the delivered drive over capture. For any unit field input the bright amplitude has modulus at most one by energy balance. Integrating the dark equation from vacuum bounds the field row along w by this integral in operator norm. The CAR occupation along its rotated output is thus at most .8 times the squared bound for any incoming fermionic state. Vacuum initial modes and loss inputs add no occupation. Rejection can only reduce the unconditional weight.

For each pilot let S be the subnormalized one-particle sector density matrix with diagonal the two exclusive probabilities. In the common output basis (v,w) after rotation, v perpendicular to w, w*Sw is bounded by the weak occupation. Write each square-root probability as ||S^(1/2)e_i||. Dropping the w component of e_i gives |v*e_i|√(v*Sv) with error ≤|w*e_i|√(w*Sw) by reverse triangle inequality. The resulting two rows are proportional. Summing squared errors bounds the smaller singular value by √1.6·1.000001·.013 < .017. This does not require real temporal modes.

## PR2862D · PROVED · Paid test
Take the smaller singular value of the empirical square-root matrix and declare the reference class above .048. An error needs Frobenius perturbation at least .031 by the minimum norm characterization, hence some entry changes by ≥.0155. For a binomial frequency f of mean p each one-sided tail at a boundary q costs at most exp(−nD(q||p)) by exponential Markov applied to (1−p+p exp(t))^n with t=log(q(1−p)/(p(1−q))), using limits at endpoints. Jensen applied to the square root likelihood ratio gives D≥−2 log affinity ≥2(1−affinity)≥(√q−√p)². Empty tails cost zero. A union bound over four entries and two tails gives error ≤8 exp(−22500·.0155²) per class. Thus the pilot transcript total variation distance is at least one minus twice this error. No claim of distinguishing two target values within a class follows.

## PR2862E · NUMERICAL · Verification
The [replay](experiments/control.txt) uses a positive Taylor partial sum of degree 25 for the exponential denominator. Distance exceeds .92814, above the .05 significance test, without using any target or off trial. This holds for the full transcript by marginalization.

## PR2862F · PROVED · Band test
For a retained period-four pre-gate waveform a(t), set G=(1/4)∫aa* over one period. With the AB2856 gate bounded by one and supported on one period, the command integral transverse to a minimum eigenvector is at most 4√λmin(G) by Cauchy. Common positive filtering and gain increase this by at most 1.000001. Therefore λmin(G)≤.00325² suffices for C. For complex Fourier vectors G is the sum of their outer products by orthogonality, monotone under nested bare retention. The DC-only limit always passes this weak-direction test, regardless of reoptimization of DC. Hence removing all nonconstant harmonics changes the pilot experiment substantially even allowing a new constant direction. Bare DC respects the amplitude cap by averaging and the ramp slew is at most 62. Any replacement matching the reference within .05 must exceed the Gram threshold. The converse is not asserted.

## PR2862G · OPEN · Boundary
This separates the DC endpoint and a neighborhood from the upper-tail result of BR2861. It locates no nonzero critical harmonic. The transverse criterion can be evaded by two independent low harmonics. Next test a nonconstant low-band rival using the guard cap to constrain the in-window drive. Equality of count laws is stronger than matching a risk guarantee.
