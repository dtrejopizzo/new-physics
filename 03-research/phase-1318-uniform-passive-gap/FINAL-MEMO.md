# CLOSED · Uniform separation under passive single-copy processing

## Record check

[Coverage](bibliography/). AO1317D allowed the gap to vanish with depth. We use linear constraints on the full effect tree and a smooth test on its normalized effects. All results DERIVED. Priority OPEN.

## UG1318A · PROVED · Geometry and tree costs

Fix n=2L≥6 orbitals, D=binom(n,L), 0<r<1 and the SI1300A family. Work in the real affine space of trace-one Hermitian matrices on the L-sector with Hilbert–Schmidt norm. Write E(H)=ΛᴸH/tr ΛᴸH for positive definite one-body H, and G for the compact closure of this image. Let O=I/D. For a unit vector v let P=vv*. Denote by K the compact union of segments

E(I+tP),   −1≤t≤∞,   |v_i|²=1/n,

including the normalized limits. Indeed Λᴸ(I+tP)=I+t n_v where n_v counts v. All members have rank at least D/2.

In any AO1317A tree normalize each nonzero input effect by its trace. With the maximally mixed input these points form a bounded martingale from O to pure Slater leaves. Each parent-child segment lies in G. More precisely it is a limit of segments traced by a rank-one update H+s uu*. To see this, on the active space of AO1317A a mode count pulled back before T has occupied effect aI+b n_z: the counted orbital has squared fixed-occupied component a and squared active component b, with normalized active direction z. Terms changing spectator occupations vanish in compression. The empty outcome is its complement. Sandwiching by Λ^b_active T (the exterior power at the active particle number) therefore yields a pencil of exterior powers of T* T plus a multiple of T*zz*T by multilinearity, up to scalars. Endpoint projectors follow by limits. To restore forced occupied and empty input orbitals append scalar blocks M I and M⁻¹ I to the active one-body matrix and take M→∞, first keeping active matrices positive definite. Only the required sector survives after normalization. Thus both ends are simultaneous limits of a common rank-one pencil. Normalization traces its straight segment. Ignore constant edges.

Let R be the finite real list of linear expectation residuals

- n_i−I/2 for each site,
- real and imaginary parts of (n_i−n_l) a_k† a_j for four distinct indices.

Every balanced matching leaf has R=0. Indeed each site is half occupied and the exchange correction to the product of one-body expectations is zero since site i cannot be paired to both j and k. This follows directly by expanding the two-row Slater minor. Also R(O)=0.

Suppose a sequence of finite trees and phase points approaches Fisher fraction c=2^(1−L). Complete the refinements as in AO1317A. The AR1302A slack per trace weight is continuous and nonnegative on the compact product of Slater leaves and phase torus (denominator ≥1−r). All its zeros have R=0 by PA1316A. Thus E_prob ‖R(leaf)‖²→0 by compactness, splitting off the set with residual at least any fixed ε. For martingale increments Δ we obtain

Σ E_prob ‖R(Δ)‖²→0,     Σ E_prob ‖Δ‖²≤1.

Here R acts linearly including the trace term. These identities follow by orthogonality of differences. Also the maximum residual over a path tends to zero in probability by stopping at first crossing and conditional Jensen. Neither estimate depends on depth.

## UG1318B · PROVED · Local isolation along K

For distinct i,l,j,k put

Q(H) = H_jk(H_ii−H_ll) − H_ji H_ik + H_jl H_lk

with all index choices understood. The unnormalized second residual on Λᴸ(I+X) has no terms of degree zero or one, and its quadratic term is binom(n−4,L−2) Q(X), up to complex conjugation by index convention. Indeed sum minors with common occupied spectator i versus l, the same L−2 other indices outside the four, and the hopping row j and column k placed first. Their linear terms cancel and only the two-row terms involving the changed spectator survive. All these polynomials are affine along any rank-one update by the determinant lemma or multilinearity.

For flat P gauge v to constant entries. The kernel of the mixed term Q(P+Y)−Q(P)−Q(Y) on Hermitian Y consists of matrices

Y_ij = a_i + conjugate(a_j) + d δ_ij

with real d. Indeed the equations read Y_ii−Y_ll=Y_ji−Y_jl+Y_ik−Y_lk. For fixed i,l the column difference on all other rows is constant by varying j at fixed k and then k. These constants add on triples using a fourth row. Subtract the resulting column potentials and use Hermiticity to obtain the off-diagonal form (absorbing a real constant); the displayed equations fix the diagonal up to d. In particular Yv=0 and tr Y=0 force Y=0 by compression to v⊥.

We claim that near every point of K except O, any E in G with R(E)=0 belongs to K. The same conclusion holds for sequences approaching O whose one-body deviations, normalized in norm, approach a nonzero multiple of a flat P−I/n. Here and below choose the one-body scale freely.

To justify the parametrization, take first positive definite representatives converging in normalized exterior power to a point of K. Diagonalize and pass to convergent eigenframes. For a full-rank limit all one-body eigenvalue ratios converge by taking ratios of L-subset weights differing by one index. This also proves uniqueness up to scale by diagonalizing the logarithm of the exterior power: the additive lift of a Hermitian matrix is injective since all L-subset sums determine the entries in an eigenbasis. At the occupied endpoint, the limiting one-body occupations of the normalized exterior state are one on v and (L−1)/(n−1) on its complement. Hence an eigenvector converges to v up to phase and all subset weights containing it converge to the same positive number. Ratios give equality in the limit of all remaining eigenvalues after scaling their mean to one, while the distinguished eigenvalue diverges. At the empty endpoint the analogous weights avoiding v are equal and the distinguished eigenvalue tends to zero. These arguments also give the local parametrization for closure points by taking limits: in a sufficiently small neighborhood the nondistinguished ratios are uniformly bounded above and below by the positive subset weights used in these comparisons. Thus write

