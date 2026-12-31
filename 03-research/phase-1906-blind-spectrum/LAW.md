# Two lowest blind eigenvalues and their eigenvectors
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CP1905B](../phase-1905-coherent-pairing/LAW.md), [CP1904B](../phase-1904-correlated-pairing/LAW.md). Reopen 1905-2 with no ordering. All claims concern a single shared passive record including the setting.

## BS1906A · PROVED · Universal upper bound within the disk model
Keep the logical center pI/2 on 12,34 with off-diagonal c(θ₁−iθ₂)/2, p≥c>0. Allow any positive blind block B on the cross space (13,14,23,24), with p+Tr B≤1. Remaining mass lies in other charge sectors independent of θ. No coupling between blocks. Write b₁≤…≤b₄ for eigenvalues of 2B. For either center Fisher trace or worst angular entropy to center use f as in CP1905B. Then the value is at most

    [f(p+b₁)+f(p+b₂)]/2.

Indeed for a refined weighted wedge write X for its 2 by 2 matrix of cross amplitudes and z for the modulus of the product of logical amplitudes. Decomposability gives z=|det X|≤‖X‖²_F/2 by the singular values. Half the squared projection R onto one lowest unit eigenvector sums to 1/2 by completeness. Hence μ≥pz+b₁R+b₂(‖X‖²_F/2−R)≥(p+b₁)y+(p+b₂)(z−y) for y=min(R,z). The decreasing convex chord argument of CP1905B applies since Σz≤1. This includes passive vacuum ports and recorded randomization.

## BS1906B · PROVED · Sharpness under spin flip
Identify the cross space with two qubits in rail order. Let J conjugate coefficients and send 13↔24 and 14↔−23 (both reverse maps carry the same respective signs). Assume JB=BJ. Then the bound is attained by one network with a uniformly randomized logical axis for both objectives at every radius.

Use the normalized rows of

    + + + +
    + + − −
    + − + −
    + − − +

as detection orbitals. Of the six wedges, row pairs 12 and 34 have z=0. Pairs 13 and 24 have z=1/4 and cross component proportional to 14−23. Pairs 14 and 23 have z=1/4 and cross component proportional to 13−24. Each informative component has squared norm 1/2. These two cross lines have orthonormal J-fixed representatives (multiply the second vector by i).

To align them, the fixed real space of the antiunitary involution J has real dimension four since every vector splits into fixed real and imaginary parts via (x+Jx)/2 and (x−Jx)/(2i). B restricts to a real symmetric operator there. Its first two orthonormal real eigenvectors can be reached by an orientation-preserving rotation, choosing the remaining basis signs freely. Every such rotation comes from separate SU(2) changes on rails (1,2) and (3,4). Indeed J is the tensor action of the real antisymmetric two-dimensional unit matrix with entries 12=1, 21=−1 on each factor followed by conjugation. SU(2) preserves this action by the determinant identity. The connected product acts by real rotations and its derivative H⊗I+I⊗K has trivial kernel by partial traces since H,K are traceless. Thus its dimension-six derivative is onto the six-dimensional rotation algebra. The image contains a neighborhood of identity and equals SO(4) by connectedness (plane rotations generate it). Both logical wedges are fixed by determinant one.

Finally a common phase on the first two rails rotates the logical relative phase twice as fast and preserves all cross lines. Each informative pair now has μ=(p+b_j)/4 and slope length c/4 for its assigned j. Uniform phase averaging gives the bound independently of input angle. For CP1905 the sorted costs come from u−a,u+a,v,v after rephasing g. At ξ=0 the diagonal law remains positive for |γ|=.01 by the same dot bound. With u=v and a>0 the optimum replaces f(p+u+a) by f(p+u), strictly beating the two-splitter extrapolation. No smallness assumption on a beyond positivity enters this comparison.

## BS1906C · PROVED · Isospectral obstruction
Take 2B with spectrum (0,0,b,b), 0<b≤1−p. A J-real eigenbasis attains f(p). Instead put the kernel on 13,14 and the positive part on 23,24. Write h,q for the squared norms of the first and second rows of X. Then z≤√(hq), Σh=2 and μ≥pz+bq/2. On outcomes with q<z/8 one has z≤h/8, so their total z is at most 1/4. On the rest with z>0 the effective mass is at least p+b/16. Thus the value is at most

    f(p)/4 + 3 f(p+b/16)/4 < f(p).

This uniform gap survives arbitrarily many vacuum ports. Both experiments convert into each other by replacing the blind block while retaining the logical block. The unrestricted comparison therefore misses a passive deficit even at identical blind spectrum. This example allows a different one-body density and does not establish a gap under fixed marginal constraints.

## BS1906D · NUMERICAL · Control
[Exact minors and Fisher ratios](checks/control.py), [output](experiments/control.txt). Algebraic coefficients only. No implementation or priority claim.

## BS1906E · PROVED · Post-design marginal challenge
Reopen 1906-3 after inspecting the obstruction. In the cross sector alone J reality is equivalent to both one-body rail blocks being scalar. Indeed the blocks are the two partial traces of B by single occupancy in each half (inter-half transfers leave the sector). Expand B in tensor products of identity and the three Pauli matrices with real coefficients by Hermiticity and trace orthogonality. Direct conjugation by the single-site spin flip negates each Pauli matrix. Thus exactly the one-factor Pauli terms must vanish, precisely the scalar marginal requirement. With scalar contributions from all other sectors, a scalar total one-body matrix therefore suffices.

Even a total I/2 does not suffice without that control. Set p=1−2b with 0<b<1/2 and c≤p positive. In the obstructed example the one-body contribution from B is (0,b,b/2,b/2) in rail order. The required vector is (b,0,b/2,b/2). It is realized by word 1 and word 134 with weights b/2 each. For the J-real comparator choose kernel spanned by 13,24 and use word 1 and word 234 at the same weights. Its B contributes b/2 per rail and the extra words contribute b/2 per rail. All one-body off-diagonals vanish because the sole logical coherence changes two occupations in each direction. Adding p/2 per rail gives I/2 throughout. Even the full density spectra match at each θ since the extra words have identical weights. The strict gap in C persists. This uses abstract sector preparations, without a claim of realization by the dot channel.
