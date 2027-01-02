# Fixed-response rigidity for the three-slot bank
## Record check
[Screen](bibliography/), [pole guards](../phase-2817-pole-leakage/LAW.md), [table](../phase-2815-drive-table/LAW.md), [intrinsic coordinates](../phase-2790-covariant-capture/LAW.md). Reopen 2817-7 by varying the realization while holding its complex field response fixed. Rotation reference time, bounds and error tests were selected after exploration.

## GG2818A · CONDITIONAL · Equivalence class
Use the *actual* nominal DT2815 table d (stored dyadics, before actuator command rounding). Fix the same two complex output kernels on [0,1], constant port b e₃ and terminal selection. Allow arbitrary absolutely continuous changes of the two dark coordinates, and compare all three-slot passive Hermitian controls, with bounded measurable generators, that give these kernels. Outside [0,1] the intended generator is zero. The two driven cross couplings share a scalar gain error. Other blocks are ideal. For the pole test use the same nominal pole on those couplings and allow even unrestricted exact inverse commands. A common gain on all Hamiltonian entries would be a different experiment.

## GG2818B · PROVED · Orbit
Write the exact backward rows as V=[X,q] and z=bq. Then VV*=G=I−∫ₜ¹zz*, by differentiating. Thus XX*=G−qq* is fixed. For the reference it exceeds .04 I by C. Any other realization has rows VU with U=diag(R,1), R unitary, since X is invertible and the bright column agrees. Here R is absolutely continuous and R(1)=I. Writing the reference skew generator J, the transformed one is

    J₂=U*(J+iλnn*)U+U*U',

where n is a unit vector spanning ker V and λ is real. Indeed subtract the two backward equations after undoing U. The difference is skew and annihilated on the left by V, hence is i times a real multiple of the one-dimensional kernel projection. Conversely every such choice gives the prescribed rows. The bright diagonal change is iλ|n₃|². Invertible X implies n₃ never vanishes. Therefore fixing that diagonal at zero forces λ=0.

## GG2818C · NUMERICAL · Rank and reference
The [replay](checks/control.py) regenerates the table and PL2817 forward sensitivities. On every cell the trial q of DT2815 has squared Bernstein norm below .155. The exact rows differ pointwise from the trial by less than 10⁻⁸ by backward contraction, terminal defect and integrated residual. Thus ||q||²<.156 and ||q(0)||<10⁻⁸. The integrated operator discrepancy from the ideal orthonormal attenuated row map is below 2·10⁻⁹ in Hilbert–Schmidt norm by DT2815E. Restricting the input to any subinterval preserves that bound. Hence G≥(.2−10⁻⁷)I by the Gram difference inequality. This proves the strict margin in B. The PL2817 gain derivative in the prehistory guard has norm above .329, including the factor √(1−exp(−392)).

## GG2818D · NO-GO · Gain cannot be corrected by dark rotations
At λ=0, multiplying the cross blocks by any scalar real gain commutes with U conjugation and leaves the connection U*U' unchanged. Thus the two perturbed systems are related by exactly the same transformation, including prehistory by constant extension of R. Their complete complex field responses coincide at every such gain. In particular all retain the nonzero guard derivative in C. At absolute gain error 21 ppm the leakage exceeds .0000065 using the same quadratic remainder as PL2817B, even allowing 10⁻⁹ extra integrated command error. This holds for either sign and does not require a bound on the dark rotation speed.

## GG2818E · PROVED · Cost of breaking the orbit
Even allowing a bright shift, first-order gain cancellation requires ∫|λ|>.069. Undo U. The unit bright initial state differs by less than 10⁻⁶ from a unit kernel vector at zero: its distance to the kernel is at most ||q(0)||/√λ_min(G(0)), and normalization at most doubles the distance. The forward nominal trajectory x from this kernel vector stays in ker V(t) by the forward and backward equations. Its perturbed counterpart under iλnn* is exactly exp(−i∫₀ᵗλ)x. The derivative of the terminal rows on a bright initial input is the integral of minus V times the cross-block part of the generator times the forward state. This is variation of constants at unit gain.

Put L=∫|λ|. Compare with the reference derivative rotated by the midpoint of the phase range. The phase excursion about that midpoint is at most L/2. The reference cross-block norm integrates to at most 9. For the added term, with s=|n₃|², V applied to the cross-block part of nn* acting on n equals q n₃(1−2s) by Vn=0. Since V is contractive, ||q||≤√(1−s), so this term costs at most √(s(1−s))|1−2s|≤1/4 (square and maximize). Restoring the true bright initial vector incurs at most (18+L)10⁻⁶ by contraction. The prehistory factor is at most one. Consequently the derivative norm is at least

    .329−(9/2+1/4)L−(18+L)10⁻⁶,

positive for L≤.069. This bounds an integrated kernel-generator coefficient, not the scalar bright diagonal itself.

## GG2818F · NO-GO · Pole moment
Return to λ=0 and impose dark-block peak ≤31, so ||R'||≤31. The nominal cross column is R*d. Its endpoint exponential average p_R at rate 96 differs from the reference average rotated by R(1−2/128)* by at most

    ∫₀¹ 96 exp(−96s) ||d(1−s)|| ·31|s−2/128| ds.

The replay bounds d by the cell Bernstein norms, divides each of the first 16 backward cells into 16 pieces and uses the largest distance per piece. Alternating Taylor sums bracket exp(−3/64). The remaining mass costs at most 38 exp(−12) by unitary distance. The [output](experiments/control.txt) bounds the difference below 1.25. Since ||p||>2.815, ||p_R||>1.56 for every such rotation. PL2817C now gives post-window pole derivative above .0038. The port gain has no first-order post-window component. Independent cancellation of both columns is impossible here.

## GG2818G · NO-GO · Finite mismatch
For either sign of relative pole error |β|=.002 and unit gain, the post-window drive is β times the rate-96/(1+β) average of R*d divided by 1+β, decaying at that rate. The resolvent identity PL2817B bounds the change of average by 2·19|β|. Thus the initial norm exceeds 1.48|β|. The first interaction of this actual tail with post-window inputs has norm above 7·10⁻⁶ by the PL2817C integral with rate below 97. Its integrated drive norm is at most 19|β|/96. The higher-order combined row remainder is bounded by the square of that integral as in PL2817B. An additional upstream rounding error bounded by 2/2³² throughout the unit interval contributes less than 10⁻⁹ in combined norm by contraction. Together these cost below 2·10⁻⁷. Thus post-window leakage alone exceeds .0000068. This does not exclude changing the capture plane, the bright diagonal or the number of slots. OPEN — test a genuinely different response with guard cancellation imposed during synthesis.