H=I+tP+Y,   Yv=0,   tr Y=0,

using the distinguished eigenvector, with Y→0, P approaching a flat projector, and t tending to a nonzero value or infinity. At infinity divide exterior polynomials by t before taking the limit. In the directional assertion at O select the isolated eigenvalue of the leading deviation, so t→0 and ‖Y‖=o(|t|).

The unnormalized hopping residual vanishes identically at I+tP for any P. Its expansion is the mixed term above times t binom(n−4,L−2), plus O((1+|t|)‖Y‖²), by affinity in t. If Y≠0 along a subsequence, divide by t‖Y‖ and take limits. The normalized Y would be a unit vector in the trivial kernel just proved. Consequently Y=0 eventually. The site occupations now force flatness because the two eigenspaces have distinct occupations whenever t≠0. This proves both isolation assertions.

## UG1318C · PROVED · Escape from the identity is impossible at vanishing residual cost

Form the compact set of pairs (E,d) obtained by closing all points on the pencil segments of A together with the unit direction of their segment, either sign. Keep pairs satisfying R(E)=R(d)=0 and call their projection onto points Z. We show K is relatively open in Z in the sense that Z has no points outside K sufficiently close to K. Away from O this follows from B.

Near O positive representatives scaled to trace n give smooth coordinates H=I+X, tr X=0. Indeed the differential at zero is the additive lift divided by D on trace-zero matrices, injective by the subset argument, and the eigenvalue ratios exclude distant preimages. The local inverse on the image follows by projecting onto independent coordinates and applying the inverse function theorem. Pencil directions in these coordinates are proportional to P−H/n for some unit rank-one projector P, by normalizing the trace of a rank-one update. This remains true on taking limits by compactness and injectivity of the differential.

Suppose E→O in Z outside K. Pass to limits X/‖X‖→B and P→P₀. Site residuals give B_ii=0 and P₀ flat: the derivative of each site mean at I on a traceless matrix is a positive multiple of its corresponding diagonal by uniform subset sampling (the multiplier is L(n−L)/(n(n−1))). By B's minor expansion R(E)=0 gives Q(B)=0. The zero directional residual differentiated in the pencil direction and divided by ‖X‖ gives the mixed Q term of B and P₀ equal to zero. Normalization contributes nothing at zero residual, and the identity part of the direction has zero mixed term.

In the constant gauge for P₀, B therefore has off-diagonal entries u+i(b_j−b_k) in row j and column k with real u and real b, by the kernel formula and zero diagonal. Now Q(B)=0 requires (b_j−b_i)(b_i−b_k) independent of spectator i outside j,k. If b_i≠b_l then b_j+b_k=b_i+b_l for every pair outside i,l. All outside values equal their midpoint. Applying the same rule to i and one midpoint forces l to equal the midpoint, impossible. Thus B is a nonzero multiple of P₀−I/n. The directional assertion of B excludes precisely this sequence.

Finally choose a smooth real function f on the affine space that is zero near K and one outside a slightly larger neighborhood, with compact Hessian support disjoint from Z and all pure leaves. Such nested neighborhoods exist by the proved separation and the rank bound. For instance convolve the indicator of a small distance neighborhood of K with a smooth unit-mass bump of much smaller radius and subtract from one. By compactness there is ε>0 such that whenever a nonconstant segment meets the Hessian support, at the meeting point either ‖R(E)‖≥ε or ‖R(d)‖≥ε.

Taylor expand f over each martingale step. Linear terms have zero total expectation. Remainders are bounded by a fixed constant times ‖Δ‖² and vanish unless the segment meets the Hessian support. Steps with ‖R(d)‖≥ε cost in total at most ε⁻² Σ E_prob ‖R(Δ)‖² in expected squared lengths. Every other contributing step has an endpoint with residual at least ε by convexity. The first crossing step costs at most four times the crossing probability. After that stopping time the expected sum of squared lengths conditional on the stopping node is at most one by martingale orthogonality. Both contributions vanish by A. Hence the expected total change tends to zero, contradicting f(leaf)−f(O)=1.

## UG1318D · NO-GO · Uniform single-copy theorem

For each fixed L≥3 and 0<r<1 there exists ε(L,r)>0 such that every finite AO1317A protocol, independently of depth, auxiliary Slater count and recycling, satisfies

tr F ≤ r² [2^(1−L) − ε(L,r)]

at every phase point. Otherwise a sequence contradicts C. For randomized protocols reveal the seed and average. The same bound adds over copies linked only by classical history by conditional score orthogonality. Thus arbitrarily large finite budgets cannot approach the abstract Slater trace ceiling. No explicit numerical value of ε follows from this compactness proof. It is not a bound on coherent multi-copy circuits. A claim about convergence of POVMs would additionally need the relevant continuity argument.

## OPEN

Quantify the separation or determine whether a two-mode coherent link bypasses it. Neither the continuum hardware gate nor priority is settled by this result.
