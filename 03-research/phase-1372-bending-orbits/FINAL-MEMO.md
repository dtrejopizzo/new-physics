# CLOSED · A two-scale law through changes of orbit rank

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Keep the known operating point, ideal arbitrary batch POVMs, bounded scores and classical links of [CC1371](../phase-1371-centralizer-crossover/FINAL-MEMO.md). The proof uses the residual and grid identities of [OM1369](../phase-1369-orbit-meter/FINAL-MEMO.md). All orders below are uniform within the stated family. No state localization cost is included.

## BO1372A · PROVED · Statement

Let X,Y be fixed bounded noncommuting self-adjoints in the centralizer of a faithful normal state with cyclic separating vector ξ₀. Write C=i[X,Y]. Allow any K in a fixed finite-dimensional real subspace of centered bounded self-adjoint commutant operators with cI≤I+K≤MI for fixed positive lower and finite upper constants. Write B=√(I+K), ξ=Bξ₀ and ω for its state. The scores at each point are X,Y centered there. Define

D_T(A)=iω([T,A]),   r=sup ‖D_T‖,   a=|ω(C)|,

where T ranges over Euclidean unit combinations of X,Y and the functional norm uses self-adjoint contractions. A uniform factor in r is immaterial. In particular a≤const·r. Domination bounds variances of all unit combinations above and away from zero by minimizing squared distance to scalars. Thus orthogonal basis changes preserve the maximum fractional loss up to uniform constants by positivity of the deficit form.

At coherent depth cap L the optimal larger fractional Fisher loss is of order

**F(L,r,a) = max{ min(L^(−1/2), 1/(Lr²)), min(a,a²/r²) }.**

At r=0 use L^(−1/2). Constants may depend on the score pair, reference state, fixed subspace and domination bounds. The proof permits arbitrary sequences through rank changes. In particular it covers fixed finite matrix dimension with the normalized trace as base and densities uniformly bounded away from zero. It does not give dimension-free constants.

## BO1372B · PROVED · Uniform converse

Use the right multipliers R₀ of CC1371B. For T=X,Y one has ‖[K,R₀(T)]‖=O(r). Indeed if r=0, testing ω([T,A])=0 writes the pairing of [K,R₀(T)] against ξ₀ and Aξ₀ as zero for every A. Cyclicity and separation for the commutant give the claimed vanishing. Both maps K↦(D_X,D_Y) and K↦([K,R₀(X)],[K,R₀(Y)]) are linear because the base centralizes the scores. Norm equivalence on the finite-dimensional quotient proves the bound. Then [B,R₀(T)]=O(r) by solving BZ+ZB=[K,R₀(T)] via integration against exp(−sB) on both sides from zero to infinity. Hence R=B R₀(T) B^(−1) differs from R₀(T) by O(r), Rξ=Tξ and ‖(R₀(T)−T)ξ‖=O(r).

To keep the witness signal uniform even far from the base put J=B^(−1)R₀(C)B^(−1), H=exp(iθJ), θ=t/√b for b sites. Then ⟨ξ,J Cξ⟩=ω₀(C²)>0 by commutation with the left algebra. The imaginary part of ⟨ξ,H Cξ⟩ is bounded below by a positive constant times θ for small fixed t by the sine remainder and uniform boundedness of J. Also |⟨ξ,Hξ⟩|≥1−O(θ²). Thus the CC1371B product witness still has signal at least const·√b.

For z=(R*H*−H*R)ξ and u=H*ξ, ‖z‖=O(r+θ). The overlap equals the expectation of H R* H*−R* because the expectation of R is real. Replacing R* by R₀(T) costs O(rθ). In the linear term iθ[J,R₀(T)] one can replace R₀(T) acting on the bra and ket by T at cost O(rθ), leaving zero by commutation. Hence |⟨u,z⟩|=O(rθ+θ²). The tensor insertion squared norm b‖z‖²+b(b−1)|⟨u,z⟩|² is O(1+br²).

The movement inequality of CC1371B now gives √b≲l+√((1+br²)l) for summed absolute loss l. With H=I it also gives ba≤l+O(r√(bl)) because the overlap is exactly zero. Splitting each sum at half its target gives l/b≳F(b,r,a). Monotonicity and conditional additivity give the cap converse including adaptive batch sizes.

## BO1372C · PROVED · Upper bounds independent of the weaker orbit response

For an uncorrected Gaussian pointer on X_b with variance w=√b+ba followed by sharp Y_b, the mean local change under an ignored kick ψ is bounded by a|ψ|+O(rψ²). Indeed the second derivative is D_X evaluated on a rotated bounded commutator. The norm change is O(|ψ|). The two losses are therefore bounded up to constants by

