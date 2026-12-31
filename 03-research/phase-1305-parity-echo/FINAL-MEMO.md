# CLOSED · Charge noise during parity extraction

## Record check

[Scope and source](bibliography/). CP1304D priced a schedule independently of its gain. This phase takes a stress point from charge-qubit measurements, then changes the circuit. Constants chosen during analysis. Theoretical results DERIVED. No device performance or priority claim.

## PE1305A · CITED · Experimental input

MacQuarrie et al., [Discussion, opening paragraph](https://www.nature.com/articles/s41534-020-00314-w), report a 74 ps conditional π rotation and a control-qubit idle dephasing time T₂* of 80 ± 20 ps. Neither number is a measured duration or coherence time for a six-rail, sixteen-path parity instrument. The endpoints of the quoted uncertainty are not hard bounds.

## PE1305B · NO-GO · A conditional risk obstruction

Assume a diagonal gate of duration τ. During that interval the six stored register modes acquire random phases δ_j τ with independent centered Gaussian angular frequencies of variance 2/T₂*², constant within one run and redrawn independently across runs, inaccessible to the receiver. This convention gives the one-rail characteristic function exp(−(τ/T₂*)²) by Gaussian integration. The independence model and mapping from a qubit to rail noise are hypotheses. Take ideal capture and a noiseless pointer to favor the design. Noise commutes with the parity interaction, so may be moved before it. Every complementary transition differs on all six rails. Its radius becomes rλ with λ=exp(−6(τ/T₂*)²). Global common phase noise instead cancels identically on fixed particle number.

Even with arbitrary adaptive single-copy measurements after this noise, the average squared chord risk of SI1300A at r=.3 is at least

1/(1+N r² λ²/100).

Indeed the proof of AR1302A uses v_j≤1 for unrestricted rank-one effects, giving per-shot Fisher trace ≤r²λ². Refinement, conditional score addition and circular integration give the bound as in AR1302B. Free classical knowledge of the schedule and independent calibration cannot supply information about the unknown phases. This assumes no measurement before noise or independent probe of its realization.

At N=98000, beating the ideal passive comparison floor 1/226 requires λ>sqrt(225/882). Consequently τ/T₂* must be below sqrt(log(882/225)/12), less than .34. At the illustrative τ=74 ps and T₂*=100 ps even λ<.038 and the risk floor exceeds .43. Thus this unprotected stress model cannot meet the CP1304C comparison. This does not establish superiority of passive readout on equally noisy hardware. For the stronger sufficient amplitude condition λ≥.99 alone, τ/T₂*≤sqrt(−log(.99)/6)<.041 is needed. Taking the 100 ps illustration gives less than 4.1 ps. These are separate necessary tests for distinct targets.

## PE1305C · PROVED · A joint permutation echo

Allow arbitrary static diagonal offsets on six register rails and sixteen pointer paths. Suppose that during dwell intervals only these offsets and the diagonal parity Hamiltonian act, and that the latter can be reprogrammed in permuted coordinates. First treat permutations as instantaneous. Partition normalized time [0,1] by the union of the endpoints i/6 and j/16. On each open interval use cumulative cyclic shifts floor(6u) and floor(16u) on register and pointer respectively. Implement successive permutation differences and restore the initial frame at the end. Use second quantization of the permutations so all fermionic signs unwind. In the laboratory conjugate the intended gate by the current cumulative permutation. Thus in the moving frame the intended generator is unchanged and all dwell generators commute.

Each logical rail spends exactly 1/6 of the dwell time on each physical rail and each pointer path spends 1/16 on each physical path. The integrated unwanted term is therefore proportional to total number in each subsystem and contributes only a scalar on the three-plus-one sector. The argument also works separately on every fixed-number sector. The cancellation holds sample by sample for arbitrarily large static diagonal offsets. It need not hold for noncommuting bath operators or within-run changes.

Twenty dwell intervals are sufficient and necessary for uniform exposure on both arrays by piecewise constant permutations. For necessity track one logical path of each array. Their joint occupation times form a nonnegative 6 by 16 matrix with row sums 1/6 and column sums 1/16. Every connected component of its bipartite support has equal row and column mass, hence contains at least three rows and eight columns. There are at most two components. At least 22−2 edges are required, each needing a distinct dwell. The union partition has 6+16−gcd(6,16)=20 intervals. Uniform exposure itself is necessary for cancelling arbitrary static diagonal offsets as scalars on every input of these sectors: comparing register words differing by a single exchange forces equal exposure vectors for all logical rails, and similarly for pointer paths. The lower bound does not cover continuous rotations or protected subspaces smaller than the entire sector.

## PE1305D · PROVED · Finite switches and the joint budget

Replace instantaneous changes by 19 transitions and one final reset, each of duration d, with the gate off. Let τ denote total dwell duration. In each interval of fractional length h use area hH for CP1304A's conjugated generator with a sine-squared envelope. Total area is H in the moving frame. Since h≥1/48 and ‖H‖≤2π, peak angular norm ≤4π/τ and peak derivative ≤192π²/τ². Each transition is a passive permutation with logarithm norm ≤7π on the whole register and one pointer by CP1304D, so d≥τ_gate(7π) suffices under that phase's caps. The full sufficient serial timing inequality becomes

2τ_gate(24π/5+.12)+τ_gate(7π)+τ_gate(π)+τ+20d+T_extra ≤ T₀/49.

Here τ_gate(B)=max(2B/M,√(2πB/J)). The dwell duration must also obey the above peak and derivative bounds. Extra cost includes reprogramming latency. This counts physical permutations, not classical relabeling.

Let B_sw bound the expected operator norm of the static offset generator during each switch. Let η bound expected integrated norm of all additional perturbations including noncommuting cross-talk relative to the static dwell model, after moving the trusted masks to the input. Duhamel comparison with the idealization of noise-free switches and exact static dwell cancellation gives mean unitary distance ≤20d B_sw+η. The resulting complex score response error is ≤2(20d B_sw+η) by dilation. Thus 20d B_sw+η≤.0035 suffices for the CP1304C gate error allowance. This does not by itself ensure the interleaved drift bound. For six Gaussian rails and noiseless pointer, B_sw≤6√2/T₂* by summing absolute frequencies and using rms. With η=0 the deliberately conservative choice d=T₂*/50000 meets the allowance. At T₂*=100 ps this is 2 fs. This is a sufficient value, not a measured limit or a necessary speed.

The original illustrative caps M T₀=12000 already make the 20 prescribed full-duration slots of CP1304D's worst-case synthesis too costly: 20·14π/12000>1/49. Therefore the old sufficient schedule cannot simply absorb this echo. This failure concerns a particular conservative compilation. A faster implementation requires separate analysis.

## OPEN

Find finite-duration controls that cancel noise during the switches or encode against common charge fluctuations. Measure correlated noise and actual coupling limits before claiming a realizable receiver. No universal device exclusion follows.
