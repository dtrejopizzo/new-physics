# A sharp uniform modulus at the Fisher endpoint
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CO1914A–B](../phase-1914-common-optimum/LAW.md). Retain the rotating projection hypotheses, order-bounded tangents and normalized rewards. Set ε=W−I and V₀=s(|C|). The worst possible positive excess V−V₀ over models and records with deficit at most δ is of order 1/log(1/δ) as δ tends to zero. Constants are universal, without optimizing them.

## LT1915A · PROVED · Real exponential transfer
By finite alignment it suffices to bound scalar records with effects E_i and scalar scores u_i in [−1,1]. Their Fisher deficit e=W−Σ p_i u_i² is at most ε and their mean absolute score dominates V. General records follow by score binning and passage to the limit for each fixed polynomial below. Write

    B=Σ (C−u_i) E_i (C−u_i) ≥0,    s(B)=e.

The identity follows by the SLD equation. For every positive A and real t≥0,

    s(exp(tC) A exp(tC)) ≤ exp(2t) s(A).

Indeed the derivative is twice ℓ on the conjugated positive operator, at most twice the current value by tangent domination. For integer k≥1 differentiate Σ exp((k−t)u_i) s(E_i exp(tC)) from 0 to k. Its derivative has modulus at most exp(k−t) times the square root of s(exp(tC) B exp(tC)) by Schwarz on the effect square roots and Σ E_i=1. Therefore

    |s(exp(k C))−Σ p_i exp(k u_i)| ≤ k exp(k) √e.

This comparison uses bounded operators only and holds in arbitrary von Neumann type.

## LT1915B · PROVED · Uniform upper modulus
On [exp(−1),exp(1)] approximate |log y| by the first N cosine modes of g(θ)=|log(cosh 1+sinh 1 cos θ)|, replacing cos(jθ) by the Chebyshev polynomial T_j((y−cosh 1)/sinh 1). The resulting polynomial P_N has uniform error ≤A/N for an absolute A. Indeed g is continuous with two smooth pieces on [0,π], bounded second derivatives there and a finite first-derivative jump. Two integrations by parts give coefficients bounded by A/j², taking A at least 2/π times the sum of endpoint derivative magnitudes, jump magnitude and integrated absolute second derivative. The absolutely convergent series equals g since the continuous difference has zero moments against all polynomials in cos θ, dense by polynomial approximation.

The affine argument has absolute coefficient sum below 3. The recurrence T_{j+1}=2xT_j−T_{j−1} gives coefficient sums at most 7^j after substitution. Since the cosine coefficients have modulus at most two, P_N has coefficient sum ≤4·7^N. Applying A to its powers at y=exp(u) gives

    V−V₀ ≤ 2A/N + 4N (7 exp(1))^N √ε.

For ε≤δ take N=floor(log(1/δ)/(4 log(7 exp(1)))) for sufficiently small δ. The second term is O(N δ^(1/4)), giving the asserted upper order. At zero let N grow.

## LT1915C · PROVED · A physical POVM counterfamily to every positive power
Let n≥2, q=1/10000, α=1/400. On sites 0 through 2n take diagonal reference probabilities p_j=q^j/Z with Z the finite sum. Let H be the real symmetric path adjacency with first edge 1/√n, all others one, zero diagonal. Let K cut only the final edge, leaving the last site isolated. Both norms are at most two by row sums. Use C=αH and tangent density (sC+Cs)/2, writing s also for its density. It is centered. Conjugating this density by s^(−1/2) gives a matrix of norm at most α(√q+1/√q)<1 by row sums. Rotation by the even-site projection therefore gives an admissible disk, with imaginary second tangent and real first tangent.

Measure the spectral projections of αK. The transverse scores vanish by reality. The scalar scores equal the spectral values since both s and every such projection are block diagonal across the cut and C−αK is off-block. Randomize between the two logged bisectors of CO1914A. This single POVM has

    ε_n=α²(p_{2n−1}+p_{2n}),     V−V₀=α s(|K|−|H|).

For the first identity use s(C²)−α²s(K²), whose cross terms vanish. We bound the second from below.

For an unweighted tail of length j define g₀=0, g_j(t)=1/(t+g_{j−1}(t)) for t>0. Schur elimination in tI+iH shows the root inverse entry is R_H=1/(t+g_{2n}/n), and R_K uses g_{2n−1}. These real entries also equal the root entries of t(t²+H²)⁻¹ and its K counterpart by taking real parts. Even iterates lie below the positive fixed point and odd ones above it since the map is decreasing. Thus R_H≥R_K. Also g_{2n}≤nt by iterating g_{2j}≤t+g_{2j−2}, and g_{2n−1}≥1/(nt). On [1/(4n),1/(2n)] we have tR_H≥1/2 and tR_K≤1/5. The scalar identity |x|=(2/π)∫₀^∞ x²/(t²+x²) dt gives

    (|K|−|H|)₀₀ ≥ 3/(20π n) > 3/(80n).

For 1≤j≤n the diagonal moments through degree n agree because a closed walk using the cut edge takes at least 2(2n−j) steps. On [−2,2] the polynomial truncation of 2|cos θ| in x=2 cos θ through degree n has error ≤4/n. Indeed integrating separately on either side of π/2 gives absolute coefficients 8/[π(4k²−1)] at 2k, zero at odd indices, with telescoping tail. Hence each such diagonal difference has modulus ≤8/n. Later sites have bound four by norms. Consequently

    s(|K|−|H|) ≥ [3/80−8q/(1−q)−4n q^(n+1)/(1−q)]/(Zn) ≥ 1/(32n),

using Z≤1/(1−q) and n q^(n+1)≤2q³. Since ε_n≤2α² q^(2n−1), the least n≥2 satisfying this last upper bound ≤δ is O(log(1/δ)). This proves the matching lower order for every sufficiently small tolerance. The obstruction persists after tensoring with a faithful type III spectator by constant lifts. It varies the reference and dimension and makes no claim about fixed-device rates or electronic implementation.

## LT1915D · NUMERICAL · Controls
[Exact script](checks/control.py), [output](experiments/control.txt). Rational controls check both endpoint resolvents, the tail budget and the predicted Fisher cost for square n. The analytic proof covers all n≥2.
