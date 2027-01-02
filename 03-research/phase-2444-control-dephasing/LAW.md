# Coherence and coupling enter through one statistical scale
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CC2443C–F](../phase-2443-coherent-control/LAW.md). A different loading is required in the upper bound below. No postselection without charging failures.

## CD2444A · CONDITIONAL · Model
Keep CC2443A, including four retained modes, exact passive rotations, one controlled phase per trial, independent fresh qubits, matched pilots and preassigned signal settings. Before any qubit measurement apply independent dephasing in the control basis, multiplying off-diagonal entries by known 0≤λ≤1 and preserving populations. No noise flag. The qubits may be stored collectively after this channel. Write u=sin²(θ/2), g=λ²u, X=Nb², p=2s/(4s+1), q=4s/(8s+3), U as in FM2424E, 0<s<1/2.

## CD2444B · PROVED · A basis adapted to both branches
Use the output determinant of two equal site superpositions, one per flavor. For each flavor the orbital pulled back through the identity and through the controlled phase has overlap modulus c=cos(θ/2). Absorb a known scalar phase in the second vector so the overlap is real nonnegative. Within flavor one choose j equal to its second vector and h along the first vector's orthogonal residual. Within flavor two choose k equal to its first vector and r along the second vector's orthogonal residual. For u>0 the two determinant vectors are now, up to known relative phase,
    w₀=√u hk+c jk,     w₁=c jk+√u jr.
Here concatenation means ordered wedge. Load the star into hk and the clique into jr. A known qubit phase compensates the relative determinant phase. Keep the joint event of the exact output determinant and the plus qubit outcome, assigning zero otherwise. Its electron effect in the selected pair sector is
    E=(w₀w₀*+w₁w₁*+λ w₀w₁*+λ w₁w₀*)/4.
The transfer entry ⟨hk,E jr⟩ is λu/4. Neither hj nor hr occurs at any λ. The only split component is jk. After averaging the five-phase settings the three populations hk,jr,jk have weights u/4,u/4,c²(1+λ)/2. Thus complete dephasing kills the useful entry, but partial dephasing never introduces a distinguished-orbital split event.

## CD2444C · PROVED · Refined split moment
Use the independent random star partner and clique wedge of FM2424D. For fixed unit lines let the squared probe overlaps be F and G on the respective coordinate spaces of dimensions D and L, with L comparable to D and clique orbital count m comparable to √D. Before division by transfer the DL-weighted filtered score has projected second moment at most
    (u/4)(3L+36D) + D²L² (6/D²)(64/(Lm)).
Indeed the same-rail terms are FM2424D. The jk event is bounded by the product of partner and first clique orbital occupations in the two independent copies conditional on rotations. Normal occupations do not depend on the replica phases. Independence of the random probes factors the weighted expectation, giving CP2419E's partner bound and PA2420C's clique orbital bound. This uses both occupations, not just the partner. Consequently for λu>0 the corrected projected moment is
    O(D/g + √D/(λ²u²)).
When g√D≥1 the second term is at most the first. Otherwise use the passive AP2423E score of moment O(D^(3/2)). The better design always gives O(D/(g+D^(−1/2))) up to absolute constants, including zero coupling.

## CD2444D · PROVED · Upper rate
The other batches of FM2424E need no qubit. Apply its dimension cutoffs and additionally cap D at the larger of X^(1/(4s+3/2)) and (Xg)^(1/(4s+1)). Then X(g+D^(−1/2))≥D^(4s+1), so the cross error after visibility correction is O(D^(−2s)) apart from the same pilot cost. Floors and small budgets are handled by zero estimation as before. The squared pairing orbit risk has upper order
    min(1,U+min(X^(−q),(Xg)^(−p))).
Use infinite reciprocals at zero. The readout uses a single fixed qubit basis after phase compensation, without collective processing.

## CD2444E · PROVED · Matching collective lower bound
Use the same diffuse alternatives and sign-mixture baseline as CC2443D. At any fixed electronic cell and rank-one unit qubit test, write the pure and completely dephased probabilities as P and B, and their respective baselines as P₀,B₀. The actual probability is λP+(1−λ)B. For every input P≤2B by the positive two-by-two block inequality (the magnitude of the off-diagonal contribution is bounded by the sum of the diagonal terms). This holds also on each direction-independent positive baseline component from CC2443D.

More explicitly let f_P,f_B be the contributions from the same incoherent diffuse pairs, split singles, single plus vacuum and vacuum sectors there, summed as appropriate for each cell. Then f_P≤2f_B. The pure direction-averaged squared sign change divided by f_P is bounded by C b²t₀⁴(D^(−3/2)+u/D) by CC2443D. The analogous bound divided by f_B for the dephased cell is C b²t₀⁴D^(−3/2): its two passive effects are mixed with the qubit test's diagonal weights, so apply weighted Cauchy to AP2423B–C. Null floors carry no change.

For λ≤1/2 the actual floor is at least f_B/2 and f_P/4. Bounding the squared sum by twice the sum of squares gives
    C b²t₀⁴(D^(−3/2)+λ²u/D).
For λ≥1/2 weighted Cauchy against the two weighted floors gives the same order since λ≤2λ². The floors are independent of the unknown signs. As in CC2443E the four-real-entry span makes the estimate simultaneous for direction-dependent qubit projectors with a bounded mean multiplier. The fidelity product test therefore bounds mean squared distinguishability by C X D^(−4s)(D^(−3/2)+g/D). Choose D a sufficiently large multiple of the maximum of one and the two additional cutoffs of D above. The sign test proves the matching second term. The U lower bound survives dephasing by data processing from CC2443E. This argument does not condition on a latent dephasing flag.

## CD2444F · PROVED · Threshold and limits
For s=1/8, b=N^(−1/4), M=N, θ=θ₀ N^(−α) and λ=λ₀ N^(−β) with positive fixed prefactors within range and nonnegative powers, the decay exponent is
    min(1/14, max(1/16, 1/12−(α+β)/3)).
Ideal order survives for α+β≤1/28. Passive order returns for α+β≥1/16. In particular every fixed nonzero residual coherence suffices at fixed nonzero angle in the asymptotic sense, with potentially large constants. Electronic counts alone remain unchanged by any trace-preserving local qubit channel after interaction. This law concerns the paired reconstruction task and the specified dephasing basis. Unknown calibration, relaxation, correlated memory noise and finite device budgets remain open.

## CD2444G · NUMERICAL · Controls
[Exact controls](checks/control.py) check the two branch vectors, the effect coefficients, scalar floor bounds and crossover exponents.
