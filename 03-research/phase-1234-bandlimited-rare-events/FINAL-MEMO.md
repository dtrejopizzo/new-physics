# CLOSED · Spectral cutoff and the cost of amplifying rare failures

## Record check

[Design](DESIGN.md), [screen](bibliography/), [strict cones and local words](../phase-1233-causal-pilot-frontier/FINAL-MEMO.md). The observable is the probability of any occupation error after a fixed observation interval [0,T], compared to the fair independent pilot average f. This is a worst-input calibration question. It is not an enhancement of phase transfer.

## BC1234A · PROVED · Exact finite-order synthesis with a fixed frequency band

Fix a finite chain, the finite list of signed anti-Hermitian local generators G_j of CF1233C and any N≥1. Let z be a real scale parameter. Suppose piecewise constant controls polynomial in z with zero constant term implement a given propagator through order N at time T>0. For every Ω>0 the same Taylor coefficients can be realized with controls

    u_j(t,z)=Σ_{r=1}^N z^r u_{jr}(t),

where every coefficient is a real Schwartz function on the entire line with smooth Fourier transform compactly supported in (−Ω,Ω). The preparation is at time zero and the readout at T. The waveforms are not switched to zero outside this interval.

**Proof.** Work in the finite-dimensional real algebra of complex matrices polynomial in z modulo z^(N+1), with ideal I of zero constant coefficient. Multiplication of N+1 ideal elements vanishes, so exp and log are inverse finite polynomials between I and 1+I. Let L be the real Lie span of the alphabet A={z^r G_j}. The logarithmic endpoint of the truncated equation U'=H U, H=Σ u_{jr} z^r G_j, belongs to L. Indeed for X=log U the right logarithmic derivative is

    H = Σ_{k=0}^{N−1} ad_X^k(X')/(k+1)!.

This follows by differentiating the polynomial exponential, or integrating exp(sX)X'exp(−sX) from zero to one. The polynomial in ad_X has constant term one and a finite inverse since ad_X is nilpotent on I. Thus the equation for X' stays in L from X(0)=0, by uniqueness on constant segments. For integrable controls the conclusion follows by approximation: the endpoint is a finite sum of ordered integrals through degree N and log is polynomial. In particular the log endpoint map from the real coefficient L¹ space into L is continuously differentiable, including continuous dependence of its derivative.

There exists a piecewise constant realization of the desired endpoint where this map has surjective derivative. To see this, take the span of Ad_g A_j over all words g of exponentials of real multiples of alphabet elements and all letters A_j. The span lies in L by the finite adjoint series. It is invariant under conjugation by each letter exponential, so differentiation gives invariance under bracketing by each letter. It therefore equals L by iterated bracketing and Jacobi. Select a basis of such conjugates. Append to the desired endpoint a product of words g exp(s_j A_j) g⁻¹ for these basis elements. At all s_j=0 the product is identity; the right-translated endpoint derivatives are the selected basis. Taking log preserves rank by the derivative formula above. All words fit in T by assigning positive durations to finitely many factors and rescaling their constant coefficients. At this stage no coefficient bound is needed.

Restrictions of the specified real band-limited functions are dense in real L¹[0,T]. Otherwise an annihilating bounded real function extended by zero has Fourier transform vanishing on the open band by testing smooth frequency functions and their real and imaginary parts. Its transform is entire by compact support and thus identically zero, contradicting Fourier uniqueness. Approximate the regular control and its finitely many basis directions separately in this dense class. For precision, apply the implicit function theorem to the log endpoint at u+Σ s_j v_j minus its target, with (u,v_j) as L¹ parameters. The derivative in the finite vector s is invertible at the regular tuple. Every sufficiently close tuple therefore admits an exact correction s near zero. The corrected coefficients remain band-limited by linearity. This step avoids inferring exact cancellation from mere approximation.

For fixed chain and N the chosen coefficients have finite global sup norms and derivative norms. Scaling z down meets any positive per-control amplitude and first derivative caps, and any fixed positive single-block integrated squared control budget. The true finite matrix evolution has an absolutely convergent Dyson series on bounded z sets by the exponential bound in the integrated generator norm. Its remainder after matching order N is O(|z|^(N+1)) in operator norm. No uniform bound in N or chain length is assumed.

## BC1234B · NO-GO · Fixed bandwidth even at observable global failure

Take m controls and two targets as in CF1233C. That proof supplies a finite product of exponentials of signed local generators with angles monomial in z, giving

    U_m(z)=I−i z^N (Π_{j=1}^m n_j) X + O(z^(N+1))

for some finite N depending on m, with X the target exchange. Use constant slots on [0,T] for this polynomial word and apply BC1234A. At fixed m let p be the failure probability on one full-control, unequal-target input. Then p/z^(2N) tends to one, and f/p tends to 2^(−m−1) because exactly two strings have nonzero leading off-diagonal amplitude. The block has fixed Ω,T and bounded local strength and slew. The entire waveforms may have tails before and after the experiment. No global signal with simultaneous exact finite time support and finite spectral support is used.

For each m choose z small enough to satisfy the caps, 0<p<1/m and f/p≤2^(−m). Put K=ceil(m/p) identical disjoint blocks on a line, with zero coupling between blocks. Each control remains in the same band. Even block Hamiltonians commute and occupation probabilities on product strings factor. Thus on the repeated selected string the probability of any failure is at least 1−exp(−m), whereas on fair independent pilots it is at most

    K f ≤ (m+1) 2^(−m).

There is no dimension-independent modulus tending to zero with f at fixed nonzero spectral bandwidth, time and local caps. For any fixed number of independent pilot trials the probability of seeing even one failure tends to zero by a union bound. The construction uses d=(m+2)K modes, unbounded total available controls and a many-particle input. It gives no such claim for fixed total energy, fixed particle supply, minimum command precision or failure density per site. In particular the per-block failure itself tends to zero. This contrasts with the exact finite-cone estimate, which survives arbitrary parallel replication.

## BC1234C · PROVED · Fixed resolution forces a size cost

In CF1233B let the time-integrated scale 6JT be fixed, with J bounding the sum of local terms on each bond in angular units. Suppose worst failure is at least ε>0 and f>0. For every integer R≥0 with 2^(2R+1) f≤ε/2, that inequality requires

    d ≥ ε/(2 B_R),   B_R=(8/3) Σ_{n≥R+1} (6JT)^n/n!.

Writing k=R+1 and x=6JT>0, the tail is at most (8/3) exp(x) x^k/k! since (k+j)!≥k! j!. The integral comparison for log(k!) gives k!≥(k/e)^k. Hence

    d ≥ (3ε/16) exp(−x) [k/(e x)]^k.

At fixed ε,x take R=floor(log₂(ε/(4f))/2) for sufficiently small f. Then log d ≥ [1/(2 log 2)+o(1)] log(1/f) log log(1/f) as f decreases to zero, with natural logs in the asymptotic expression. Thus a fixed detectable worst failure with a vanishing pilot rate requires more modes than any fixed power of 1/f. This is a necessary resource bound, not a matching construction cost. For the local controls above a uniform J exists because there are only finitely many generator types per bond.

## OPEN

A bound using total particle supply, aggregate control action or the finite precision of programmed waveforms could restore operational transfer. Determine which resource is decisive in the finite-aperture electron experiment. The counterfamily is an ideal lattice control result. No laboratory feasibility, continuum-device or priority claim follows.
