# Simultaneous protection and the upper spectral edge
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1944](../phase-1944-central-envelope/LAW.md), [1942](../phase-1942-infinite-refinement/LAW.md). Reopen 1944-3. Fix one nonzero effect X with support P. Full calibration means D(Ω)≤eI for 0<e<1, where D is a positive submeasure of a refinement F of total X. For each designated normal input ρ require ρ(D(Ω))≤eρ(X). This concerns the loss of click mass, not identification of the unknown state. Ignore inputs with zero click mass.

Normalize on the support as in 1943: F=√X G √X for a POVM G on P, and D=√X B √X for a positive submeasure B≤G. Write T=B(Ω) and φρ(T)=ρ(√X T √X)/ρ(X). The order interval correspondence preserves ultraweak countable sums by monotonicity. The target is φρ(T)≤e when √X T √X≤eI. For all normal inputs simultaneously it is exactly T≤eP by normal separation and the order isomorphism.

## SP1945A · PROVED · Finite family criterion in finite dimension
Work on the support of dimension d. For finitely many inputs with normalized densities φ_i, simultaneous protection at one interior budget is equivalent to the following condition, which also gives one refinement for every budget. Let H be the eigenprojection of X at one. There exist density matrices σ_i supported on H and a convex combination

    I/d = Σ_j w_j |v_j⟩⟨v_j|,   ⟨v_j,(φ_i−σ_i)v_j⟩=0 for every i,j

with unit vectors v_j and at most d² terms. Assume at least one positive click mass. If ‖X‖<1 proportional thinning already fails.

Sufficiency: use normalized effects d w_j |v_j⟩⟨v_j|. Every deleted portion is a fraction of its ray, so φ_i(T)=σ_i(T)≤e by testing the attack on H.

Necessity: refine an arbitrary G to rays. Relative to Tr G its matrix density is positive trace one almost everywhere by the entrywise Radon–Nikodym theorem and a countable dense vector test. Split its square root into columns, using each column outer product as a refined density and recording the column index. Every attack pushes forward to a dominated attack on the original labels. Thus the refined record inherits protection. Denote it by G again.

For a bounded real function f put A=∫f dG. Then φ_i(A)≤max_{σ supported on H} σ(A). Otherwise choose s strictly between the two values and thin by e+t(f−s) for sufficiently small positive t. These fractions are in [0,1]. The total after conjugation is eX+t√X(A−sI)√X≤eI: the perturbation is strictly negative on H and the complement has a strict spectral gap. Explicitly in the slack matrix the complementary block remains ≥ half its original positive lower bound while the top block is ≥t times a positive constant and the off-diagonal correction in its Schur complement is O(t²) bounded by twice the squared perturbation norm times t² divided by that original gap. If H=I the compression inequality is immediate. This attack contradicts protection.

The compact convex set of all top-state output laws in the topology of bounded measurable tests thus contains the φ_i law by separation (a finite linear combination of tests is another test). Choose σ_i accordingly. Equality of laws forces the displayed quadratic equalities on almost every ray simultaneously. Their common zero set on the unit sphere is compact. The normalized trace law has barycenter I/d on its ray projectors, so Carathéodory in the trace-one affine hyperplane gives at most d² terms.

## SP1945B · PROVED · Two always, three sometimes impossible
If ‖X‖=1, choose the same top pure state for two inputs. Any two traceless Hermitian matrices have a common zero-diagonal orthonormal basis. Indeed the pairs of expectations on pure states form a convex set: for any two vectors restrict to their span. In dimension two the image of the Bloch sphere under an affine map to the plane equals the image of the ball because the linear part has a kernel. The one-dimensional case is trivial. The average over a basis is zero, hence a zero vector of expectations exists. Compress to its orthogonal complement and induct using zero trace. Apply A with equal basis weights.

For X=diag(1,1/2) take three normalized post-click states with Bloch vectors +x,+y,−z. They are realized by normalizing X^(−1/2) φ_i X^(−1/2). The only top state is +z. The differences x−z,y−z,−2z span three-space, so a common pure ray would have zero Bloch vector, impossible. This excludes arbitrary measurable records even at one fixed interior budget. It does not lower-bound the error of an approximate design here.

## SP1945C · PROVED · Universal obstruction in separable B(H)
One refinement protects every normal input iff X is a projection or every spectral tail above 1−δ (0<δ<1) has infinite rank. For a projection use its single click. For the negative direction suppose some tail is finite and X is not a projection. Norm below one fails directly; otherwise H has finite positive rank and the complementary spectrum is bounded away from one. Work on P. For any normalized submeasure with total T, protection implies

    ‖T‖ ≤ ‖HTH‖.

