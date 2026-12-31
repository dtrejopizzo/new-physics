# CLOSED · A realized-path certificate without postselection

## Record check

[583-1](../phase-583-adaptive-area/FINAL-MEMO.md) reopens with an area monitor. [Search limits](bibliography/README.md). Thresholds, noise and outage allocations chosen after design. No priority claim.

## OAM1 · PROVED · Completion on viable prefixes

Keep the [ATA](../phase-583-adaptive-area/FINAL-MEMO.md) architecture with immutable transcripts and fixed classical seeds. Let G be any subset of leaves whose actual area vectors have branchwise clock fits at radius 90·10⁻⁹. Only on these leaves retain the original pass event. All other leaves are alarms, including missing records. We need no area accuracy on paths outside G. Uniform structural hypotheses on timing, spatial propagation, carrier tracking, pulse bounds and other controlled errors still apply everywhere.

In the extended energy-diagonal reference keep every node with at least one descendant in G. At the first absent child choose a witness leaf through its parent and copy the remaining area sequence of that witness throughout the absent subtree. If G is empty use nominal areas everywhere. This defines predictable phases at every node because each copied sequence is fixed upon entering the subtree. Every completed path has a fit: it is either retained or agrees in areas with its witness, including the common parent pulse. No such completion must be physically executed.

At each retained transcript all exact Fourier rows and actual idealized phases agree with the completed tree. Thus the extended full-time accepted probability restricted to G is bounded by that of the completion. For clean power the same domination holds for **failure of the original terminal/bin test restricted to G**, including no click, since its positive transcript contributions also agree. It does not bound rejection of the complement. This distinction is necessary even for an empty G.

For clarity, apply this completion only after the TPC comparison to the actual extended schedule. In LDW2 replace the full-time effect by its restriction to G, still momentum diagonal with the same high-energy ceiling. Telescope other gate errors on the actual extended tree before comparing ideal rows. For finite-time clean power project the failure dilation onto G before the amplitude triangle inequalities. Both projections are contractions. Consequently all ATA3 bounds apply to the respective restricted events. Entrance, exit and other mandatory alarms remain charged as before. The PSC loss lower bound applies to the total alarm including rejection under the same uniform survival assumptions. Neither survival nor time acceptance is divided out.

## OAM2 · CONDITIONAL · A classical readout contract

Run to completion. On each of the 58 executed slots read a stored analog integral of the actual extra coefficient, after subtraction of its nominal area. Do not feed these auxiliary readings back to the controller. Assume a noninvasive classical tap with no electron dependence conditional on the realized control history. For each slot average 64 readings with common absolute bias at most 5·10⁻⁹ including integration, storage, subtraction and quantization. Each centered innovation has conditional moment generating function ≤exp(λ²σ²/2) for all real λ with σ=2·10⁻⁸ given past readings and the control path. Shared systematic errors cannot be counted as innovations.

Iteration and exponential Markov at λ=2·10⁻⁸/σ² for the sum, and its negative, give a two-sided per-slot bound 2 exp(−32) at mean deviation 2·10⁻⁸. On the realized shot, except with probability p≤116 exp(−32), the maximum area estimation error is ≤25·10⁻⁹. No union over unobserved histories is needed. Apply the [DAR1](../phase-582-differential-area/FINAL-MEMO.md) interval intersection to measured offsets at radius 65·10⁻⁹, including the clock interval. Reject on empty intersection or missing data. The optimized residual is 1-Lipschitz in the maximum norm by using any fit as a competitor in both directions. On accurate records every pass therefore has true residual ≤90·10⁻⁹ and true residual ≤40·10⁻⁹ guarantees acceptance for complete records.

For soundness take G to be the true outer set. Observed pass exceeds the restricted pass by at most p in probability. For clean power the observed alarm is contained in original failure on G, plus missing data or true residual above the inner threshold, plus reading error. Require the middle event on the actual benchmark path with probability ≤8·10⁻⁹ per attempt conditional on previous attempts, counting only additional outages beyond already charged faults. This is a yield assumption, not established by the monitor. A permanently rejecting controller demonstrates why it cannot be dropped.

## OAM3 · CONDITIONAL · Fixed-sample accounting

Under [PSC](../phase-570-passive-spin-carry/FINAL-MEMO.md) and [HMA2](../phase-568-heralded-memory-audit/FINAL-MEMO.md), write a=0.988·0.00032. The [exact check](checks/monitor.py) verifies survival times (a−10⁻¹²) exceeds 0.014² and 0.99(0.014−0.00005)²−p exceeds 0.60a before technical discrepancy. The clean ceiling including pulse, technical, missed-fault, yield and readout allowances is below 497779·10⁻¹². Thus both HMA2 error bounds remain below 0.005 with the inherited pilot and direct contracts.

The [receipt](experiments/monitor.txt) charges 3712 auxiliary scalar conversions per spectral shot, 148480000 over 40000 such shots within the existing 100000 electron attempts. Buffering 58 integrals allows later readout if storage drift fits the bias. No extra electron samples are allowed in this example. A command log alone cannot satisfy this contract without a transfer bound: identical commands with nominal response or the doubled lowest slot of DAR3 produce the same log but different true fits (the last area changes by 2π/B, with clock correction at most 10⁻⁷ times that area). At the largest slot the allowed bias relative to nominal area is about 1.16·10⁻²⁰, since A_1=2π·2^57/2^21. No hardware reaching this accuracy has been established.

## OPEN

Can a physically coupled differential monitor avoid absolute large-area metrology, or does estimating the effective electron coupling itself impose an information or backaction cost? Distinguish reference drift from transfer mismatch and include calibration resources.
