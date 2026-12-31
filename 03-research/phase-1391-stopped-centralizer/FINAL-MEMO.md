# CLOSED · Coherent duration under arbitrary classical stopping
## Record check
[Coverage](bibliography/). DERIVED. Reopen [AR1390](../phase-1390-adaptive-resets/FINAL-MEMO.md) with sign feedback. The conclusion below concerns size-biased duration. It does not assert the earlier E√T inequality for unrestricted stopping.

## SC1391A · PROVED · Stopped spectral moments
Use [CD1368](../phase-1368-centralizer-depth/FINAL-MEMO.md). Let ω be a faithful normal state on an accessible von Neumann algebra, X,Y bounded centered self-adjoint unit-second-moment scores in its centralizer, C=i[X,Y] nonzero. Directions act by Re ω(EX) and Re ω(EY) on effects. No ambient trace or gap is required. For any bounded positive integer causal stopping time T of a collective instrument on fresh product copies, write A_b for its length-b stop effect. It acts on the first b copies, and the effects extended by identities sum to I. Write m=E T and v=E T². For any bounded centered self-adjoint centralizer element W and prefix sum W_b,

Σ_b ω_b(A_b W_b²)=m ω(W²),    Σ_b ω_b(A_b W_b⁴)≤K_W v.

Indeed on the commuting spectral algebra of all W copies, B↦ω_b(A_b B) is positive by centralizer cyclicity and bounded above by ω_b on positives. Its density a_b against the iid spectral law depends only on the prefix and Σ a_b=1 almost surely by completeness. A single independent uniform variable stopping when cumulative mass first reaches it realizes these joint weights. This classical representation is used separately for each W. No joint law for incompatible scores is assumed.

Let S be that centered walk and M its maximum absolute value through stopping. The second moment identity follows by expanding increments and conditioning on survival before each draw. For the fourth, expansion of the conditional drift gives 6ω(W²)S²+4ω(W³)S+ω(W⁴) at the preceding value S. Hence F=E S_T⁴≤K E[T(1+M²)]≤K(m+√(v E M⁴)). At first crossing of λ, conditional Jensen for the stopped martingale gives λ Pr(M≥λ)≤E[|S_T|1_{M≥λ}]. Integrating against 4λ² and applying Hölder gives E M⁴≤(4/3)⁴ F. Solving the quadratic in √F proves the bound since m≤v. All horizons are finite and constants independent of horizon.

## SC1391B · PROVED · Information versus duration
Let l=2m−F_X−F_Y for the complete classical segment record including duration. Then for a constant c>0 depending only on the reference and scores,

l ≥ c m^(3/2)/√v.

For refined effects E_j at length b use positive functionals τ_j(B)=ω_b(E_j B) on the product centralizer. The scores x_j,y_j are their normalized expectations of X_b,Y_b. Thus l=Σ_j τ_j(U²+V²) for U=X_b−x_j, V=Y_b−y_j by A. Finite partitions including duration suffice: bounded classical scores at a bounded horizon are approximated in mean square by common simple partitions.

Take α=ε√(m/v) and H_b=sin(α C_b). Since ω(C)=0, part A and u sin u≥u²−u⁴/6 give

Σ_b ω_b(A_b H_b C_b) ≥ α m ω(C²)−α³ K_C v/6 ≥ α m ω(C²)/2

for fixed sufficiently small ε>0. Faithfulness ensures strict positivity. Expand H_b[U,V] as in AR1390A. Cauchy in the positive functionals bounds the display by l+√(l R), with R the summed stopped expectations of [H_b,W_b][H_b,W_b]* for W=X,Y.

For either sign, [exp(±iα C_b),W_b] equals the conjugation difference times the unitary on the right. By independent tensor factors that difference is ±α D_b plus an operator of norm ≤bα² ||[C,[C,W]]||/2 by Taylor integration, D=i[C,W] centered and self-adjoint in the centralizer. Squaring against the adjoint costs at most twice each square. The sine combination satisfies the same bound by convexity. Thus A gives R≤K(α²m+α⁴v)≤K'α²m. Divide by αm and put z=l/(αm). Then ω(C²)/2≤z+√(K'α z), forcing z bounded below since α≤ε. This proves the claim. For constant duration the order matches CD1368B. Rare long segments can weaken the bound, which is why controlling the second moment matters.

## SC1391C · PROVED · Arbitrary complete resets
For deterministic total length t partitioned by adaptive complete classical resets let T_j be the successive segment lengths, padded by zeros after termination. Only classical information crosses each boundary. Conditional on prior records fresh copies obey the same experiment. Classical score increments are conditionally centered, so Fisher information adds in expectation. Refine to keep all classical labels if necessary. Applying B conditionally and Jensen to u↦u^(−1/2) with weights proportional to conditional means yields

2t−F_X−F_Y ≥ c t^(3/2) / √(E Σ_j T_j²).

Indeed the weighted average of conditional second moments divided by conditional means is E Σ T_j²/t. Zero means are omitted. Thus loss ≤K√t implies E max_j T_j ≥ (c/K)² t by Σ T_j²≤t max T_j. With a=min(1,(c/K)²), probability of some length at least at/2 is ≥a/2 by boundedness. This forces a long stretch without complete reset, not a lower bound on entanglement at every instant.

## SC1391D · PROVED · Clock application and limits
In AR1390 allow decisions based on transverse signs too. Select an early horizon t≥n/2 with summed deficit O(√n) as in AR1390B. Part C now supplies the long segment without any Y-diagonal restriction. The rest of AR1390B–C applies: a deterministic interval of linear size has constant chance to avoid resets, expected pair count until its first reset is O(D²), and a deterministic block of length Ω(n/D²) has constant chance of no probe or reset unless D already exceeds order √n. On Z eigenstrings even sign-controlled timing before the first intervention uses only independent fair signs and past history. The dimension test therefore still yields D=Ω(n^(1/8)). CU1388 attains the leading qubit coefficient 1/8. Here decisions may change timing and classical controls while retaining the diagonal couplings, paired nonselective shift law and complete resets specified in AR1390. Partial coherent recentering remains open.

The spectral proof requires centralizer membership in the accessible algebra. It does not extend by assertion to arbitrary type III scores, interacting inputs or coherent memory at a purported reset. Next test whether approximate measure-and-prepare boundaries admit a stability version with explicit cumulative error.