Indeed mix that submeasure with G to form (e−ts)G+tB for small t>0 and s strictly between the two norms if the inequality fails. It is dominated by G, satisfies the conjugated budget by the same block estimate as A and violates T_new≤eP. For rank-one nonzero T this forces its ray into H.

In particular G(A)≤μ(A)P with finite μ(A)=Tr H G(A) H, by applying the norm test to restrictions. Thus G has a weak density 0≤L(y)≤P: take scalar densities on a countable rational dense linear set and extend the bounded forms outside one null set. For each basis vector v the field L(y)^(1/2)|v⟩⟨v|L(y)^(1/2) is measurable by polynomial approximation and separability, and defines a dominated submeasure. Its density satisfies the same norm test pointwise. To see this, the rank-one density is strongly measurable in operator norm as the outer product of a measurable vector in a separable space. Approximate by countably many norm balls of radius 1/k. On every positive-measure preimage the average satisfies the test by restriction, and differs from the density there by at most 2/k. Intersect the full-measure sets over k. Hence every column of √L lies in H almost everywhere, contradicting ∫L=P≠H.

Independently, a countable label alphabet cannot protect all inputs for any nonprojection, even without a gap and at a single fixed interior budget. Indeed if a normalized atom E is not supported on H, select a rank-one T≤E on a ray outside H by taking a column of √E. Use B supported at that atom with total T and the same mixture as above. To check the conjugated budget without a gap put K=√X T √X and choose ‖HTH‖<s<‖T‖. If (e−ts)X+tK failed the bound along t→0, unit vectors v_t violating it would have ⟨X⟩ tending to one and ⟨K⟩>s⟨X⟩. For each fixed spectral tail the norm outside it tends to zero. Therefore limsup ⟨K⟩ is at most the norm of K compressed to that tail. Shrinking the tails gives ‖HKH‖=‖HTH‖ by compactness of K, a contradiction. Thus all atoms must be supported on H, impossible since they sum to P. This extends the compact obstruction of 1942 for the all-input task.

## SP1945D · PROVED · Diffuse construction and infinite copies
Assume every tail has infinite rank in separable B(H). Choose mutually orthogonal unit vectors h_j in the tails above 1−2⁻ʲ, j≥1. Map them isometrically to the positive Fourier modes on the unit circle with normalized Haar measure, and map an orthonormal basis of the remaining support into distinct nonpositive modes. Call this isometry V. Put G(A)=V*1_A V. By the domination argument of 1942 A every dominated submeasure has total T=V*fV with 0≤f≤1: indicator multiples of the first positive mode already span densely. For any unit trigonometric polynomial u shift it by a large positive frequency N. Its preimage v_N under V has ‖(I−√X)v_N‖→0 by the finite sum and the spectral bounds. Then

    ⟨v_N,Tv_N⟩=∫ f |u|²,   ‖√X T √X‖≥∫ f |u|²

by passing to the limit. Density of trigonometric polynomials gives ‖√X T √X‖≥‖f‖∞≥‖T‖. This proves C and works for every budget simultaneously. For example X multiplying by t on L²(0,1) works despite having no eigenvalue one.

More generally let M act faithfully on a Hilbert space and assume there are partial isometries w_j in M with initial projection P and pairwise orthogonal final projections in the same spectral tails. No finite trace or type I hypothesis is needed under this explicit assumption. Use V from PH into circle functions with values in PH, sending w_j ξ to the jth positive mode times ξ and the orthogonal remainder identically into mode zero. All operator coefficients belong to M, so G(A) belongs to PMP by taking weak limits of finite Fourier compressions. For any dominated submeasure the indicator-span form argument of 1942 A yields a positive contraction B commuting with all indicators, since the first mode now contains every coefficient vector. Its compression is T. In particular B commutes with scalar Fourier shifts. Repeat the preceding shift argument on finite vector-valued polynomials to conclude ‖√X T √X‖≥‖B‖≥‖T‖. This is sufficient under the stated copy condition, not a classification of arbitrary factors.

## SP1945E · NUMERICAL · Scope
[Checks](checks/control.py), [output](experiments/control.txt). Rational Pauli and shift controls only. A continuum record and operator calibration on the full support are idealizations. This protects the detection probability, without promising to preserve the full distinguishability of the input family.
