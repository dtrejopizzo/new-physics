# A single distance law for the four decoder branches
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FC](../phase-2401-fixed-coupler/LAW.md), [LD](../phase-2399-local-decoder/LAW.md). The numerical length, width, strength cap and footprint comparison were chosen after design. All dimensions use CE units.

## GG2402A · CONDITIONAL · Common geometry
At each station place the four parallel decoder paths in transverse order A0,A1,R1,R0 at centers −a,0,D,D+b on a line, D,a,b positive. The footprint W=D+a+b is the outer center span. For actual three-dimensional separation r take one common scalar kernel
    f(r)=(D/r) exp(1−r/D).
Multiply by a single positive gain g, the common spatial mask m(x)m(y) of LD and the area-π envelope of FC. This specifies the effective screened interaction, not a derivation of screening from electrodes. At equal longitudinal positions the center table in bit order is
    g [f(W), f(D+a), f(D+b), f(D)].
Exchanging the two off-diagonal labels changes nothing below. Assume distinct guide sectors, no tunneling during the pair pulse, isolation between stations and identical local transverse coordinates under the programmable path rotations. The shared gain, temporal switch and single-guide operations are still controls.

## GG2402B · PROVED · Footprint extremum
Put Δ=f(D)+f(W)−f(D+a)−f(D+b). It equals the integral of f''(D+s+t) over [0,a]×[0,b] by two integrations. Since f''(r)=f(r)[(1/D+1/r)²+1/r²]>0, Δ is strictly positive. At fixed D,W it is maximal uniquely at a=b by strict convexity applied to the subtracted pair. The maximal value f(D)+f(W)−2f((W+D)/2) increases strictly from zero to one because its derivative is f'(W)−f'((W+D)/2)>0. Thus for gain adjustable up to G the minimum center span for an odd alternating phase is the unique solution of GΔ_max=1 if G>1, and no finite solution exists for G≤1. This uses the FC single-pulse local diagonal correction criterion, not a lower bound on arbitrary multi-pulse control. If finite widths constrain a,b further the balanced point must also be admissible.

## GG2402C · PROVED · One construction with transverse motion
Choose D=512 and a=b=2D. Then Δ=1+exp(−4)/5−2 exp(−2)/3 and g=1/Δ<1.10 since exp(2)>22/3. The four coefficients c_j follow from A; their mean square is below .31. The maximal center separation is 2560. Take each guide cross section to be an identical Dirichlet square with half-side 4/25, so each displacement has norm below 1/4. In each local coordinate include the nonnegative transverse Dirichlet Laplacian divided by 2K (K=700000). Its operator domain is H² intersect H¹₀ on the square. The free sum acts on the intersection of the lifted kinetic domains by strong commutation. All pair potentials are bounded since interparticle distance exceeds 511, so bounded time-dependent perturbation theory as in SC applies. For ground transverse inputs the additional incident energy per electron is π²/[K(8/25)²], below .00014. This is an example preparation, not a projection of the interacting motion. The estimates allow transverse excitation during the pulse. As in FC the preceding stages must deliver its longitudinal derivative and path contract; transverse coordinates there can be identical free spectators. No transport network to space the paths is derived here.

For branch center distance d, actual transverse distance t differs by at most 1/2. On the FC near region |x−y|≤18,
    |r−d| ≤ 1/2+324/(2·511),    |log(f(r)/f(d))| ≤ (1/512+1/511)|r−d|.
The second bound uses the derivative of log f. Thus relative error is below .0033 by exp(z)≤1/(1−z) for 0≤z<1. Globally r≥d−1/2 implies f(r)/f(d)≤1.0033 by monotonicity. Including the mask, absolute deviation from c_j is at most c_j everywhere and .0033 c_j on the near region. No distribution within a square has been assumed.

## GG2402D · PROVED · Continuum and score
Each branch potential before the temporal envelope is bounded by 1.10·1.0033<1.4 and its longitudinal derivative by 1.10·1.0033(3/8+1/512+1/511), below FC's allowance. The two-particle term remains compact in longitudinal coordinates, with longitudinal separation at most 36, not a three-dimensional range of 36. Each station uses integrated control norm at most (6+2·1.10·1.0033)π and the same ten time units. FC's forward and backward leakage estimates survive because transverse kinetic terms commute with the longitudinal masks and longitudinal differentiation. The cold observable is identity on unobserved transverse modes under mode-independent loss and complete collection. In FC2401D trace out transverse coordinates together with longitudinal motion; the branch propagators may act jointly on both. The reference comparison propagates freely in the squares, and the bound in C holds pointwise even on that continuation. Consequently the score error, including thermal admixture, is at most
    96π·.00046·.00089 + 32π²·.31(.0033²+2·.00046²) + 64·.000005 < .00157.
The thermal occupation promise is over ALL detected modes including transverse ones. It is not inferred from the square width.

## GG2402E · PROVED · Conditional outcome
At η=.85 this fits the FC allowance, hence the same conditional disk risk below .026 and respective local-test errors below .00016 at 99600 injections, with all FC/SC audit, timing, source and isolation assumptions. These conclusions are for a controlled guide model. Large transverse spacing relative to the packet length, rail rotations across that spacing, gain normalization and the total occupied thermal spectrum remain engineering obligations.

## GG2402F · NO-GO · Insufficient center span
At W=4D and G=1.10 the maximum scaled alternating phase in units of π is at most 1.10[1+exp(−3)/4−(4/5)exp(−3/2)]<1. Indeed exp(3)>16 and exp(3/2)<5 suffice. Every smaller footprint also fails the exact center criterion with this gain cap. This does not exclude approximate gates at a selected tolerance, different path orderings or changing the screening law.

## GG2402G · NUMERICAL · Scope
[Exact checks](checks/control.py) verify exponential enclosures and budget inequalities. No experimental or novelty claim.
