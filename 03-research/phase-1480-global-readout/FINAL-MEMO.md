# CLOSED · Mixing before and after the noisy gate
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1479-4. The global input construction and largest-mass guarantee are post-design extensions. Preserve the 1471 frame-averaged continuum channel with independent trials, trusted rotations, known sign law and one controlled sign per copy. The four collected modes are ordered 1,2,3,4 with logical pairs (1,2),(3,4). In charge two the input density has baseline Q times identity, excess P−Q on the complementary words A=13,B=24, and coherence H times the complex disk parameter. As in 1478 use worst-bath P=56/625, Q=87/1250, C=P+Q, κ=(P−Q)/C and H=1/25. Other charges are blind. The controlled sign negates 24, and random signs act on orbitals 2 and 4.

## GR1480A · PROVED · Cost of an entangled logical effect
Keep within-pair rotations before the gate. Grant any passive orbital readout afterward including feedback and Slater ancillas. By 1466 A refine to weighted determinants. For a nonzero logical projection absorb its squared norm into the weight W and call the resulting unit logical vector v. Write c=2|v00 v11−v01 v10|. In this scaling the remaining amplitudes on 12,34 have squared norms summing to at least c by the vanishing four-mode Pfaffian and arithmetic-geometric mean. These blind words each have probability Q and no coherence with the logical sector. Zero logical projections contribute no information.

Pull v back through the controlled sign to ψ and denote its concurrence by d. Symmetric noise s=2/3 yields the logical effect
    E=s|ψ〉〈ψ|+(1−s)diag(|ψ|²),
since all nontrivial sign characters have mean s. The full probability must also include the blind cost at least WQc.

## GR1480B · PROVED · Sharp leading bound for global output counting
The two-dimensional real signal plane has orthonormal basis (A+B)/√2 and i(A−B)/√2. In that basis the two derivatives are H times real traceless Pauli matrices up to sign. Every real unit direction is maximally entangled and remains so under local input rotations. Compress E to this rotated plane and take real parts. Write l≥m for the eigenvalues and p=l+m. The gradient length is WH(l−m) and central probability is at least W[Q(1+c)+(P−Q)p].

A maximally entangled direction has squared overlap with ψ at most (1+d)/2: in Schmidt coordinates its two diagonal entries have modulus at most 1/√2 and the Schmidt coefficients have product d/2. Its diagonal expectation on diag(|ψ|²) is a convex combination of half the even and odd logical parity masses since opposite entries have equal modulus. Each mass is at least |d−c|/2 by the reverse triangle inequality applied to the two amplitude products before and after changing the 11 sign. Hence
    m ≥ M=(1−s)max(d−c,0)/4,     l ≤ L=(1+sd)/2−M.

We need (l−m)²/p ≤ (1−κ)(1+c)/2+κp for p>0. Subtract the right side. The result is convex in (l,m,c) by quadratic over linear, with continuous extension on l=m=0. On the triangle M≤m≤l≤L the diagonal vertices satisfy the inequality immediately. At (L,M) the expression is convex on each of c≤d and d≤c because both bounds are affine there. It suffices to test the four unit square corners. The [certificate](experiments/local.txt) gives nonnegative slack after multiplication by p.

Thus Fisher trace per effect is at most WH²p/C. Completeness gives ΣWp=2 since the pulled-back measurement sums to identity on the logical space. The total bound 2H²/C=4/199 extends to leading minimax risk by the shrinking-prior argument of 1479 C. Its passive matching estimator still works. Hence 199 remains exact with unrestricted passive output mixing for local inputs.

## GR1480C · PROVED · A global input rotation defeats the obstruction
Now permit mixing between pairs before the gate. Define
    g=(13+14+23−24)/2,     h=(12+34)/√2.
These orthogonal unit forms each wedge with itself to positive volume and wedge with each other to zero. Therefore (g−ih)/√2 and (g+ih)/√2 are simple unit wedges with mutual wedge of modulus one. Indeed zero Pfaffian gives rank two, and equality in the volume bound for their four orthonormal-within-pair factors forces orthogonality across the two planes. A one-particle unitary sends A and B to these wedges by mapping their factors to the respective orthonormal frames, absorbing phases into one column per pair. No interacting preparation is required. The real signal directions now map to g and h. Choose one of the two disk coordinates by a prior phase shift on orbital 1. Its derivative becomes H times the projector difference on g,h. The other derivative connects the two sectors and is invisible in the following measurement.

After the noisy controlled sign count in local X bases. Pulled back through the ideal gate the four logical outcomes are the orthonormal graph words (13+j14+i23−ij24)/2 for signs i,j. Random signs permute them, while the two double occupations remain individually resolved. Thus in the six outcomes the g weights are the four sign probabilities π_i followed by two zeros. The h weights are four zeros followed by 1/2,1/2. No cross term contributes. Write u for the sum of weights per outcome and ε for the sign of their difference, arbitrary at zero. Central probabilities are Q+(P−Q)u and slopes εHu. This holds because the baseline is the full charge-two identity and both logical and double sectors are preserved during decoding.

## GR1480D · PROVED · Finite reversal and scope
The central trace divided by 4/199 is
    R=1/2+Σ_i π_i²/(1−κ+2κπ_i).
To attain a finite uniform guarantee, choose a uniform axis and independently randomize its polarity by an extra π phase. With J=4R/199, report along that axis the polarity times 2εHu/[J(Q+(P−Q)u)], zero outside charge two. Polarity averaging cancels the intercept and gives mean equal to the disk vector after axis averaging. It also cancels signal terms in the second moment, bounded by 4/J since other baths decrease all central probabilities. The n-shot mean has worst risk at most 199/(nR).

For the symmetric law (.75,1/12,1/12,1/12), R=52882/50243. At 100000 shots the upper bound is 9998357/5288200000 < .00194, strictly below the adaptive passive floor of 1478 B. Hence input mixing changes the conclusion even when arbitrary passive output mixing alone would fail asymptotically. These statements concern different receiver classes. The earlier equal-distance contrast cannot be extrapolated to this larger class.

For largest probability t≥1/2 the minimum R of this construction occurs at three equal remaining probabilities by strict convexity of u²/(1−κ+2κu) (second derivative 2(1−κ)²/(1−κ+2κu)³). This minimum increases strictly with t by derivative ordering. Its crossing of one lies between .700092 and .700093 by rational bisection. This is sufficient, not a global threshold. Next test whether all nonpassive sign channels can improve the disk when both orbital rotations are unrestricted.
