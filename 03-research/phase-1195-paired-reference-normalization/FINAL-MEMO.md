# CLOSED · Resetting and drifting references

## Record check

Reopen [1194](../phase-1194-adaptive-reference-law/FINAL-MEMO.md) with a different denominator from [1187](../phase-1187-interleaved-phase-reference/FINAL-MEMO.md). [806](../phase-806-block-phase-drift/FINAL-MEMO.md) treats block offsets for a different angle model. [912](../phase-912-pilot-pair-extrapolation/FINAL-MEMO.md) treats Gaussian detuning. See [search](bibliography/) and [rational examples](experiments/pairs.txt).

## PRN1195A · PROVED · No rate condition linking resets to sample size

Use the ideal experiment of 1194B with N=Bm attempts in B known blocks of m slots, fresh labels, full Bob storage until disclosure and only classical history across shots. In each slot a private choice selects coherence p_j or x p_j, |x|≤1, where p_j has unit modulus. The entire unknown path is fixed independently of the private randomization. Within each block its phases lie in some arc of length Δ radians, with unrelated origins. Let R be minimax squared complex risk.

* If m tends to infinity and the known upper bound Δ tends to zero, then for **any** sequence of block counts B≥1,

      lim (N/4) R = (1+√2)²/4.

* For fixed Δ<π and m≥max(6,2/cos²(Δ/2)), R is of order 1/N uniformly in B,m. Constants may depend on Δ. A fixed positive Δ strictly increases the limiting lower constant compared with the shrinking-arc result.

The constant-path submodel supplies the first lower bound, including the stronger classical prefix bounds of 1194C. The upper proof does not assume a probability law for drift.

## PRN1195B · PROVED · Exact cross-moment cancellation

In a block, after any preliminary learning, fix two unit complex axes u,v for signal and pilot. Randomly partition the remaining l slots uniformly into six nonempty groups of prescribed sizes. Independently measure signed bits along u,iu on two signal groups, v on two pilot groups and iv on two more pilot groups, using 1185B. The schedule can be sampled before these l slots. Denote the two signal means by A,B₁ and the four pilot means by C₁,C₂,D₁,D₂. Within each repeated pair use equal sizes. Form

    Y=u(A+iB₁),   Z=v[(C₁+C₂)/2+i(D₁+D₂)/2],
    F=Y conjugate(Z),   G=C₁ C₂+D₁ D₂.

Conditional on the preliminary observations, the exact means are

    E F=x μ,   E G=μ,   μ=(|Σ p_j|²−l)/(l(l−1)),

where sums are over remaining slots. Each product uses distinct groups whose ordered slot pairs are uniform without replacement. Expanding the dot and cross products therefore reconstructs the mean of p_j conjugate(p_k) over j≠k, real by interchange. In particular μ≥cos Δ for Δ≤π. The residual F−xG has zero mean for every path, even when the preliminary measurements poorly predict later phases. The [check](checks/pairs.py) enumerates 720 assignments for an example.

For fixed Δ<π, μ need not be positive for short blocks. In fact at m=6, three phasors at each end of an arc near π can yield negative μ. For this reason the following fixed-arc rate proof uses the ordinary pair normalizer only when m is sufficiently large.

## PRN1195C · PROVED · Uniform asymptotic variance

Take h=ceil(√m) preliminary shots on each of the four Cartesian signal and pilot coordinates. Choose u,v as the normalized preliminary estimates, with unit fallback at zero. Let p be the first slot phasor. The mean squared errors of the two preliminary vectors relative to xp,p are O(τ), τ=Δ²+1/h, by bounded bit variance and the path diameter. Hence E|v−p|²=O(τ) and E Im(conjugate(u)xp)²=O(τ), uniformly even at x=0, by the same projection inequalities as 1194.

Take ceil(m√τ) slots in each radial pilot group. Divide the remaining slots into fractions a,b,a for radial signal, tangent signal and total tangent pilots, with a=1/(2+√2), b=√2 a. Round within two to split tangent pilots equally. These sizes are feasible eventually. Write r=|x|. All following errors are uniform in the path and x.

