# CLOSED · An unknown complex gain in a single shot ledger

## Record check

[Design](DESIGN.md), [prior work](bibliography/), [PC1](../phase-089-phase-cycled-risk/FINAL-MEMO.md), [BCD1–2](../phase-109-branch-channel-disk/FINAL-MEMO.md), [CPS1–3](../phase-110-causal-phase-swap/FINAL-MEMO.md). This replaces the alternative's uniform closeness to an ideal apparatus by a response class. It requires trusted signal axes under the null and does not validate them from the same data.

## WGC1 · PROVED · A comparator from branch information

Keep the controlled bath model with initially independent bath. Denote the discarded coherence by d=ω(U). Suppose the measured branch score b uses trusted Z and a bounded bath report in [−1,1]. Then

    |d|² ≤ 1−b².

Indeed in a vector representation the two bath branch vectors ξ,Uξ have overlap d. For any contraction report represented by a Hermitian observable, b is half its difference of branch expectations. The difference of the two unit-vector projections has eigenvalues ±sqrt(1−|d|²) on their span (zero in the coincident case), giving the bound. The representation follows directly by completing bath operators in the inner product ω(A*B) modulo null vectors. This remains valid with classical noise on the bath report. It compares ordinary discarded coherence to the branch score, unlike the corrected score in BCD1. It would not apply to a branch report that received the signal outcome.

## WGC2 · CONDITIONAL · Joint test and calibration

Use independent repetitions of a stationary channel, trusted isolated standards of radius R=1/9, and accurate source quarter-turns on all unknown inputs. In setting A return the product of the reported bath sign and the selected planar signal parity. Its two coordinate means are an affine vector a+Lw by linearity. The bath response is the same for the two signal axes. Randomize the source and parity directions together through the four quarter-turns as in PC1, undoing the output coordinate sign. This averages L to a complex scalar G and cancels a. The modulus is at most one by the full disk sign law. Assume Re G≥0.90 and branch score b≥0.94, both unknown. The CPS1 ideal point belongs to this class. A fixed small extra phase on the signal changes G continuously without changing b. The floors are design assumptions, not inferred confidence bounds.

For 25000 test shots use the CPS2 random setting probabilities. Generate the private standard as σR along a uniformly selected X or Y axis with independent fair σ. In A use that axis and multiply the product by σ. This signed sign has mean R Re G. In B return the usual branch score. Under any common parent fixed before the choices, BCD1 applies for each orientation separately and the B expectation averaged over σ is the same center score. Thus the average score under the null is at most 0.219 even with memory. This assumes ideal trusted axes and no leakage of the private labels. Under the alternative it is at least 0.268. Reject above 0.244. Each conditional Hoeffding probability is below 0.001 by the [check](checks/). All trials count even if the A subset is unusually small.

Use the first 19000 A scores divided by R in their sample mean to estimate Re G. If too few occur set the final estimate of w to zero. This shortage has probability at most exp(−80) by the independent setting coins. In a separate 22000 shots use the same private standard with the output axis rotated forward by a quarter-turn (including its sign) to estimate Im G. The mean divided by R is unbiased because averaging the four signed rotations extracts the antisymmetric coefficient. Conditional on the setting schedule with sufficient A shots, the two raw estimates have total squared error in expectation at most

    (1/19000+1/22000)/R².

Project this complex estimate onto the closed intersection of the unit disk and Re z≥0.90, giving H. Projection cannot increase distance to G. This uses the prior response floor explicitly. No conditioning on passing the test is allowed.

## WGC3 · CONDITIONAL · Joint budget and matched comparison

The remaining 53000 shots estimate both coordinates of G w using 26500 independent phase-cycled signs each. Their combined sample mean M has total variance at most 4/53000. Output the projection of M/H to |w|²≤1/72. Independence of M and the calibration blocks and the zero mean of M−G w bound unconditional worst risk by

    [4/53000+(1/19000+1/22000)/(72 R²)]/0.90² + exp(−80)/72
      < 230 per million.

No bright calibration or extra inference shots enter. WGC1 and the SBC3 prior bound put worst risk for the nominal post-interaction signal alone above 274 per million even giving it the exact channel, every adaptive single-copy POVM and all 100000 shots. This bound assumes the only surviving parameter-bearing signal is the controlled disk after discarding the bath. It leaves arbitrary collective receivers and bypass strategies open.

Without a scale standard or a physical gain constraint the means alone cannot determine w. For instance positive real gains 1 and 0.90 with respective real inputs 0.09 and 0.10 give identical coordinate sign laws. Random tags do not by themselves remove that ambiguity.

## Remaining dependency

The inference separation and failure of the common parent are distinct conclusions about the same apparatus. It remains possible that a simulated phase record is equally useful for reconstruction. Establish what can be certified about the response floors from independent physical controls and compare against strategies that do not deliberately dephase the signal. No hardware or priority closure.
