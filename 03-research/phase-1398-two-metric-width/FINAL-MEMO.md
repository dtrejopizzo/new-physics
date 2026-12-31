# CLOSED · Two metric parameters suffice for the estimation converse
## Record check
[Coverage](bibliography/). DERIVED, independent scrutiny and priority pending. Use [SW1397](../phase-1397-singular-width/FINAL-MEMO.md). Each of n independent spins has density (I+xX+zZ)/2 at the origin. In each of the first N=n−1 slots, after a spin arrives a history-dependent instrument produces classical labels and m quantum factors. All outgoing quantum systems cross independent copies of one fixed d-level Schur channel. Width m may depend on the outcome. Classical storage is free, no external entanglement across a gap. The last slot ends in classical decoding. Let μ be expected total width at the origin divided by N. Assume d≥2 and linearly independent one-site environment projectors. Let h≥1 be the maximum operator norm of Hermitian Hilbert-Schmidt duals as in [SC1395](../phase-1395-schur-correction/FINAL-MEMO.md), and B=dh.

## TM1398A · PROVED · Weighted rank-one test
Condition on a starting history. Input σ=ρ⊗I/2 with memory state ρ. For either direction H is the derivative of this input including the conditional memory derivative. Write L_t for the solution of t L_t σ+(1−t)σ L_t=H with zero kernel block. Bounded relative input perturbations imply H has no rows or columns off the support: conditional normalization preserves order domination since the original score sum is bounded. Work there, with no inverse bound. Define

L=2L_{1/3}−L_{2/3},    A=√σ L σ^(−1/2).

For row and column eigenvalues x,y>0 the multiplier of H in L is

6/(2x+y)−3/(x+2y)=9y/[(2x+y)(x+2y)].

Thus in A it is 9√(xy)/[(2x+y)(x+2y)], real and symmetric. In particular A is Hermitian. The product derivative gives A=A_memory⊗I+I⊗W for fresh Pauli W, since each L_t is additive and the fresh state is tracial.

Write v for an adjoint word row of any instrument Kraus operator before noise, projected to input support. Let w=√σ v. For w≠0 let a=⟨w,Aw⟩/||w||². Left-projecting √σ[L,vv*]√σ perpendicular to w removes its second term exactly. Therefore

||w|| ||(A−a)w|| ≤ ||√σ[L,vv*]√σ||₁.

This is a one-sided estimate. It does not assume L is Hermitian. The frame satisfies Σ ww*=σ, not identity, which eliminates the conditioning cost in SW1397B.

## TM1398B · PROVED · Width-weighted residual
For each direction let Δ be its conditional drop at t=1/3 including classical output labels. Recall the proof. The squared metric t tr σ L_t*L_t+(1−t) tr σ L_t L_t* splits into classical score variance plus mean conditional metric on block-diagonal records. For stacked isometry V of instrument and noise, with output scores C_t acting trivially on discarded registers, put R_t=C_t V−V L_t. Expansion using the score equation gives

Δ=(||R_{1/3}√σ||_F²+2||R_{2/3}√σ||_F²)/3.

The drop is the same at the reflected parameter by adjunction. In particular both residual norms are at most √(3Δ).

For completeness, split the stack into sectors s of visible label and instrument Kraus index. In sector s the channel isometry attaches the product environment vector of each word. The environment test T given by the product dual for that word has norm ≤h^m and V_s* T V_s=vv* on support. As C_t commutes with T and C_t*=C_{1−t}, expanding the commutator gives

||√σ[L_t,vv*]√σ||₁ ≤ h^m ||V_s√σ||_F (||R_{t,s}√σ||_F+||R_{1−t,s}√σ||_F).

The sector can be selected on the discarded copy of the label and Kraus index. Output scores include the scalar derivative of the label log probability. For continuous outcomes take Kraus densities against a dominating scalar measure and integrate the same sector inequality. Multiply by B^(−m), sum d^m words, then use Cauchy over sectors and Σ||V_s√σ||_F²=1. Part A and the absolute coefficient sum three give

Σ B^(−m) ||w|| ||(A−a)w|| ≤ 6√(3Δ).

Here widths need only be finite almost surely. Infinite expected cost makes the lower bound automatic.

## TM1398C · PROVED · Quantitative width law
Let U be the group commutator of exp(iπ A_X/4) and exp(iπ A_Z/4), in that order. It factors into memory and spin unitaries. The normalized spin trace is 1/2 since conjugation turns Z into ±Y. Hence tr σ(U−I)*(U−I)≥1. For each nonzero row put p=||w||², f=||(U−I)w||²/p. Then 0≤f≤4 and Σ pf≥1. Spectral calculus and telescoping the four factors against their scalar phases give

p f ≤ π Σ_{W=X,Z} ||w|| ||(A_W−a_W)w||,

using ||(U−I)w||≤2||w||. Consequently at this history

Σ p f B^(−m) ≤ 6π√6 √(Δ_X+Δ_Z).

Average over histories and a uniform gap. Rows have probability p conditionally, including the latent Kraus and word indices. Their mean width is μ. Put z=E f≥1. Jensen under the density f/z gives

E[f B^(−m)] ≥ z B^(−E[fm]/z) ≥ B^(−4μ).

The expected sum of drops across gaps is bounded by the final total deficit l=2n−F_X−F_Z by metric additivity on products and the classical chain rule, including nonnegative final decoding loss. Cauchy therefore gives the explicit bound

**l ≥ N B^(−8μ)/(216π²).**

In particular l≤K√n implies μ≥(log n)/(16 log B)−O_K(1) for fixed noise. The coefficient need not be sharp. The proof uses neither state recovery nor an assumption that the input memory has a uniform lower eigenvalue.

## TM1398D · PROVED · Classification in the independent case
The singular trine has independent environment projectors and nonzero overlap. The [SC1395C](../phase-1395-schur-correction/FINAL-MEMO.md) code supplies the matching order using O(log n) parallel factors in every gap. Thus for the trine and every independent-projector channel with a nonorthogonal pair the minimum expected total is Θ(n log n) and the minimum peak is Θ(log n), for attaining summed loss O(√n). Orthogonal rays give linear loss at any width. With dependent projectors the dual test fails and a perfect logical qubit exists. A single protected qubit alone has not been proved sufficient for the full streaming task. This is a resource theorem in the ideal memory model. It does not price coding time, electronic implementation, or calibration.

## Next dependency
The proof uses only a weighted frame and a nontrivial unitary group commutator on the fresh factor. Test whether it controls excess loss relative to a nontracial or interacting accessible benchmark, where the input metric itself can exceed the attainable classical Fisher information. No universal uncertainty law is claimed.
