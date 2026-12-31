# CLOSED · A nonlinear lower bound by flipping hidden spins
## Record check
[Coverage](bibliography/). DERIVED. [CR1383](../phase-1383-correlated-readout/FINAL-MEMO.md) allowed arbitrary fixed weights but only linear reports. Here freeze the [UC1381](../phase-1381-unwarned-checkpoints/FINAL-MEMO.md) dyadic schedule and allow arbitrary decoding, even a joint POVM on surviving pointers. Such pointer storage is an oracle for a converse only.

## FW1384A · PROVED · Flip inequality
At the tracial point on t independent logical spins with one-site state (I+xX+zZ)/2 consider the X score. Sample uniform X eigenvalue strings s, with S=Σs_i. Their input probability derivative is S times the null probability. Hence for any record the score is the conditional expectation of S and t minus Fisher information equals minimum mean squared prediction error for S by orthogonal projection.

Let ψ_s=U|s,g⟩ with pure apparatus g and a unitary coupling leaving the spins inaccessible at the cut. Dilate any pointer POVM by the isometry into the outcome space (for finite effects stack their square roots, general reports follow by simple approximation). This acts only on the apparatus and preserves spin matrix elements. Let D be a real report on this space, e_s=(D−S)ψ_s. Write sⁱ for a flip, choosing X basis phases so Z_i flips without phase. Define h_i=E Re⟨Z_i ψ_{sⁱ},ψ_s⟩. Subtracting s_i ψ_s from the following test would introduce an uncontrolled diagonal report term.

Use u_i=s_i Z_i ψ_{sⁱ} alone. E Re⟨u_i,Dψ_s⟩=0 by pairing opposite strings and commuting D with Z_i. The same pairing replaces s_i S by 1 in the remaining overlap. Thus for any real weights b,

loss ≥ (Σ b_i h_i)² / E||Σ b_i u_i||²

when the denominator is positive. For zero denominator the numerator vanishes. This applies directly to the full Fisher deficit.

## FW1384B · PROVED · Shared rotations
For fixed Gaussian probes take the undilated pointers in momentum coordinates. Coupling a spin sum H by exp(−iPH) translates a real Gaussian of position variance w, so P is independent centered normal of variance 1/(4w) by Fourier transformation. At fixed momenta U factors into rotations U_i on each site. Define B_i=U_i* Z U_i and write its Pauli components as (a_i,y_i,c_i). Averaging the overlap over strings gives h_i=E c_i by normalized trace. Independent rotations about Z leave Z invariant on average when starting along Z, and X rotations attenuate it by E cos(2P)=exp(−1/(2w)). Iterating backwards gives h_i=exp(−k_i/(2w)) for k_i incident X readings.

After undoing U, u_i acts on the input string by B_i Z X on site i. Its normalized trace is i times y_i, using ZX=iY. Thus each diagonal Gram entry is one and off-diagonal entries are E y_i y_j by product trace. In particular the Gram matrix is bounded above by I+E yyᵀ. The y_i have zero mean. Changing one incident momentum by δ alters y_i by at most 2|δ| by the rotation formula. Resolve each y_i into martingale differences revealing the independent momenta in a common order. Each difference has second moment ≤1/w by conditional variance as half the mean squared difference on replacing that coordinate by an independent copy. Nonincident differences vanish. Orthogonality across steps and Cauchy give

|E y_i y_j| ≤ (# shared probes)/w.

The same proof exchanges X and Z. A strong probe can make h tiny, so this does not give a uniform converse over all schedules.

## FW1384C · PROVED · Full Fisher order
Use hazard 1/n before planned end n, perfect capture, B next power of two ≥√n and w=√n. At an early cut after t slots decompose t into descending binary intervals. Every issued probe belongs entirely to one interval: removing the last lowbit interval leaves a prefix, and endpoints strictly inside that interval have lowbit bounded by distance from its start. Each interval of size d≥B has at most one incident pair per level per site, so h_i≥1/2 for sufficiently large n. At size l≤d at most d/l pairs occur. For b equal to one on this interval and zero elsewhere the denominator is therefore at most

d + (2/w) Σ_{l=B,2B,...,d} (d/l) l² ≤ d+4d²/w.

The numerator is at least d²/4. Since d≥w this yields w/20 per interval. These bounds add even for joint pointer POVMs: test vectors summed within different intervals are orthogonal in the real averaged Hilbert space by the shared-probe bound, so project the same residual onto their orthogonal span. This counts all descendants without discarding outcomes.

Each binary digit d between B and n/4 is set for at least n/4 integers in 0,...,n−1 by counting full periods of 2d. Each nonzero such t has stopping probability ≥1/(4n). Thus expected deficit in either direction is Ω(√n log n). The UC1381 linear trial reports already attain O(√n log n), including the planned terminal, which the lower bound gave away for free. Expected duration lies between n/4 and n. Therefore full record Fisher loss per expected launch has order log(n)/√n. This result is local at the tracial point and concerns a first run. No protected quantum memory is required for achievability.

## Next dependency
Optimize the flip Gram bound for overlapping non-dyadic schedules. The unresolved obstruction is to control strong early probes using terminal loss for unrestricted decoders. Feedback, imperfect capture and a universal physical ceiling remain open.
