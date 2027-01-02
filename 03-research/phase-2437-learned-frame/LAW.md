# Learning the fixed-law dichotomy from matched pilots
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [PD2436](../phase-2436-phase-dichotomy/LAW.md) without a known phase law. The learning procedure uses no oracle for a rank, null relation or phase distribution.

## LF2437A · CONDITIONAL · Trial budget
Keep the PC2435A model and its alignment-dominated regime U=o(V), X=Nb²→∞, V=X^(−q), q=4s/(8s+3). The phase law is fixed and unknown. Its draws are independent across trials and independent of the input. The four active orbitals of each RD2417A pilot pair can be passively rotated with the fifth empty orbital before the pulse, as for signals. Exact total charge and all output occupations are available. Allow pilot-dependent but not signal-dependent settings. Split M into three groups of comparable size for tomography, visibility and final phase correction. Assume known s and visibility floor b. All constants below may depend on the fixed phase law.

## LF2437B · PROVED · Tomography from pair sums
Fix a unit determinant w on five orbitals and let E be the PC2435B effect. Apply an independent fair relative sign to the occupied pair of the second pilot by rotating one orbital by π. This kills coherence between the two alternatives of total charge two even conditional on the replica phases. For any two determinants a,c on mutually orthogonal planes load the respective pilot orbitals into those planes. The unconditional probability of the exact w cell is (Q(a)+Q(c))/4, Q(a)=⟨a,Ea⟩. Vacuum and total four do not contribute.

For any target a complete its orbitals to a five-mode orthonormal basis. Use the cycle of index pairs 12,34,15,23,45, closing to 12. Neighbors are disjoint. If p_i is the corresponding neighbor probability, then Q(a)=2Σ_i (−1)^i p_i with i starting at zero. Thus W=10(−1)^i times the click indicator at a uniformly sampled edge is unbiased and bounded by ten. No count conditioning is used.

For each of the ten unordered pairs of distinct phase types choose coordinate determinants a,c of those types. They differ in l=1 or 2 occupied orbitals. Keep shared orbitals and replace each differing orbital by its normalized sum with the matched other orbital times exp(iφ), with ordering chosen so endpoints are a,c (a known orientation sign can be absorbed into c). Call the result a(φ). As φ runs over fifth roots in angle, the top harmonic in Q(a(φ)) is 2^(−l)⟨a,E c⟩, since only the two endpoints differ by l in phase degree. Choose w=a(0). Then ⟨a,E c⟩=2^(−l) G_ac by the phase decomposition, including cancellation of orientation signs. Thus 4^l exp(−ilφ) W, sampling φ uniformly and targeting a(φ), estimates the corresponding phase Gram entry with absolute value ≤160. Fill by Hermitian symmetry and unit diagonals. At most 250 edge and angle settings suffice, randomized within ten groups.

## LF2437C · PROVED · Stable range estimate at fixed law
Call the estimate Ĝ. For n pilots per entry, each real or imaginary mean has tail ≤2 exp(−n t²/(2·160²)) at error t by the bounded exponential argument of AR2418B. A union bound and operator norm ≤5 times maximum entry magnitude show that outside probability O(exp(−c M^(s/2))) the operator error is ≤ε=M^(−1/2+s/4), for large M. Set P̂ to the spectral projection above 2ε. If λ is the least positive eigenvalue of G, eventually λ>4ε. Rayleigh quotients on the range and kernel show that the retained rank is exactly rank G. With P the true range projection, ‖G(I−P̂)‖≤3ε since discarded eigenvalues lie in [−ε,2ε]. Hence ‖P(I−P̂)‖≤3ε/λ. Likewise ‖(I−P)P̂‖≤ε/(λ−ε) by inverting Ĝ on its retained range. Consequently ‖P−P̂‖≤5ε/λ. The procedure does not use λ.

## LF2437D · PROVED · Select without testing exact equalities
For a determinant and frame use PC2435B's K and L, with K̂ obtained by substituting Ĝ. Write J(P) for L computed with P instead of G. Then λJ(P)≤L≤5J(P). Also |K̂−K|≤ε because the map from type coefficients to the determinant components has norm at most one. The square roots of J(P) and J(P̂) differ by at most √2 ‖P−P̂‖ by the triangle inequality for the two projected coefficient vectors.

Put a_M=M^(−1/2+s/2). Maximize |K̂| subject to J(P̂)≤a_M². If infeasible or the maximum is below √a_M, use the passive scheme. Otherwise take a maximizing frame. These are compact optimizations over normalized determinants and frames. Finite sampled alphabets at each budget permit deterministic tie breaking. No efficient runtime is asserted.

On C's good event, for sufficiently large M every selected candidate has L≤20a_M². If S is finite, |K̂|≤√(20S) a_M+ε, so the procedure falls back. If S is infinite, PD2436 gives a fixed witness with L=0 and |K|=κ>0. Its estimated square-root contamination is at most 5√2 ε/λ=o(a_M), hence it qualifies. The selected frame then has |K|≥κ/2 eventually. This avoids unstable factorization of an approximately singular polynomial.

## LF2437E · PROVED · Cost fits inside M
In the witness case take D the floor of the minimum of N^(1/(4s+2)), X^(1/(6s+1)), (Mb²)^(1/(2s)). Then D^(−2s) is of order U. As U=o(V), eventually D^(−2s)<X^(−q), hence X<D^(4s+3/2). Also N≥D^(4s+2), so b²=X/N<D^(−1/2). Since Mb²≥D^(2s), M≥D^(2s+1/2). Consequently
    a_M²√D ≤ D^(1/2−(1−s)(2s+1/2)) ≤1
for 0<s<1/2. Thus the selected contamination contributes at most order D to the projected second moment O(D+LD^(3/2)) in PC2435D. Use independent matched pilots on the selected frame to rotate the cross argument as in JX2428E, and the separate RD2417C visibility group to divide amplitudes. The phase and visibility costs are O(1/(Mb²)) since the transfer is bounded below. Conditional on the first group all batches are fresh. The FM2424E proof therefore gives order U. On fallback AP2423F gives order V in the finite-S case. Clip the final vector to the unit ball, so bad tomography costs at most four times its failure probability, negligible even against U≥1/M. The same lower bounds apply by granting knowledge of the law.

In particular for the FM2424F example b=N^(−1/4), s=1/8, retaining the ideal signal order N^(−1/14) requires and suffices in order M=N^(4/7) in the witness case, by the RD2417E pilot lower bound and this construction. This is the total pilot order, not a lower bound on learning G in isolation.

## LF2437F · NO-GO · No uniform branch classification
Take PC2435F's locked law and mix in probability p of its independent law. For any p>0 the Gram is positive definite, whereas at p=0 there is an exact witness. Couple M pilot draws by using the same locked samples until any mixture flag occurs. Every pilot procedure then has record TV at most 1−(1−p)^M≤Mp. At p=1/(4M), maximum error for deciding the branch is at least 3/8 by binary testing. This forbids uniform exact branch identification, not a distribution-dependent risk bound or an oracle inequality for varying laws.

## LF2437G · NUMERICAL · Checks
[Exact checks](checks/control.py) verify the cycle, Fourier selection and budget powers. No laboratory performance or priority claim.
