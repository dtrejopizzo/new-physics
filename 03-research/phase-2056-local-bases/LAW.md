# Two clocks, two local bases and a shared input budget
## Record check
[Design](DESIGN.md), [screen](bibliography/), [score compression](../phase-2055-clock-compression/LAW.md), [continuum geometry](../phase-2035-programmable-risk/LAW.md), [matched comparison](../phase-2053-matched-budget/LAW.md). Symmetry, the comparison with a redesigned input and the matrix budget were developed after design. No priority claim.

## LB2056A · PROVED · Exact two-angle problem
Work at one point on the constant-b path of IS2049C with two pairs of equally gated outputs, each pair sharing a clock. Allow a passive rotation within each pair fixed before either record is read. Put j=1−b, C=bj, z₀=−1/j, z₁=1/b. In each group i align the first mode with the signal vector. In this frozen basis the excess matrix and derivative are
    diag(t_i,0),   [[v_i,u_i],[u_i,0]]
with u_i≥0 by rephasing. At a vanishing vector both matrices vanish. For a rotation the two excesses and derivatives are
    t_i(1±c_i)/2,   v_i(1±c_i)/2 ± u_i s_i,    c_i²+s_i²≤1.
These are the real components of a projective qubit axis. At fixed c's the CC2055A information is convex in both s's since the masses are fixed and the derivatives affine. A maximum occurs at both endpoints, hence real rotations suffice. The maximum of CC2055A over two unit circles is the exact fixed-basis information. Randomizing settings with labels cannot improve this maximum.

## LB2056B · PROVED · A stricter upper experiment
Average away coherences between different total occupations in each pair. Local count laws are unchanged. Denote the resulting density by ρ. With respect to the thermal product mass B, a configuration with bright bits x₁,x₂ has weight D=1+Σ t_i z_{x_i}, independent of dark bits. Its diagonal score is Σ v_i z_{x_i}/D. In a single-occupation sector of pair i, fixing the other bright bit k, the score off-diagonal is
    h_i(k)=u_i/(C D_i(k)),   D_i(k)=1+t_i(z₀+z₁)/2+t_other z_k.
Indeed the unaveraged state is the thermal density times I+(dΓ(ww*)−b‖w‖²I)/C by rotating to one bright mode. Averaging deletes cross-group bilinears and the same holds for the derivative. The symmetric logarithmic derivative equation gives the entry above by dividing the derivative by the mean of the two masses. The unrestricted information after averaging is therefore
    Q = I_bright + Σ_i (2u_i²/C)(j/D_i(0)+b/D_i(1)),
where I_bright is the Fisher information of the two bright bits. A spectral measurement of the score attains Q in the unrestricted experiment. Such a measurement need not be passive.

## LB2056C · PROVED · Incompatibility of the two local bases
For full rank, the exact deficit from Q is the minimum squared distance of the score to reports diagonal in the two chosen local bases, in norm Tr(ρH²), by GS2029B. Equality requires one product basis diagonalizing the score simultaneously on every local-number block, including the same axis across all occurrences of each single sector.
In the block with one particle per pair, take Pauli Z positive on bright. The coefficient matrix J of products of nonidentity Pauli matrices has XZ entry (h₁(1)−h₁(0))/2, ZX entry (h₂(1)−h₂(0))/2 and only one other possible entry ZZ. If both u_i are positive then both t_i are positive and the XZ and ZX entries are nonzero. Thus J has rank two. A product-diagonal report has rank at most one in these coefficients. More quantitatively the deficit is at least
    4 C² (1−(t₁+t₂)/j) σ₂(J)².
Indeed the smallest density eigenvalue on the block is at least C² times the parenthesis. Pauli products have squared Hilbert–Schmidt norm four. Every rank-one fit kills a unit vector in the two leading right singular directions, leaving residual norm at least σ₂. This obstruction persists when the local axes are optimized for the true phase.

## LB2056D · PROVED · Symmetric optimum
Suppose t₁=t₂=t>0, v₁=v₂=0, u₁=u₂=u>0. Put s=(z₀+z₁)/2, D_k=1+t(s+z_k), M=(D₀+D₁)/2. The exact local optimum is
    F = 4u²/C (j²/D₀ + b²/D₁ + 2C/M).
To see optimality, if just one pair has one particle, its two opposite outcomes give the balanced information contribution times (1−c_i²)/(1−(t c_i/(2C D_k))²), at most one by positive masses. Here k is the common bit of the empty or full other pair. If both are single, sum over independent uniform signs ε_i. Up to a common factor the contribution is the mean of
    (ε₁s₁+ε₂s₂)² / (1+p(ε₁c₁+ε₂c₂)),   p=t/(2CM).
