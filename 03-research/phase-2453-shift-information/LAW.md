# Equal shift norms, opposite consistency verdicts
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [ST2452](../phase-2452-shift-test/LAW.md) with vanishing contrast. Use its preassigned settings after the restricted preliminary block, capped continuum shell and independent pilot efficiency. All flags and misses count.

## SI2453A · CONDITIONAL · Access and statement
The channel records a classical output bit in a fixed known basis by a qubit effect E for one and I−E for zero. Label the less frequent effect on the mixed input by E. Put p=tr(E)/2 in (0,1/2]. Assume E≥κp I and I−E≥κ(1−p)I for fixed κ>0. Hence E≤2p I. Write g for ST2452's Frobenius shift norm and J=g²/p. Sequences may vary in angle and channel. For sufficiency allow a known lower design bound j≤J with Nj diverging. No exact channel parameters or efficiencies are supplied. For a specified sequence, bounds within a fixed factor suffice. The criterion for vanishing worst squared orbit risk is
    Nb² → ∞,   Mb² → ∞,   NJ → ∞.
Necessity holds even granting the channel. This concerns consistency, not a sharp risk equivalent.

## SI2453B · PROVED · Charged upper bound
Use only bit-one contributions to the two route contrasts in ST2452C, assigning zero otherwise. The bit-zero shift is the negative of the bit-one shift because the Gram entries of q_i and q_k are invariant under a common shift. The bit-one block thus has norm g/√2. Estimate its path matrix with identity and three Pauli readings. Each score has second moment ≤2p since the unconditional flag probability is bounded by the effect norm. The two empirical matrix errors therefore have total mean square O(p/N).

For L sampled shell coordinates (uniform fresh pair index among the first L), mean joint occupation P and pairing mass R, ST2452D gives LP≥R−L^(−2s). Its clipped least-squares estimate therefore costs
    R E|η̂−η|² ≤ C [L^(−2s)+ L^(2+2s)/(NJ)]
by splitting at R=2L^(−2s). Choose L of order (Nj)^(1/(2+4s)) for Nj≥1. Independent passive reconstruction of ηx with separately estimated pilot visibility as in ST2452E and AP2423F costs O(U+(Nb²)^(−4s/(8s+3))). Dividing by η̂ costs an additional O((Nj)^(−s/(1+2s))). This continuum construction uses no knowledge of p or g in the ratio. For arbitrary qubit outputs the original full tomography gives the same sufficient bound with j≤g² by bounded scores.

## SI2453C · PROVED · Loss comparison on every setting
Compare the [LC2451F](../phase-2451-lossy-counts/LAW.md) pair source at fixed t in [η₀,1) with its uniform vacuum-loss image at efficiency one, retaining identical pilots. In the first experiment move final thinning through passive output rotations to just after the controlled gate. In the second move source thinning through the input rotations to just before the gate. These are identical uniform vacuum splitters on the retained ports. Partial trace of discarded modes commutes with their own local loss. Vacuum ancillas are invariant.

Resolve the loss environment in the occupation basis immediately at the splitter, before any output rotation. For a fixed lost pattern with l lost left electrons the surviving left number ranges from zero to 2−l. Both experiments have the same unnormalized surviving electronic input matrix before attaching control vectors: in each occupation amplitude delete the lost subset and multiply by the same loss amplitudes and fermionic signs. In the first experiment attach q_(i+l) to surviving left number i, in the second attach q_i. This description extends by linearity to mixed inputs including drift. The pattern weights agree. For l=0 the two laws coincide. For l=1 the difference of bit-one coefficients on electronic blocks i,k is twice the corresponding bit-one entry of G, bounded by 2g. For l=2 only i=k=0 occurs and two adjacent diagonal differences telescope, bounded by 4g.

For any subsequent electronic output cell let M be its common probability ignoring the control, including the pattern. Indeed unmeasured control overlaps depend only on i−k. To bound the signed change relative to M one must allow destructive interference: M need not dominate the individual left-number blocks. The next step uses the explicit two passive branches.

## SI2453D · PROVED · Summed bound allowing dark cells
For l=1 or 2 purify the surviving pattern matrix. Let f_i be its left-number components after applying the square root of the electronic cell effect, with the purifying register retained. Put f=Σ f_i and h=Σ z^i f_i. Then M=(‖f‖²+‖h‖²)/2. The two joint amplitudes before control measurement are (f,h)/√2 and (f,z^l h)/√2. In general the elementary relative bound is |E₀₁| |z^l−1| M. For small angle this can exceed g, since cancellation in the shift is possible. Instead retain a second bound on the squared difference divided by M.

For l=1 put w=(z−1)E₀₁. The difference is Re(w⟨f,h⟩) using conjugate-linear first slot. By ST2452B, |Re w|≤2g and |w||z−1|≤8g (subtract adjacent rows or columns). Since h−f=(z−1)f₁,
    |difference| ≤ 2g ‖f‖² + 8g ‖f‖ ‖f₁‖.
For l=2, h=f and the telescoping diagonal estimate gives ≤4g M. Thus summing squared differences divided by M over cells and patterns costs O(g²): the sums of M and of ‖f₁‖² are each at most one by completeness, and ‖f‖²≤2M. Null cells carry zero change. Both joint bit probabilities in the second law are at least κp M and κ(1−p)M respectively. The summed chi-square is therefore O(J). Revealing the pattern can only strengthen this bound on distinguishability, by weighted Cauchy.

## SI2453E · PROVED · Necessity
For any fixed schedule cell KL is bounded by chi-square by log x≤x−1. All quantum outputs here are diagonal in the same basis, so reading their labels simulates even collective decoding. Conditional KL adds over the N trials by factoring the likelihood ratio, also for the preliminary decision since each conditional setting has the same bound. Pilots contribute zero. If NJ stays bounded on a subsequence, total KL stays bounded by some C. Affinity is at least exp(−C/2) by Jensen applied to the square root likelihood ratio, so TV≤√(1−exp(−C)) by Cauchy on square roots. Nearest-target testing forces a positive risk floor since the two amplitudes differ by (1−t)/2. The other two necessities follow from the known-efficiency U lower bounds and SC2450F's preliminary simulation. The argument permits all count cells, not just the proposed contrasts.

## SI2453F · NO-GO · Norm alone
At θ=π consider E=pI+rY with Pauli Y, r=N^(−2/3)/4. Take p=1/2 or p=2r. Both satisfy κ=1/2. The identity contribution cancels in G. The two off-diagonal entries per flag have modulus r because q₀ and q₁ are opposite X eigenstates and shifting interchanges them. Thus g²=4r² for both. With b fixed and M=N, NJ tends to zero for the balanced flag and diverges for the rare flag. Only the latter yields consistent reconstruction. This disproves a uniform consistency test based on g alone. Over unrestricted channels with specified norm floor g_min tending to zero, the full-score bound and the balanced family give the worst-case threshold N g_min²→∞ when the class permits θ=π and the other two budgets diverge (choose r=g_min/2, or positive order 1/N at zero floor).

## SI2453G · NUMERICAL · Checks
[Controls](checks/control.py) test the cancellation estimates and the two budgets on rational grids. No fitted data.