Here are details of the mean-square expansion. For any group of size n the group mean minus its full remaining population expectation splits into a centered measurement noise and a random assignment term. Conditional on allocation the noise variance is the sum of individual bit variances divided by n². Assignment variance is at most Δ²/n by sampling without replacement. Distinct measurement noises are orthogonal by conditional independence. Each group deviation has fourth moment O(n^(−2)): independent bounded centered bit sums give this by expansion. For assignment, reveal the n draws successively. The Doob increments of the sample sum are bounded by two, since the change in expected remaining sum offsets part of the draw. For partial martingale M and next increment d, expanding (M+d)^4 conditionally bounds the expected increment by 24 E M²+32 E|M|+16, and E M²≤4n. Summation proves the claim, also for deterministic full sampling.

The radial pilot bit variance averaged over preliminary records is O(τ), since 1−Re(conjugate(v)p_j)²≤|v−p_j|². Thus the radial pilot errors have second moment O(√τ/m)=o(1/m). Assignment terms in all large groups are also o(1/m) in second moment. Every product of two group deviations has squared expectation in the sense of mean square O(1/(m²τ))=o(1/m) by the fourth moment bound. In the linear expansion of F−xG about the population means, the tangent pilot coefficients from G are negligible: the population tangent has second moment O(τ), and the conditional tangent variances are O(1/m). The factor multiplying the signal noise has modulus at most one, and the factor multiplying the averaged tangent pilot noise has modulus at most r. The signal radial noise variance is at most (1−r²+O(τ))/(am+o(m)), since its missing squared projection is the squared tangent, with expectation O(τ). The signal tangent variance is ≤1/(bm+o(m)). The averaged tangent pilot variance is ≤1/(am+o(m)). The constant term of the expansion is zero since both population vectors use the same mean phasor. Orthogonality and Cauchy–Schwarz now give

    m E|F−xG|² ≤ (1−r²)/a+1/b+r²/a+o(1),
    m Var(G)=o(1).

Use independent block randomizations. For block averages F̄,Ḡ, report the disk projection of F̄/Ḡ if Ḡ>1/2, zero otherwise. For each fixed 0<ε<1/2, eventually E Ḡ≥1−ε/2. Chebyshev gives Pr(Ḡ<1−ε)=o(1/N). Else the squared error is bounded by |F̄−xḠ|²/(1−ε)². Exact centering across blocks and bounded projected loss on the exception prove A after sending ε to zero. In particular there is no accumulated ratio bias assumption.

## PRN1195D · PROVED · Fixed arcs

For fixed Δ<π, set c=cos(Δ/2)>0. With no preliminary shots, μ≥(mc²−1)/(m−1) since projection on the arc midpoint is at least c. Thus for m≥max(6,2/c²) use six groups of comparable sizes and fixed axes. The same variance proof with bounded coefficients gives O(1/m) variances for G and F−xG. Use threshold c²/4 on the averaged denominator. The same Chebyshev argument gives O(1/N).

An initial proposed extension to all m≥6 was dropped because the preceding finite-population correction can cancel the denominator. This does not prove impossibility for the excluded short blocks.

For the converse choose 0<Δ<π. Randomize each slot independently between phases θ±arccos v with equal probabilities, for any unknown v strictly between c and one. Every realization meets the path bound. The randomization is a prior over deterministic paths, so the worst risk dominates its average. By affinity the effective signal has coherence s exp(iφ) and the pilot v exp(iθ), where s=vr and the target is (s/v) exp(i(φ−θ)). Both arms see this attenuation.

Use the weighted integration in 1194B on independent coordinates s,φ,v,θ, with smooth squared bump densities localized at any interior 0<s<v, c<v<1, and uniform angles. Write e for the target unit direction and f for its quarter turn. Use columns

    √(1−s²)e,  f/s,  −√(1−v²)e,  −f/v.

The radial-tangent disk bound at q=1 gives conditional squared score cost at most one for either choice. The prior and divergence cost is finite on the support. Pairing with the target derivatives, taking N to infinity and then shrinking the supports gives

    liminf (N/4) R ≥ [ (1+√(1−v²r²)+r(1+√(1−v²))) / v ]² /4.

Take v down to c by continuity. At r=1/√2 this strictly exceeds the no-drift constant. For c=4/5 and r=3/4 it gives 225/64. This obstruction uses independent temporary rotations and unknown contrast, not a universal detector threshold. The fixed-arc leading constant remains open.

## Next decision · OPEN

Can a causal strategy attain the fixed-arc lower envelope when the earlier slots do not forecast the later arc center? The ideal block result does not certify finite hardware or a four-bit advantage at 100000 attempts. Priority and all gates remain open.
