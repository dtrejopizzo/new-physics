# Exact score compression and a tail obstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CP1922A–C](../phase-1922-continuous-posteriors/LAW.md), [ND1920A](../phase-1920-normal-decoder/LAW.md). Worst error uses the predual norm, twice trace distance. The target is the original state on M. The decoder must preserve the faithful normal center s.

## ST1923A · PROVED · The score is enough for the affine experiment
Let H be a separable real Hilbert space and ℓ a bounded real linear map into the Hermitian normal functionals, with s+ℓθ a state for every unit-ball θ. For any classical record the likelihood relative to its center law p has the form 1+⟨v,θ⟩ with v strongly measurable, ‖v‖≤1 and mean zero. Indeed choose derivatives on a countable orthonormal basis. Testing finite rational combinations and their negatives outside a common null set gives the pointwise norm bound by positivity and scaling. Partial sums therefore converge in H and the formula extends by continuity.

Write μ for the law of v. Conditional expectation of a decoder D:M→L∞(p) onto v gives a normal decoder on L∞(μ) with exactly the same decoded family. Explicitly its evaluations are Radon–Nikodym derivatives of the pushforwards of D(X)p relative to μ. Positivity, the unit and mean are preserved, hence normality by ND1920A. Conversely composition with v realizes every compressed decoder. For Petz this conditional decoder is precisely Petz for the score POVM by integrating its standard-form posterior over inverse images. The score reduction is exact for these affine likelihoods, without a sufficiency assertion for nonlinear extensions.

Assume henceforth only that the conditional decoder has a kernel of faithful normal states on a common conull set as in CP1922A. This does not require faithful raw states.

## ST1923B · PROVED · Response cone in operator norm
Define R_D θ=∫⟨v,θ⟩D dp. Write Q for projection onto the closed essential linear span of v, equivalently the orthogonal complement of ker G for G=∫v⊗v dp. Every response is compact: replacing v by a finite simple function gives finite rank with operator norm error at most the L¹ norm of the approximation error. The norm closure of the cone of response differences R_D′−R_D over all normal center-preserving competitors is exactly

    {B compact from H to the Hermitian predual : B=BQ and (Bθ)(1)=0 for every θ}.

Containment uses centering. For the converse a supporting real functional Λ on compact operators defines a bounded linear map A:H→M_sa by

    b(A(u))=Λ(θ ↦ ⟨u,θ⟩ b)

for Hermitian normal b, by predual duality. For any compressed competitor Λ evaluates its response by the integrated test A(v). This means first integrate simple test fields and then take the norm limit in L¹, well defined by contractivity even without a kernel. The identity follows from the rank-one formula by simple approximation. For the candidate with kernel β_v this value is ∫β_v(A(v))dμ.

The pair argument of CP1922A now forces A(v) constant modulo scalars. Here are the changes for infinite H. The field A(v) has separable norm range. Nonconstancy modulo scalars gives positive product measure of nonscalar differences by independence on that separable quotient range. The gain sets and positive outer measure argument are unchanged. Use countably many norm bins of arbitrarily small diameter for each test field and scalar bins for the original rewards and finitely many reference checks. The witnesses selected on these countably many cells define measurable evaluations. The gain survives the compact subnet because the integrated test is a uniform limit on unital positive maps of finite weak-star evaluations by L¹ approximation. Thus no measurable selection theorem or predual separability is needed.

By mean zero the constant class is zero. Hence A(u) is scalar on QH by continuity and the essential span definition. This annihilates every centered rank-one map using directions in QH. Such sums approximate every B in the displayed space by right multiplication by increasing finite coordinate projections in QH: otherwise unit vectors in the remaining tails converge weakly to zero while their compact images stay away from zero. Separation proves equality.

## ST1923C · PROVED · Exact minimax criterion
Let P_n increase through finite orthogonal coordinate projections onto QH in the strong limit, and put

    b∞ = lim_n ‖ℓ(I−P_n)‖,     L=ℓ−R_D.

The limit exists by nested subspaces. Then D is minimax if and only if ‖L‖=b∞. Indeed every competitor has residual tail norm tending to b∞ by compactness of the response and its vanishing on ker Q. If ‖L‖>b∞ choose n with ‖L(I−P_n)‖<‖L‖. By B approximate LP_n by a positive multiple of a response difference to accuracy smaller than that gap. A sufficiently small convex mixture gives strict improvement exactly as in CP1922B. The floor is intrinsic: it equals the distance of ℓ to the compact centered maps B=BQ, by the same tail bound and the trials ℓP_n.

Equivalently b∞ is the limiting supremum of ‖ℓθ‖ over unit-ball inputs with ⟨θ,Gθ⟩≤ε as ε decreases to zero. On the remaining subspaces the score map into L² has norm tending to zero by simple approximation of v in L², giving one inequality. Conversely along any sequence with score norm tending to zero each fixed P_n component tends to zero: every weak subsequential limit lies in ker G, and bounded sequences in a separable Hilbert space admit weakly converging subsequences by diagonal extraction. Bound the remaining component by the nth tail norm and then let n grow. For finite-dimensional H this reduces to the invisible-direction criterion. For compact ℓ it also reduces to that criterion by norm approximation on the visible subspace.

## ST1923D · PROVED · Two tests of the hypotheses
First take the tracial equatorial qubit disk of CP1922C with c=1/2. Measure the density I+a n·σ+b√(1−a²) Z relative to a uniform equatorial direction n and independent fair sign b, with a=3/5 and Z the vertical Pauli matrix. Its integral is I. Petz posteriors are pure, yet the score ca n forgets b and its conditional posterior has Bloch length a<1. Petz error is c(1−a²/2)=41/100 versus c(1−a/2)=7/20 for pure equatorial preparation by the radial bound of CP1922C. Thus A genuinely weakens the kernel hypothesis.

Second take the tracial infinite spin algebra formed by completing the nested finite tensor matrices in the product trace GNS representation and taking the von Neumann closure. The trace vector is separating because right multiplication by local matrices commutes with the left algebra and has dense orbit. Let A_j be Z on sites before j, X on j and identity thereafter. These self-adjoint unitaries anticommute pairwise and are trace orthonormal. For θ in real ℓ², A(θ)=Σ θ_j A_j converges in operator norm because each finite sum squares to its squared coefficient norm times I. Set ℓθ(X)=c s(A(θ)X), 0<c<1. Traciality gives normal Hermitian tangents and positive unit-ball states. Testing the normalized sum and using its norm gives ‖ℓθ‖=c‖θ‖.

Choose j with w_j=2^(−j), j≥1, and measure effects (I±a A_j)/2, 0<a<1. Scores are ±ca e_j. The Fisher matrix is diagonal with entries c²a²w_j, injective but not bounded below. The Petz states have densities I±a A_j, uniformly faithful. Their response is ℓ applied to the diagonal multiplier a²w_j. Therefore ‖L‖=c=b∞ and Petz is minimax despite nonzero information in every direction. Each fixed nonzero direction has strictly smaller error than the center-only rule, but the worst supremum is unchanged. Replacing a by one only in the prepared densities improves every nonzero direction further while leaving that supremum unchanged. Independent uniform jitter on disjoint outcome intervals gives a nonatomic raw record with the same score experiment. A faithful type III spectator gives the same example by product lifting and slicing.

[Exact controls](checks/control.py) and [output](experiments/control.txt) test finite prefixes. The infinite conclusion uses the norm argument above. Priority OPEN.
