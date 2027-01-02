# When a quantum noise record is worth keeping
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FT2608](../phase-2608-flagged-transfer/LAW.md), [SM2064](../phase-2064-score-messages/LAW.md). Reopen 2608-3 by changing the information available at digitization. This is a local Fisher question, distinct from the compact decision problem of DE1829.

## DN2609A · CONDITIONAL · Timing and physical interface
Keep the matched continuum six-electron pilot and its routed signed score from PM2595B and FT2608. Write r=c/q for the signed hit contrast, q=η³(2−η)/4 fixed. Extend r through zero by allowing either sign of the private reference sign mean. The derivatives below also describe the right-hand limit. Independently on each use a classical phase ξ shifts the data relative to the reference, and a monitor prepares a finite-dimensional state τ_ξ correlated only through ξ. It has no direct dependence on r. Conditional on ξ the score is zero with probability 1−q, and sign s=±1 has probability q(1+s r f_j(ξ))/2 with f₁=cos, f₂=sin. Axes j are independent fair settings. The phase-realization log is inaccessible.

Early access converts all n monitors into any classical record by a joint POVM before any axes or electronic outcomes are disclosed. Late access keeps all monitors until both are known. Electronic access is exactly the specified score in both arms. No early quantum side channel is permitted. Known monitor law and ideal storage are assumptions. This is not a comparison against a classical oracle for ξ.

## DN2609B · PROVED · Exact equality criterion at zero
On the support of ρ=E τ_ξ set A_j=E[f_j τ_ξ]. Define L_j by (ρL_j+L_jρ)/2=A_j. In a ρ eigenbasis use entries 2(A_j)_{kl}/(ρ_k+ρ_l), so the solution is Hermitian and unique. Maximum late Fisher information for r at zero is

    n q (Tr ρL₁² + Tr ρL₂²)/2.

Indeed the unnormalized sign blocks are q(ρ+s r A_j)/2 and the miss block is constant. Conditional on axes and signs, use the sum of local signed L_j on hits as the logarithmic derivative of the unnormalized product. For any POVM effect E, the probability derivative is the real part of Tr E L σ for the corresponding block σ. Hilbert-Schmidt Cauchy-Schwarz bounds its square divided by Tr Eσ by Tr E LσL. Summing gives Tr σL², attained by spectral measurement. Cross terms vanish after averaging independent fair signs at zero. Local spectral measurements suffice.

Maximum early information is

    n q/2 · max_M Σ_y [(Tr M_y A₁)²+(Tr M_y A₂)²]/Tr M_y ρ
    = n q/2 · max_M E |E[exp(iξ) | y]|².

For a joint effect on n monitors at zero, the log derivative is the sum of the signed conditional means for each hit. Independent fair signs again kill cross terms. For each coordinate the effective single-monitor POVM is obtained by sandwiching the other factors with their ρ square roots and tracing them out. Thus each contribution is bounded by the one-copy optimum and product repetition attains it. This connects the FT2608 resource directly to an optimized observable algebra.

For completeness normalize effects to trace one and put their traces into a positive measure on the compact density matrices of dimension d. Its mass is d and its barycenter after normalization is I/d. The objective integrand is continuous since ρ is faithful on this support. The pairs of barycenter and mean objective form the convex hull of a compact graph in finite real dimension: any finite mixture longer than dimension plus one reduces by eliminating an affine dependence until a weight vanishes, hence this hull is compact and contains limits of simple approximations. This gives a finite maximizer even allowing continuous outputs.

Equality holds exactly when [L₁,L₂]=0 on the support. Cauchy-Schwarz equality for each nonzero maximizing effect requires E^(1/2)L_j ρ^(1/2) to be a real multiple of E^(1/2)ρ^(1/2) for both j. Thus the effect range consists of common eigenvectors. Completeness makes them span the support. Conversely simultaneous spectral measurement suffices. In particular the late value is at most twice the early one by measuring the better of the two individual optima.

## DN2609C · PROVED · Saturation and a finite-contrast check
Take uniform ξ and τ_ξ=(I+cos ξ X+sin ξ Y)/2 for Pauli X,Y. A monitor can encode this on two orthogonal paths of a single extra electron by an equal superposition with relative phase ξ, with matched envelope in each path. Charge one dedicated monitor electron per pilot to both sides and assume separate noiseless access to these rails. The controlled phase imprint itself is assumed, not derived from the chiral sea. There is no entanglement requirement between monitor and pilot.

Here ρ=I/2, A₁=X/4, A₂=Y/4. Hence the late information at zero is nq/4. A trace-normalized effect with Bloch vector u gives conditional means (u_x,u_y)/2 and their squared sum is at most 1/4. Equatorial projection attains it. Early information is exactly nq/8 even with collective early compression.

For |r|<1, conditional on a hit, sign and axis, the normalized monitor state is (I+s r σ_j/2)/2. Its eigenbasis is fixed on each block, so late information is nq/(4−r²) by classical differentiation of the two eigenvalues, and no POVM improves it because every output is a stochastic processing of the eigenlabel. For one early monitor the information is

    q/2 · E_y Σ_{j=x,y} u_j²/(4−r²u_j²) ≤ q/[2(4−r²)].

This follows from the conditional sign probabilities and Σ u_j²≤1. Measuring X attains the bound. This finite-contrast comparison covers single-monitor early measurements and their product repetitions. The unrestricted early block formula in B was proved at zero only.

## DN2609D · NUMERICAL · Check
[Receipt](experiments/control.txt) evaluates the fair-axis and announced-axis likelihoods at rational contrasts and compares equatorial and tilted effects. These checks supplement the proof.

## DN2609E · NO-GO · Timing is essential
If the axis is announced before digitization, the early receiver can use that Pauli projection and attain the late information for every contrast in C. A freely chosen fixed axis also suffices in this example. If all τ_ξ commute, measuring their common eigenbasis early simulates the quantum record by re-preparing its eigenstate, for all sample sizes and all contrasts. Thus the factor two is not a universal improvement in calibration cost. The result does not contradict classical simulation when the phase itself is available.

## DN2609F · NUMERICAL · Replay
[Checks](checks/control.py) use rational arithmetic only. Priority, memory losses and a full electronic readout comparison remain open.
