# CLOSED · Orientation and scale have different calibration prices

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Retain the independent full rotations, continuous mixed orbital inputs and unrestricted receiver of [CC1343](../phase-1343-calibrated-coherence/FINAL-MEMO.md). Take n unknown signals and m independent known c=1 pilots, each with its own fresh reference and independent common angle. Total preparations n+m. The reference has known mass p>0 on one level pair with gap 2k for fixed odd k, equal populations there, and any remaining mass on a separate incoherent level. Its complex moment coefficient z in CC1343B satisfies pr≤|z|≤2pr with known 0<r≤1/8. Both modulus and phase are unknown and stationary. Put w=pr², A=nw, B=mw. Constants may depend on k. This is a budget for independent pilots of prescribed type.

## PT1344A · PROVED · Pilot threshold and orientation lower bound

As A tends to infinity, attaining the known-reference worst squared risk order A^(−1/k) requires and, up to constant factors, is achieved by the following pilot counts:

* k≥3 or known modulus at any k: log(A)/w.
* k=1 with unknown modulus: log(A)/w + nw.

Here necessity means a lower bound up to constants, sufficiency allows a large enough constant. The oracle rate follows from CC1343A and its moment construction with disclosed z. A bounded A already prevents consistency.

Compare c=1,z=pr to c=−1,z=−pr. Signal states coincide by quarter-turn symmetry. Even giving the receiver each pilot reference before rotation suffices to simulate the actual pilot. Those references commute, with eigenvalues p(1/2±r) swapped in the block. Their classical root affinity is 1−p+p√(1−4r²)≥1−4w. Product affinity raises this to m. By Cauchy–Schwarz on square roots, TV≤√(1−affinity²). Thus average sign error is at least (1−4w)^(2m)/4 ≥ exp(−16B)/4. Squared risk dominates sign error at the endpoints. This proves logarithmic necessity and rules out consistency for bounded B.

## PT1344B · PROVED · Orientation and radial estimation

Use the CC1343B projected moment (inverse pulse allowed). Its complex signal mean is z c^k and pilot mean z, with variance ≤C_k p. From the m pilots obtain a direction estimate within complex distance |z|/2 of z before normalization except with probability ≤C exp(−bB), b>0. Indeed split into blocks of ceiling(K/w) samples, discard leftovers, and use coordinate medians of block means. Chebyshev makes each block miss radius pr/4 with probability ≤1/16 for sufficiently large K. The probability at least half miss is at most 2^h (1/16)^(h/2) for h blocks by independence. Enlarge C for small budgets. Take any direction for a zero estimate.

Project the signal average U onto this direction and use its sign. On pilot success the projected mean magnitude is at least |z||c|^k/3 by the triangle inequality. For a=|c|>0 the wrong-sign probability is bounded by C exp(−bB)+min(1,C/(A a^(2k))) using independent batches. Multiplication by a² bounds the sign contribution by C'(exp(−bB)+A^(−1/k)) by splitting at a=A^(−1/(2k)).

If |z| is known, the clipped kth root of |U|/|z| estimates a with squared risk O(A^(−1/k)) by the root inequality and Jensen. Otherwise use the entire balanced signal record W=Y+iZ even outside the reference block. Conditional covariance eigenvalues are 3.5±2c, so E|W|⁴=98+16c² by normal fourth moments. The average Q of (|W|⁴−98)/16 estimates a² with variance ≤C/n by bounded eighth moments. Square root after clipping yields squared risk O(n^(−1/2)), sufficient for k≥3. Combining any magnitude estimate d with the estimated sign costs at most 2(d−a)²+8a² times the sign error indicator on the second term only.

## PT1344C · PROVED · Unknown scale at k=1

Suppose A,B≥1. Let V be the ordinary pilot mean, reusing the direction pilots. Choose d in [0,1] minimizing

n(Q−d²)² + (|U|−d|V|)² / (p/n+d²p/m).

Take the smallest minimizer, measurable by compact interval minimization. The objective at a has bounded expectation by the variance bounds, without independence of Q and U. Let Z be one plus this objective, n|Q−a²|², n|U−zc|²/p and m|V−z|²/p summed together. Then E Z≤C. By optimality and triangle inequalities with s=a+d,

(d−a)² ≤ C Z (1/A+s²/B),      (d−a)² s² ≤ C Z/n.

For the first inequality, bound |z| times the magnitude error by the fitted residual plus the two mean errors weighted by 1,d. The second follows from the radial residual. If s>0 take the minimum and use min(s²/B,1/(ns²))≤1/√(nB). At s=0 error vanishes. Together with PT1344B this gives risk O(1/A+1/√(nB)+exp(−bB)). Therefore B of order log A plus A²/n suffices.

For necessity take 1≤B≤n (larger B already suffices for the scale term). Put a=(B/n)^(1/4)/16, u=η/√B, d=a(1+u/2), z=3pr/2, y=za/d. Here η is a small positive constant ≤1. The two admissible experiments (a,z),(d,y) have identical linear product. Pilot references before rotation have squared root distance ≤C p r² u² by diagonalizing the common real block: changed eigenvalues differ by ≤2pru and are ≥p/4. Thus total pilot squared root cost is O(η²).

For signals use the matrix-density oracle of [RO1342B](../phase-1342-reference-order/FINAL-MEMO.md). Its diagonal equals the population matrix D times a scalar even function of c. Its only off-diagonal is z times an odd angular Fourier coefficient F(c,x) or its conjugate. On [0,1/8] the diagonal scalar changes by at most C|d²−a²| G(x), where G is a polynomial in |x| times exp(−|x|²/(2·2.75)). Indeed its derivative vanishes at zero and its second derivative has this envelope. The same Lipschitz bound in c² holds for F(c,x)/c by writing it as the integral of F' along the segment from zero and using F''(0,x)=0 and the third derivative envelope. Enlarge the polynomial as needed. Since za=yd, the off-diagonal change is bounded by C|za||d²−a²|G(x). Applying the weighted square-root bound CC1343A, diagonal factors sum to one and |za|²/p≤1. Integrating gives squared vector distance ≤C(d²−a²)² uniformly in p,r. The n-copy cost is O(n a⁴ u²)=O(η²). Product overlaps are nonnegative, so these squared costs add as upper bounds. Choosing η small ensures TV≤1/2 even for collective readout. Testing by nearest estimate forces worst squared risk at least (d−a)²/16, of order 1/√(nB). Consequently oracle order requires B at least a constant times A²/n, or m at least a constant times nw. This completes PT1344A.

## PT1344D · NO-GO · Universal logarithmic calibration

For fixed p,r and k=1, logarithmically many pilots suffice for orientation but fail for unknown modulus at the oracle rate. Consistency alone requires and suffices that both A and B diverge by the lower bounds and the radial plus sign estimator. For fixed w and k≥3 the oracle rate itself is slower, and logarithmically many pilots suffice even with unknown modulus.

## OPEN

The [check](checks/local.py) tests exact moment and scaling identities at selected inputs. The proof is analytic. No optimized finite constants, multiple coherent blocks, correlated pilot design, hardware implementation or priority certification is claimed. Next determine when simultaneous harmonics internally determine the amplitude without a linear pilot budget.
