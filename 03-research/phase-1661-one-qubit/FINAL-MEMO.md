# CLOSED · One quantum link
## Record check
[Screen](bibliography/). Reopen [1660 C](../phase-1660-separable-ceiling/FINAL-MEMO.md). Greedy matching and grids selected during analysis. Priority OPEN.

## PQ1661A · PROVED · A two-spin primitive
Two independent dual-rail qubits have transverse vectors vr and r with r=(x,y), first-copy phase visibility v in [0,1]. Project onto singlet and triplet. Report zero on singlet. In the triplet basis 00,(01+10)/√2,11 use five phase effects with vectors (1,exp(iφ),exp(2iφ))/√5 at fifth roots, reporting W=(4√2/3)(cos φ,sin φ). Fourier orthogonality gives completeness. The sum of adjacent lower off-diagonals in the triplet density is (1+v)(x+iy)/(2√2) by multiplying the qubit matrices. It is the complex first moment of the phase record (zero on singlet). Triplet mass is (3+v|r|²)/4 by the swap identity. Thus
    E W=2(1+v)r/3,    E |W|²=8/3+8v|r|²/9.

At v=1 this record is the central score and its trace 8/3 is optimal per direct pair. Indeed the state and derivatives commute with swap, so refine by sectors and rank one. Singlet has zero derivative. For normalized triplet vector (a,b,c), the central scores are expectations of summed Pauli spins. Their transverse square is 8|conj(a)b+conj(b)c|²≤16p(1−p), p=|b|². The conditional ensemble averages to I/3 at center so mean p=1/3. Jensen and triplet mass 3/4 give 8/3. Equality requires p=1/3 almost surely and equal aligned outer contributions, met by the phase vectors.

## PQ1661B · CONDITIONAL · Fixed adjacent pairs
Use the square and N=50000 of 1660. For the continuum experiment take [1655 D](../phase-1655-bank-law/FINAL-MEMO.md) with known t=.5, independent thinning, ideal Bell loads on success, vacuum fallback, nondestructive flags and perfect local decoding. Condition first on the ideal incident occupation pattern. Per use with probability a=c² use the Bell channel and otherwise fallback. A corrected spin is available on either Bell charge flag or successful vacuum transmission, total probability f=1/2−a/4. All branch weights are independent of r. The remaining Bell sector uses the balanced zero-point POVM of 1660 A with score length √5/3. Empty fallback reports zero. For each unpaired spin use a uniform X or Y measurement with signed axis report. These single scores have conditional mean equal to half their squared length times r by affine probabilities and isotropic second moment. Their average squared length is j=1/2+a/6. For a direct source instead set f=j=1 and skip all loading.

Fix consecutive disjoint pairs. Store a first spin for one interval with known visibility v, measuring it singly if the next spin is absent. If both spins occur replace their two single scores by W. Other singles are measured immediately. The pair sum has mean gr with
    H=j+f²/3,    g=H−(1−v)(f/2+f²/6).
Indeed two flags replace slope (1+v)/2 by 2(1+v)/3. Its raw second moment is bounded by
    2H + (j²/2+7f²/18)|r|².
Before replacement the cross coefficient is at most j²/2 by independence. On two flags the change is 2/3+v(8/9−1/2)|r|². Average the N/2 pair records divided by g and clip to the square. Subtract g²|r|² from the raw moment, maximize over 0≤|r|²≤2R² and multiply by 2/g² for N-scaled risk. Add 8NR²·10⁻¹⁶ for wrong continuum patterns as in 1656 (also charged conservatively for direct access).

[Exact bounds](experiments/local.txt) at c=.995, v=.999 give upper 5.831062 below the separable Bell lower 5.833543. For known imperfect capture the same lower applies since the conditional single-use Fisher coefficient averaged over flags is j≤2/3 by 1660 A and fallback erasure, then use 1660 B–C. For direct access with v=.90 the upper is 3.324100 versus direct separable lower 3.915048. This latter gain requires direct coherent access to both input spins in succession.

## PQ1661C · CONDITIONAL · Unknown capture, ideal one-step memory
Now assume v=1 and unknown stable c≥C. Match consecutive available spins greedily within each uninterrupted run. Never hold a spin longer than one step. Let M count matches and S sum the single squared lengths before replacement plus 2M/3. Conditional on branch labels the total report has mean Sr/2. Its summed variance is at most
    S−|r|² S²/(4N).
In fact each single of weight b subtracts b²/4 times |r|², and each pair subtracts 8/9 by A, exactly the same rule with two weights 4/3. Apply Cauchy across N sites.

If p_i is the chance of a pending spin after site i, p_0=0 and p_i=f(1−p_{i−1}). Hence E M=sum over i=1,...,N of f p_{i−1}, differing from N f²/(1+f) by a downward correction at most one by the alternating geometric series. Therefore E S/N lies between lo=j(C)+2f(C)²/[3(1+f(C))]−1/N and hi=.7, since the limiting expression has derivative 1/[6(1+f)²] in a. Greedy matching realizes the maximum on each run by pairing from its start. Changing one label changes M by at most one by deleting the incident edge, hence S by at most 5/3. Exposing independent labels sequentially gives orthogonal martingale differences each of conditional range ≤5/3, so Var S≤25N/36.

Normalize total report by Ng/2 with g=(lo+hi)/2. Conditional variance plus squared conditional bias yields scaled upper
    4[hi+2R²((25/36−lo²)/4+N(hi−g)²/4)]/g² + 8NR²·10⁻¹⁶.
At C=.99 this gives 5.763028 versus 5.833543, saving ≥1.2087 percent without capture pilots. The lower follows already at c=1. [Replay](experiments/local.txt).

With no pre-shared temporal entanglement, no simultaneous access to successive signals and only classical information otherwise crossing each cut, dimension one induces separable effects by 1660 B. Thus dimension two is minimal for strict improvement over the separable minimax risk in each stated experiment. The stored spin is a logical fixed-charge qubit, excluding local workspace and classical records. This does not match the 1659 collective risk, solve the Gaussian-bank comparison or establish feasible joint gates. Next bound the two-use Bell output optimum against stronger competitors. All gates OPEN.
