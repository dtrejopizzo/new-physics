# A shared readout with bounded central Fisher loss
## Record check
[Design](DESIGN.md), [screen](bibliography/), [collective baseline](../phase-2105-collective-scores/LAW.md), [lower bounds](../phase-2137-responsive-curvature/LAW.md). Four commuting sample controls instead of a single coordinate were chosen during analysis to remove unknown-input bias. Independent priority open.

## OR2138A · CONDITIONAL · Claim
Use RC2137A, a fixed known bath and capture, any prescribed orthonormal directions v,w and any balanced n. A single POVM independent of s has summed directional Fisher deficit

    E ≤ C(1+n |s|²),    |s|≤.057,

with an absolute finite C for these designs. Thus the optimal pointwise loss for a transverse pair has order 1+n |s|² by RC2137D–E. At the center this holds for every pair. For a fixed pair the lower comparison applies along its normal. This is an order statement, with very large constants. The device requires coherent storage and unrestricted collective observables.

## OR2138B · PROVED · A coordinate for back action
At a site with loader O put A=L(Ov), B=L(Ow), using central symmetric scores. Each unit-direction score has operator norm ≤1. Indeed ±D≤σ and the inverse Jordan map is positive by the integral of 2 exp(−uσ) X exp(−uσ) over positive u, sending σ to I. Write U(p)=exp(−ipA). Consider the four expectations in the rotated state U(p)σ_{Os}U(p)* averaged over loaders, of

    L(O e_j) for j=1,2,3,     C_O=L(e_z × Ov).

Call the map f(s,p). At zero the upper left derivative is aI by balance. The p column there vanishes in the first three rows by cancellation of averaged commutators. The last row has zero s derivatives since averaging Oᵀ J [e_z]× O gives a scalar matrix of trace zero (J is the local symmetric score Gram). The last p derivative has magnitude 2|h|/3 where h=tr σ[L_x,L_y]/i. Indeed the local commutator mean vector is along z by occupancy parity and Ov×(e_z×Ov) has average 2e_z/3. These identities require proper rotations.

On |s|≤d, |p|≤d, d=.0001, the Jacobian differs from its central value in operator norm by ≤4(4d+2d). Each s derivative changes by ≤2d since the tangent has trace norm at most one by domination. Each p derivative changes by ≤4d+2d by two commutations and affinity. By F below the least central singular value exceeds 1/150. Integrating the perturbation along segments therefore gives inverse Lipschitz constant 300. A stationary orbit would invalidate this step.

## OR2138C · PROVED · Coherent split control
For n≥384 split whole 24-site cycles into halves differing by at most one cycle. Inside each half allocate cycles as evenly as possible among four controls. Each group has at least n/16 sites (for k≥16 cycles, floor(k/8)≥k/16). Use group averages of the four observables above, which commute by disjoint support. On their joint spectrum choose a nearest f(s',p') in the compact domain, with deterministic tie breaking. Keep only q=p'. In the rotated product at true (s,p) in that domain,

    E |q−p|² ≤ K/n,     E |q−p|⁴ ≤ H/n²,
    K=600²·64,          H=600⁴·16·19·16².

Indeed distance from the true image is at most twice the vector sampling error. Independent bounded summands have centered variance ≤1 and fourth moment ≤16, giving fourth moment ≤19/m² for a group mean of size m by expansion. Use the squared sum inequality for four coordinates. These probabilities describe spectral weights. No preliminary measurement is made.

For each half h use q from the opposite half to form the controlled observable

    Y_h = Σ_q Π_other(q) ⊗ Σ_{i in h} U_i(q) B_i U_i(q)*.

Measure Y=Y_left+Y_right spectrally as one observable. The summands need not commute. Measuring the controls beforehand would change the experiment.

## OR2138D · PROVED · Error after rotation
Write B_total for the sum, and U_total for the product. In the rotated state, compare Y to U_total(p) B_total U_total(p)* in root mean square. For one half condition on its opposite control. With Δ=q−p the local difference pulled back has norm ≤2|Δ|. Its summed variance is ≤4n Δ². Its mean has magnitude ≤2n(t |Δ|+Δ²), t=|s|. Indeed the linear term in Δ cancels at the center on each complete cycle, the change in state has trace norm ≤t per site, and the second derivative norm is ≤4. Consequently the half squared error is ≤4K+8Knt²+8H after averaging. Triangle inequality in state norm bounds the full squared error by four times this expression, without joint conditioning on incompatible controls.

## OR2138E · PROVED · From the instrument to information
Prepare a pointer in momentum space with normalized wave function d^(−1/2) cos(πp/(2d)) on [−d,d], zero elsewhere. It belongs to H¹ on the line, the domain of position i∂_p. Couple by multiplication by U_total(p) and read pointer position and Y jointly. Position pulled back is initial position plus total A on H¹ by differentiation. The squared error against total A is π²/(4d²). The other squared error against total B is bounded by D above integrated against pointer momentum density. No simultaneous position and momentum readout is needed.

For the Fisher comparison subtract each true central-score sum expectation from its corresponding readout as a pointwise test function only. Each centered central sum differs from the corresponding true symmetric score by squared state norm ≤n(1+d)t²/(1−d)². Indeed RC2137B bounds the one-site score change in central norm by t/(1−t), state comparison costs 1+t, centering reduces norm and independence adds variances. Classical Fisher loss is the least squared score approximation error by real output functions in the measurement dilation: the cross term with the score is the derivative of the output law tested against the frozen function by the symmetric score equation, so completing the square gives the identity. Square-integrable functions follow by truncation. Twice the sum of instrument and score-change squared errors therefore suffices. For n<384 take a trivial readout. For t>d retain the same device and use E≤2n/(1−.057)≤3nt²/d² by inverse ordering. This proves A uniformly. The small chart supplies the substantive scaling as t tends to zero.

## OR2138F · NUMERICAL · Checks
[Exact arithmetic](checks/control.py), [output](experiments/control.txt). The SS2136G central solve and identical root mesh give score errors below 10⁻⁹⁹ in Hilbert–Schmidt norm, so telescoping the two products defining h costs below 10⁻⁶⁵. Both settings have |h|>.010 and a>.15. The replay checks the Jacobian perturbation allowance. No large-block diagonalization is claimed.

## OR2138G · OPEN · Next decision
This pair result gives bounded absolute central loss, hence vanishing relative loss, and order √n loss at transverse displacement n^(−1/4) for sufficiently large n. It leaves the leading constant, all three directions on one record, nuisance calibration and useful finite budgets unresolved. Test whether two successive pointer rotations admit a common inverse chart without a nonzero mean first-order error in the third score.
