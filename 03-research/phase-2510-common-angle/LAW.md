# A second angular coordinate in the existing bypass
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PF2509](../phase-2509-phase-frontier/LAW.md), [JM2505C](../phase-2505-joint-monitor/LAW.md), [SP2492](../phase-2492-shared-phase/LAW.md). Replace separate A counting on one bypass rail only. The angular radius and sample size were chosen by rational comparison. An earlier 1.12 radian bound at 169 accepts gave a combined upper estimate above .05.

## CA2510A · CONDITIONAL · Target
Retain PF2509 including UP2508 assumptions, population margins on the modified monitors and trusted bypass rotations. In the Q=2 jitter convention let Z be the unit phase multiplying the charge-two transition on a rail, b=E Z and a=E Z² for charge four. This requires actual common gauge jitter per rail, identically distributed across independent rails. Define z=|b|², ψ=arg(b² conjugate(a)), Δ=φ₁−φ₂ and S=φ₁+φ₂. Estimate S modulo 2π, equivalent to the mean phase modulo π. This is not a global wavefunction phase.

## CA2510B · PROVED · Concurrent measurement
Keep the original cross-species quadratures on species 1 of rail one and species 2 of rail two, and the same-species parity monitor on rails three and four. Use only the selected B,C mode groups for each of these old flags. The requirement of one electron per splitter uses both selected rail labels because both B and C are needed and cannot come from one rail. Thus ideal accepted strings already exclude other labels on those rails. Removing unused-mode vetoes leaves both ideal marginals unchanged. The mask coupling still bounds conditional bias, and the power margins must apply to the revised flags.

On the unused species 2 of rail one and species 1 of rail two, mix each B orbital with one of the two C base orbitals on that rail. Pair the four remaining C orbitals (two per rail) with the four A orbitals of rail three. Count one per splitter on these eight balanced pairs, ignoring other outputs for this flag. Use the sign product, correcting the known wedge sign and choosing one splitter phase to measure the desired quadrature. All three statistics use disjoint mode lists within 64 ports. They need not be independent. In particular the new flag does not veto B,C on rail three.

## CA2510C · PROVED · Exact dilution
Write e for combined bypass survival, u=1−e, w=1/6. Without false reports the new acceptance is
    p=e^8 w³ (6+8u²+16u⁴).
Each base-complete slot is B or C with an arbitrary subset of two extra orbitals. A must fill the complementary extra positions. For an A preparation on rail three, every C slot generates two total losses across that slot and the paired A positions, independently of its subset. The polynomial is (1+4u²)². The other five preparations on rail three have no A, contributing five only when both C slots are complete. The remaining rail is traced out.

The sign product flips every input pair. Only full BB with full A versus full CC with vacuum can be coherent under this flip: the A marginal has off-diagonal support only between full and empty and the base flips require full B,C transitions. Thus the quadrature means on accepted trials form the vector
    2 z |a| exp(i(S+ψ))/(6+8u²+16u⁴).
This follows by multiplying the two C,B entries and the conjugate A,vacuum entry, adding the adjoint, and dividing by p. Known sign and quadrature conventions can be fixed by the splitter phases. In particular with positive visibility the ideal record determines S+ψ.

## CA2510D · PROVED · A bound without a matched pilot
The moment identity |a−b²|=|E(Z−b)²|≤1−z gives |a|≥2z−1 and |ψ|≤arcsin((1−z)/z) by the tangent to the disk about b². At certified z≥.975 the phase uncertainty is below .026 radians. The ideal mean vector length exceeds .308 at e≥.98. The aggregate false-mask rate D≤.0002 shifts each observed coordinate by at most 2D/p<.017 by PR2504C's conditioning argument.

Take the first 169 new accepts per quadrature in the two groups of 9000 bypass attempts and report the vector argument. Count shortages or zero vectors as failure. Outside the cone of half-angle 1.2 around the ideal vector, at least one of two unit inward normals has nonpositive projection. Each expected projection exceeds
    m=.308·.93−1.42·.017
since sin(1.2)>.93. By CT2500D's centered sign moment bound, the projection of independent coordinate averages has centered log moment generating function bounded by t²/(2·169) since squared coefficients sum to one. The two adverse tails total at most 2 exp(−169m²/2). Add twice the binomial probability of fewer than 169 successes at p_min−D with p_min=6·.98^8/216. This yields error below .008276 for circular radius 1.226 radians on S, or .613 on the mean modulo π. This is a coarse precision guarantee.

## CA2510E · PROVED · Joint accounting
Keep the original test and require the additional angular estimate to be defined. The previous alternative miss bound plus D's tail is below .047752, including an inaccurate S. The original phase calibration failure is already charged there. For a false joint report use the larger of the worst bad-monitor bound and the good-parameter signal lower tail at .0577, then add the original phase calibration tail and D's bound. To justify the maximum, first partition by fixed D, es and z as in TD2507E. When these are good, condition on the bypass table. If probe failure exceeds .0016 use its monitor pass bound, otherwise use the null signal tail when the null holds. Angle errors at good fixed parameters are charged unconditionally, never conditional on passing. The resulting bound is below .036927 for a false joint claim including the old Δ guarantee (cosine error at least .956 on accurate reports) and the S guarantee. The total remains 100000 attempts. Neither bound is a posterior confidence after selection.

## CA2510F · NO-GO · Exact common phase without further assumptions
Take a jitter law with real positive b and nonreal a. For example put weights 1/1000 at i, 2/1000 at exp(−iπ/6), and the remainder at one. The imaginary parts of b cancel, z>.975 and Im a≠0. Reflect the law by conjugation and shift both φ values by −arg a. The two C,B moments acquire phase −arg a and the A,vacuum moment acquires −2 arg a. These are one common gauge rotation of the whole state and disappear under the shared twirl. All downstream statistics agree, but S changes by −2 arg a. Thus the stated nuisance cannot generally be removed even by unlimited repetitions of these measurements. A phase-matched standard or an additional symmetry assumption would change this experiment.

## CA2510G · NUMERICAL · Controls
[Output](experiments/control.txt) uses exact rational tails and polynomial enumeration. A local interpreter lacked int.bit_count, so the check counts binary digits explicitly. Priority and device testing remain open.
The first enumeration omitted one of five non-A labels and failed its assertion. Counting vacuum and both species of each determinant restores the derived coefficients.
