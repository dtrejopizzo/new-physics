# CLOSED · A restriction test using two Bayesian targets

## Record check

[824 BRS1](../phase-824-bayes-restriction/FINAL-MEMO.md) gives bounded quadratic scores. [826](../phase-826-expectation-transfer/) transfers compatible estimates. Here the test uses imaginary covariance, even for incompatible estimates. [Sources](bibliography/). Priority pending.

## BGRX1 · PROVED · Exact criterion

Fix a unital von Neumann inclusion N in M and faithful normal prior mean w. For each two-target finite ensemble with this mean and labels in [-1,1], let X,Y be the separate optimal quadratic scores in M and x,y those in N. Write D for the real matrix whose quadratic form at (a,b) is the increase in minimum separate squared risk for target a t1+b t2. Then

    |w([X,Y]−[x,y])/(2i)|² ≤ det D

for every such ensemble iff there exists a normal w-preserving conditional expectation onto N. This is also equivalent to positivity of the full complex Gram difference for every finite target list. Centering changes neither difference since means agree. No trace or gap required.

In the faithful GNS representation write Ω for the cyclic separating vector, K and L for the closed real spans of M_sa Ω and N_sa Ω. By BRS1 and linearity, xΩ=P XΩ where P projects onto L in the real metric, and likewise for y. Completing squares makes D the real Gram of the residuals. A preserving expectation implements the complex projection e onto closure NΩ by bimodularity. Hence residuals are complex orthogonal to L, and the complex Gram difference is their Gram. Its two-dimensional determinant gives the test, with equality exactly for complex dependent residuals (including zero).

Conversely the test extends by continuity to arbitrary pairs in K. To see density, choose any self-adjoint contractions B,C in the commutant. The four subnormalized functionals

    A ↦ ⟨Ω,A(1+(sB+tC)/2)Ω⟩/4,   s,t = ±1

are positive and sum to w. Use labels s,t. Their scores applied to Ω are real projections onto K of BΩ/2,CΩ/2 by the normal equations. Independent rescaling preserves the inequality. These projected vectors span densely. Indeed if ξ in K is real orthogonal to every BΩ then its inner products with BΩ also have zero imaginary part by commuting self-adjoint approximation of ξ. Cyclicity for the commutant gives ξ=0.

Take one vector in L. Its residual vanishes, so the test forces every real residual in K to be complex orthogonal to L. Thus e agrees with P on K. For clarity, the closed Tomita operator S is the graph closure of AΩ ↦ A*Ω on MΩ. Its domain is K+iK with S(u+iv)=u−iv, directly by taking graph limits of real and imaginary parts. Thus e reduces S and its restriction to eH is exactly the Tomita operator for N with domain L+iL. Polar decomposition gives eJ=Je and J restricted to eH equals J_N. By the Tomita commutation theorem, JNJ commutes with M and restricts to the commutant of N on eH. Therefore eAe on eH belongs to the represented N for every A in M. Pulling compression back through this faithful normal representation gives the required normal unital positive bimodule projection preserving w. This proves the converse including type III.

## BGRX2 · NO-GO · Unconditional determinant transfer

Take M=M₂, N diagonal, w density (I+X_P/2)/2 with Pauli matrices X_P,Y_P,Z_P. Use four equiprobable states of density (I+X_P/2+(sY_P+tZ_P)/2)/2 (Bloch length √3/2) and labels s,t. Anticommutator normal equations give scores Y_P/2,Z_P/2. Restricted scores are 0,Z_P/2. D=diag(1/4,0) yet the absolute commutator change divided by two is 1/8. One perfectly retained target suffices to expose the failure.

This concerns preparation covariance of optimal estimators and separate decision losses. A preserving expectation need not recover the ensemble. Even restriction to scalars always admits one and can erase every contrast. Shared-record attainability and entropy recovery require further tests. Next quantify the residual cross term for physically restricted probe families.
