# Sharp labelled recovery under spectral constraints

## Record check

[Design AC](DESIGN.md), [AA–AB](RECOVERY-AUDIT.md), [H](HYBRID.md), [K](DOMAIN.md), [priority screen](bibliography/). Reopen 1828-27 because an erased flag can synthesize rational filters by first variation. Unlike H's fixed two-block test, dimension grows and the reference varies while the retained model stays fixed at each dimension. Search of research and context for labelled coefficient and resolvent concentration returned AA's open question. No novelty claim.

## EC1828AC · PROVED · Sharp supremum

Use AA's fixed rotation law, Γ the entropy curvature drop and I the mean squared symmetric score error with the rotation label retained. For 0<δ≤1 impose spec D ⊂ [δ,1/δ] on the input reference modular operator. Over all such models with Γ>0,

    sup I/Γ = 2/(1+δ).

For δ<1 this supremum is never attained. Without the spectral constraint the sharp universal coefficient is 2, also unattained at positive drop. Both suprema already hold for unital factor inclusions (with the unrestricted value also sharp among type III factor inclusions). The constrained result concerns a dimension-independent constant, not each particular inclusion.

### Upper estimate and equality

In AA the contribution to I per unit squared e cost at spectral value λ and t>0 is

    q(λ,t) = 2λ(1+t)/[(1+λ)(λ+t)].

It interpolates between 2/(1+λ) and 2λ/(1+λ) with strictly positive weights λ/(λ+t) and t/(λ+t). Thus q≤2/(1+δ), strictly for δ<1. The contraction defect adds only to Γ. K extends the field formula by continuity. At δ=1, q=1 and equality requires and suffices that the integrated contraction defect vanish. Erasing a fair tracial bit gives equality. Without constraints use AA. At zero drop both quantities vanish in all cases.

### Admissible first variation

Fix δ<b<1 and n distinct nodes c_j in (b,1). On indices 0,1,...,n,k with k=n+1 put

    S=diag(b,c_1,...,c_n,1),   Z=Tr S,
    H=Σ_j (E_0j+E_j0),   T=Σ_j a_j(E_jk+E_kj),
    S_±=S±εH.

Here E denotes matrix units and a_j are real. On M₂ ⊗ M_{n+2} take block diagonal reference (S_+,S_-)/(2Z) and tangent (T,T)/(2Z). Retain 1⊗M_{n+2}. The restricted pair is S/Z,T/Z. Since ||H||=√n, choose ε>0 with (b−ε√n)/(1+ε√n)>δ. All modular eigenvalue ratios satisfy the constraint. The tangent is traceless and order dominated up to a finite factor. Rescaling to a common order interval leaves the ratio unchanged. No uniform lower bound on signal size is claimed.

For a positive matrix P define X_P(t) by P X+t X P=T. In Hilbert–Schmidt form the commutant column is T P^(−1/2) before normalization, so the resolvent column is X_P √P. The inclusion sends Y√S to the two columns Y√S_± with the corresponding normalization factors. It preserves both form norms by multiplicativity, hence d_t=0. The difference p_t in AA therefore has blocks

    (X_{S_±}−X_S)√S_± /√(2Z).

Dividing by ε gives limiting blocks ±W√S/√(2Z), where

    S W+t W S=−H X_S−t X_S H.

For fixed n,b and coefficients this convergence passes under both integrals after dividing the costs by ε². Indeed the inverse Sylvester maps on Hilbert–Schmidt space have norm at most 2/[b(1+t)] for sufficiently small ε. The exact difference quotient solves the same perturbed equation with right side ∓(H X_S+t X_S H), uniformly bounded. Thus the columns are O((1+t)⁻¹), and both cost multipliers (D+t)/(1+t) and 2D/(1+D) are uniformly bounded and continuous in ε. This gives an integrable majorant.

### Both adjoint entries concentrate at the same cost ratio

Only two entries survive. With f(t)=Σ a_j/(c_j+t),

    W_0k(t)=−f(t)/(b+t),    W_k0(t)=W_0k(1/t)/t.

The latter follows from X_P(t)*=X_P(1/t)/t. The forward contribution to Γ/ε² in the limit is

    Z⁻¹ ∫ |f(t)|² dt/[(b+t)(1+t)].

The reverse entry has weight (1+bt)/(1+t) multiplying |W_k0(t)|²/Z. Substitution t↦1/t gives exactly the forward integral. For I the two integrands acquire q(b,t) and q(1/b,t), respectively, which agree after inversion. Thus the limiting ratio is the expectation of q(b,t) under the normalized forward weight, whenever f is nonzero.

The span of these simple poles is even dense in real L² with weight dt/[(b+t)(1+t)]. At any interior c, finite differences in c approximate every (c+t)^(−m), m≥1, by dominated convergence. Under x=1/(c+t) the pushed finite measure on [0,1/c] has no atom at zero. Polynomials vanishing at zero are dense there by continuous approximation away from zero followed by polynomial approximation and subtraction of the constant term. For sharpness it suffices to use the following explicit sequence.

Choose a_j=∏_{i≠j} c_i/(c_i−c_j) times c_j, by partial fractions of f_n(t)=∏ c_j/(c_j+t). For example take c_j=b+(1−b)j/(n+1). On [0,b/n], f_n≥(1+1/n)^(−n)≥exp(−1), giving total weight at least exp(−2)/(4n) since b+t≤2b and 1+t≤2. Above any fixed h>0, f_n≤(1+h)^(−n), and the remaining weight integrates to at most 1/b by comparison with (1+t)⁻²/b. The normalized measures concentrate at zero. Bounded continuity gives limiting ratio q(b,0)=2/(1+b).

Take ε down to zero first at each finite n (positive leading drop), then n to infinity, finally b down to δ. These are successive supremum lower bounds, with no uniform perturbative estimate required. Sending δ down to zero proves unrestricted sharpness. Tensoring both factors with the same type III factor carrying a faithful normal state leaves both costs unchanged: on columns tensored with its reference vector the spectator modular operator acts as one, and the inclusion and its adjoint preserve this subspace. Both enlarged algebras are type III factors.

## Scope

This solves a recovery coefficient, not the physical attainability of finite contrast. Cancellation among residues can require very small normalized tangents. The result does not replace the sharper mean-channel estimate in Z. The quadratic inequalities also hold in positive semidefinite order for finite tangent lists by applying them to every real linear combination. Whether the same extremal mechanism controls the excess cost of an optimal shared measurement requires a separate argument.