w/b + 1/w + ba²/w + br²/w² = O(b^(−1/2)+a+r²).

This suffices if a≥r² or b≤r^(−4): in the first case the floor is a and either the first branch equals b^(−1/2) or a dominates it. In the second case the first branch equals b^(−1/2) and a below r² is absorbed. It covers r=0 as well.

For the remaining case choose a projection P₁ with the Euclidean norm of its response row at least r/4. This follows by approximating a self-adjoint contraction by its positive and negative spectral layers. Rotate the score basis so D_X(P₁)≥r/4 and D_Y(P₁)=0, continuing to write X,Y for this basis. The absolute mean commutator is unchanged. Put s=‖D_Y‖. If s>0 choose a second projection P₂ with |D_Y(P₂)|≥s/4. If s=0 set P₂=0.

Let Q_j(φ)=exp(iφX) P_j exp(−iφX). Form the two-component curve and transverse vector

u_j(φ)=(ω(Q_j(φ))−ω(P_j))/r,    v_j(φ)=D_Y(Q_j(φ))/s

with v=(0,1) when s=0. Both have uniformly bounded derivatives through order three on a fixed short interval: derivatives of u start with D_X/r, and v uses a functional of norm one. At zero the two columns u′ and v have determinant bounded away from zero. The map (φ,t)↦u(φ)+t v(φ) therefore has a uniformly controlled inverse on a fixed smaller neighborhood. Explicitly choose a ball where the derivative differs from its center value by less than half the common smallest singular value. Integration gives a lower Lipschitz bound and the image contains a fixed ball about zero by the boundary distance. Differentiating the inverse twice bounds both derivatives. Multiply its first coordinate by a smooth cutoff supported inside that image ball and equal to one near zero. The resulting f satisfies f(u(φ))=φ and ∇f(u(φ))·v(φ)=0 for |φ|≤d with fixed d>0.

This chart uses the normalized transverse derivative only. Inverting a full orbit chart without rescaling that derivative would introduce uncontrolled constants as s/r tends to zero.

Use the OM1369C compact pointer on 4n sites, then cross correction with meter n f_r of the two disjoint empirical projection averages, where f_r(x)=r f((x−ω(P))/r) and ω(P) is the vector of the two projection means. Its gradient is O(1), Hessian O(1/r), and the exact leading commutator cancellation holds by the transverse identity (automatically at s=0). Divide the noisy reading by nr. Conditional angle errors δ have second and fourth moments O(1/(nr²)) and O(1/(n²r⁴)) by the binomial and Gaussian calculation of CC1371C.

For clarity, the same grid expansion bounds the meter commutator on the input vector by O(√n/r), the double commutator in norm by O(n), and the commutator with an additive bounded change of site norm O(|δ|) by O(n|δ|). These use only the indicated derivative bounds and the cancellation of the sum of means. Thus the local kick ψ of variance 1/(4n) costs O(1/r²) in squared residual including the mixed term, using conditional independence in each half marginal as in OM1369C. The pure angle change now has squared vector norm

O(nδ²+n²a²δ²+n²r²δ⁴)

by the same mean estimate as for the uncorrected pointer. Averaging and dividing by batch size gives O(1/(nr²)+a²/r²). The compact pointer costs O(1/n) fractionally. In this regime these terms are bounded by a constant times F. Take the largest multiple of four within L, selecting the regime at that size, with bounded smaller caps covered by the trivial loss bound. No inverse power of s enters the performance bound.

## BO1372D · PROVED · A moving floor missed by fixed-ray coefficients

Take Pauli X and Z as scores, with Bloch components (0,y,z) where y=2t⁵ and z=t²(1−t⁶), 0<t≤1/4. The norm of D_T for unit spin axis T is the length of its cross product with the Bloch vector by Pauli multiplication. Thus r=t²(1+t⁶), s_min=2t⁵ and a=4t⁵. Here a<r², so the floor has order t⁶. Loss passes from L^(−1/2) to 1/(Lt⁴) at scale t^(−8), then reaches order t⁶ at scale t^(−10). The initially tried t=1/2 lies outside the asserted a<r² regime. The [exact check](checks/local.py) tests [50 bending scales and 1521 scalar comparisons](experiments/local.txt); it does not certify unknown constants or simulate a detector.

## OPEN

The coordinate and pointer settings depend on the operating state. Determine whether pilot-based settings attain the oracle order near a rank change, and how the pilot cost depends on the desired regret. No physical hardware, global risk or priority claim follows.