Opposite signs taken together replace the denominator by 1−p²(ε₁c₁+ε₂c₂)². Since 2p<1 by positivity at both dark, this is ≥1−(c₁²+c₂²)/2. The mean numerator is 2−c₁²−c₂². Thus the value is at most two, achieved at c₁=c₂=0. If both |c_i|=1 the numerator vanishes. Empty/full blocks without singles have zero derivative. Substitution gives F; the one-single terms force both axes balanced, up to output labels and irrelevant phases. In particular
    Q−F = 4u²(D₁−D₀)²/(D₀D₁(D₀+D₁)).
When u=0 this gap disappears.

## LB2056E · PROVED · Continuous electronic realization and countertest
Use the actual compact-band PR2035A packet, delays 0,1 and clocks 0,1. Split equally into four arms, a copy of both delays in each clock group. Before local rotations the two vectors are (W₀,W₁)/2 and its swap. Thus t=.9(A+C_packet)/2 is constant, with A,C_packet,S from IR2032H. The off-diagonal tangent u is |det(W,W')|/4. Each W is a common √g times a real linear combination of 1 and exp(iθ). The derivative of the common factor drops out and the absolute determinant equals the absolute sine coefficient of Im(conj(W₀)W₁), before gain, times g. PR2035A therefore gives u=.9S/(4l), l=1−k(1−cos θ). This realizes D throughout the phase interval with full local rank.
Before number averaging the joint tangent magnitude is 2u because the two groups are identical after the swap. CC2055B gives the ideal coherent value
    W = 16u²/(2C+2t(1−2b)).
It exceeds F by a factor near 1.346 at the same captured input. However a direct receiver routing both copies to one common clock with endpoint delays and equal splitting into just two arms has column (W₀,W₁)/√2. It has the identical bright norm and tangent and can attain W by a locally chosen direct basis. The comparison is pointwise along one nuisance path, without pricing a coherent rotation or learning its axis. It establishes no optimized device advantage or finite-budget risk ratio.

## LB2056F · PROVED · A multi-clock class with the matched risk guarantee
For each group of a common clock H let R_H be its complex row matrix in endpoint coordinates mapping the two packet coefficients to all its ports. Write w_H(d) for the real coordinate column at delay d (PD2024B). Define its cost as the minimum mass of a nonnegative measure μ with
    R_H* R_H ≤ ∫ w_H(d) w_H(d)ᵀ dμ.
A bounded minimizing sequence attains the limit by compactness of the convex hull of the continuous two-by-two generators including zero. This is precisely the input probability needed by a separate subnetwork: divide by the mass to normalize the splitter and use rows scaled by the inverse square root of mass. The Gram inequality defines a contraction on the two generated vectors, well-defined even for singular Gram matrices. Extend by zero and complete its rows using background-only arms as in SF2026B. The converse follows by row contraction.
If the costs sum to at most one, choose one group per shot with its cost as probability, use that normalized network, and fill every other port with independent background. Allocate leftover probability to background alone. By CC2055A the entire law is identical for every phase and gain. Revealing the label on the constant-b path upper bounds information by a convex combination of synchronized envelopes. Thus MB2053C,G and both matched risk comparisons extend to these networks regardless of group ranks or clock positions. This includes arbitrary separate banks fed by an initial splitter, even on monitor redeployment slots. The physical input is coherent; it is the count distribution that admits this mixture.

## LB2056G · NO-GO · Shared arms can defeat the budget test
With common endpoint delays and equal splitting, recombine with quadrature rows and assign opposite clocks. Each of the resulting local endpoint rows has entries of modulus 1/2 in quadrature. For a vector with entries of unit modulus in matching conjugate phases its row product has modulus one, while the squared product with any real coordinate column is α²+β²≤1. Testing the Gram inequality on that vector forces mass at least one for each group. The endpoint probability measure with equal atoms attains one for each by Cauchy–Schwarz. The sum is two despite a single physical input. Necessity in F concerns the separate-bank implementation, not all simulations or a physical exclusion. General shared-arm four-clock risk remains open.

## LB2056H · NUMERICAL · Rational replay
[Code](checks/control.py), [output](experiments/control.txt). Enumerate all 16 outcomes for rational axes and enclose l² times F,Q,W at b=.054 using the outward IR2032H endpoints. Denominators increase with t, and the three values scale with u². The lower ratio W/F exceeds 1.346039 and the upper is below 1.346639. Q/F lies between 1.009508 and 1.009954. Coarse values are checks, not the optimization proof. Independent priority remains open.
