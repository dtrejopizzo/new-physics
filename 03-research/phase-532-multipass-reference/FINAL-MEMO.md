# CLOSED · Pilot-free comparison of one and two uses

## Record check

[531-2](../phase-531-paired-clock-calibration/FINAL-MEMO.md) reopens with a repeatable unknown operation. [Search limits](bibliography/). Priority OPEN. Thresholds and schedules selected after design. This changes the experiment. A supplied unknown state alone does not provide repeatable access to the operation that prepared it.

## MPR1 · PROVED · Common unknown preparation cancels in the paired contrast

Use the [MAR](../phase-530-masked-arrival/FINAL-MEMO.md) normalized continuum cells |j,q〉 with d=256 and uniform hidden sector q. In each pair allow an arbitrary unknown positive trace-one d by d matrix R, possibly different on every pair. Within a shot independently draw q and embed R by |j〉 ↦ exp(ijβ_q)|j,q〉. Use independent copies of this preparation conditional on the pair nuisances. Apply the same unknown operation once or twice,

    Uθ |j,q〉 = exp(ijθ) |j,q〉.

This unitary extends by identity on the orthogonal complement, or by the corresponding constant multiplier on each whole spectral cell. The latter is stationary. We assume access to it, without claiming a causal synthesis of ideal spectral steps. The operation and compensated paths must preserve the common envelopes. The target is the phase increment per use. As in MAR1, uniform q cancels every off-diagonal time harmonic, while disjoint energy cells remove off-diagonals from energy intensity. Both bare densities are independent of θ for every R and pass count.

Inherit the PCC1 timing and loss conditions, including pre-coin nuisance choice, fresh order coin, randomized rounding, conditional rms bounds and isolated shots. The one-use joint flagged survival is 16/25, and the second traversal adds independent flagged survival 9/10. Thus 16/25 includes transmission through the first use. Require the two-use setting to have the same clock and path response except for those losses and phase increment. All slots keep failures as zero. Define

    H_k(R)=Σ_{j=0}^{d−1−k} R_{j+k,j},     1≤k≤64.

Its modulus is ≤1 by positivity and Cauchy–Schwarz on the two diagonal sums. Folding the sorted arrival as in MAR2 replaces the Fejér coefficient 1−k/d by H_k(R). Indeed the (j+k,j) term contributes R_{j+k,j} exp(ik(β_q+rθ−π(d−1)−δ(t−D))) for r uses, multiplied by the common squared envelope. Integrating the corrected kth grid harmonic selects exactly this index difference by disjoint support and the dL-point quadrature of PCC1.

For the unwindowed surviving angle observable with zero on loss the slot mean given its nuisances is therefore

    (16/25)(9/10)^(r−1) H_k(R) sinc(k/d) S_k exp(ik(rθ+δη)),
    S_k=Σ_b m_b exp(−ikβ_b).

Use X_k=Z_k(two) conjugate(Z_k(one)). Conditional independence and random order give the unwindowed mean given the past as exp(ikθ) times the real coefficient

    c_k=(16/25)²(9/10) sinc²(k/d) |S_k|²
          E[ |H_k(R)|² cos(kδ(η₂−η₁)) | past ].

Subscripts on η denote chronological slots. The formula retains any correlation of R with slot noise. The common complex preparation phase cancels, even when different harmonics have unrelated phases. To ensure c_k≥0 for arbitrary R impose the PCC1 differential rms bound 14 **also conditional on R**. Alternatively use the weaker unconditional PCC1 bound with the sign safeguard below. The finite-window change is ≤4b with b as in PCC1. This follows by convexity from the uniform second-moment estimate on all cell superpositions in MAR3.

## MPR2 · PROVED · Honest abstention and a non-abstaining regime

Use 30000 pairs and the same seven dyadic k as PCC2. If any sample mean modulus is below 0.057 abstain. Otherwise apply the nearest-root reconstruction. Under the conditional-on-R bound, the unknown average real contrasts are nonnegative. With probability at least 1−28 exp(−30000·0.024²/2), all empirical means differ from their respective unwindowed predictable averages by at most

    r₀=1.5·0.024+4b < 0.036272.

This is the bounded martingale estimate of PCC2, including all failures. A reported point of modulus ≥0.057 has its entire uncertainty disk seen from zero under half-angle at most arcsin(r₀/0.057)<0.7. The center of the true ray lies in that disk and is nonzero. Since 3·0.7<π, the PCC2 doubling argument yields error below 7/640 radians, inside π/256. The probability of reporting an incorrect arc is below 0.005. This is unconditional error control, not conditional coverage after selecting rare reports.

For guaranteed reporting on the same event, suppose for all seven k and all pairs

    |H_k(R)| ≥ 0.98(1−k/d).

This includes equal-amplitude pure vectors with arbitrary common linear phase and additional cell phase errors in [−0.1,0.1] radians. After removing the linear phase, each difference has cosine at least 1−0.2²/2. The [check](checks/passages.py) bounds every c_k below by 0.093896 using |S_k|≥1−2ρ, the conditional cosine bound and the PCC1 sinc estimate. Subtracting r₀ still clears the threshold. Thus with probability above 99.5 percent a correct report is issued. The [receipt](experiments/passages.txt) charges 60000 two-rail attempts, 90000 requested uses of the unknown operation, no known-angle pilot, and an independent reference electron per shot. The reference rail and the second traversal are still required resources.

## MPR3 · PROVED · Sign safeguard without conditioning on preparation

If only the unconditional differential rms bound given the past is available, the possible negative contribution to c_k must be charged. For real x, max(0,−cos x)≤x²/4: for |x|≤2 use cos x≥1−x²/2 and for larger arguments use 1≤x²/4. Hence c_k≥−(16/25)²(9/10)(kδ·14)²/4. For k=64 this bound alone does not protect the 0.057 threshold. Instead require the sample modulus to exceed r₀ plus this negative allowance as well as the original threshold. Then a negative or zero average cannot pass on the simultaneous event. This version guarantees honest abstention only. It does not inherit the numerical non-abstention claim.

## MPR4 · NO-GO · Three failure tests

A diagonal R is unchanged by every use. No receiver can guarantee a useful report uniformly over all preparations. With only opposite counts +1 and −1 and unknown common R, θ and θ+π are indistinguishable after conjugating R by Uπ, because both count changes cancel that conjugation. Consecutive counts avoid this alias. Finally an unknown additive phase χ on **each** traversal replaces Uθ by U_{θ+χ}. Opposite changes of θ and χ preserve all records for every count. Only the total increment is identifiable without an independent standard.

The next dependency is to derive the repeated spectral action and compensated paths in a causal electron model or bound their deviations. This result does not calibrate an arbitrary unknown source from copies, separate a per-pass systematic, or establish hardware feasibility.
