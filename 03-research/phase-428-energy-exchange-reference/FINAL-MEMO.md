# CLOSED · Exchange tomography using a randomized second electron

## Record check

[427-2](../phase-427-drift-identification/FINAL-MEMO.md) reopens with a different probe and coordinate measurement. [Search](bibliography/). Priority OPEN. Overlap measurements and tight tomography frames are background ideas. The four-cell law, linear variance comparison and error budgets below are derived here. No claim of novelty. The reference is an active preparation resource.

## EER1 · PROVED · Four periodic labels give a calibrated overlap

Use the EXI1 continuum bands and slots with β=4/9 and d=9/4, so the delay is dT and dβ=1. On each independent attempt draw an unknown three-band density ρ from any fixed law and choose a reference setting independently. Prepare the ordered wedge image of ρ⊗σ, where σ is the selected reference density in the delayed slot. Independence here means a product conditional on preparation variables, with no orbital entanglement beyond antisymmetry. The target is the unconditional mean of ρ in the frame of the prepared probes. One signal and one reference electron are spent on every attempt.

Measure both energies in a number-resolving detector, including two hits with the same label. Require full energy coverage and no time gate. Record j=floor(4d e_report) modulo four. Each reported energy has the same additive offset within the pair, arbitrary across trials and possibly correlated with the latent source. It is fixed before the quantum outcomes. Clock drift in a timestamp does not enter. For |offset|≤β/8 the three extended IRG1 bands suffice for coverage, using a global grid with cell width Δ/(4d)=Δ/9. A periodic label is a union of physical energy intervals, not a single energy bin. Unbounded offsets require correspondingly unbounded coverage.

For pure amplitudes a,b in the two slots, at energies e,e' in bands k,l the ordered density is

    |a_k b_l exp(2πide') − a_l b_k exp(2πide)|²/(2β²).

This follows by evaluating the normalized wedge. Randomly ordering an unordered pair gives this same symmetric law. In each band the phase d e_report traverses one entire turn. Every label has length β/4 and the cell mean of exp(2πide) is a common offset phase times exp(2πi(j+1/2)/4) times s=sinc(π/4). Thus the common phase cancels in the interference term. Summing the cross coefficients over k,l gives |⟨a,b⟩|². Extend by mixtures to obtain the exact ordered probability

    Pr(j,l | ρ,σ) = [1 − s² tr(ρσ) cos(π(j−l)/2)]/16.

The order-free statistic Y=−(π²/4)cos(π(j−l)/2) has conditional mean tr(ρσ) and constant second moment π⁴/32, since s²=8/π² and the four cosines are 1,0,−1,0. The formula holds pointwise before averaging arbitrary common shifts. No energy origin estimate is needed. Independent differential errors, uncertainty of dβ, or loss of double hits do not cancel by this identity.

## EER2 · PROVED · Full mean reconstruction and a sharp linear cost

Choose uniformly among the twelve projectors P onto (|i⟩+ζ|j⟩)/√2 for i<j in {0,1,2} and ζ in {1,−1,i,−i}. Set D_P=12(P−I/3). Return I/3 plus the sample mean of Y D_P, projected in Hilbert–Schmidt norm onto densities. For each Hermitian X,

    E_P D_P tr(PX) = X−I tr(X)/3,    ||D_P||²=96.

Indeed opposite signs cancel the diagonal/off-diagonal terms. On one pair the four signs isolate its two real coherence coordinates by differences. For the diagonal, each participating pair contributes its population sum times the vector with entries 2 on the pair and −4 outside, divided by six. Summing gives the centered diagonal. The [check](checks/) tests every real basis direction. Thus with exact probes the estimator before projection is unbiased, even when the signal varies. Its squared risk at n retained pairs equals [96π⁴/32−||Eρ−I/3||²]/n by independence.

The factor 96 is minimal among single-record homogeneous linear inverses Y D_σ plus a fixed intercept, with arbitrary randomized density probes independent of the source, fixed trace-one raw outputs and unbiasedness for all states. On the eight-dimensional traceless space the identity must be the average of the rank-one maps D_σ ⊗ (σ−I/3). Taking its operator trace and applying Cauchy gives 8² ≤ E||D_σ||² E||σ−I/3||² ≤ (2/3) E||D_σ||². This proves the sharp cost for the uncentered second moment in this class. It is not a general minimax theorem for nonlinear estimators, different records or additional controls.

## EER3 · PROVED · Finite imperfections at 100000 electrons

Assume iid attempts and constant independent uniform detection efficiencies ≥.8 per electron, so double detection is independent of the latent variables. Assume the actual delayed density is within trace distance τ (half trace norm) of its chosen P each time. Permit the recorded pair of labels to differ from the ideal pair with probability ≤q conditional on each chosen setting and detection. This bound permits correlated errors. The ideal mean response changes by at most τ by testing the traceless difference with the effect ρ. With B=π²/4 each setting bias is therefore at most τ+2Bq and the second moment at most B²(1/2+q). The frame identity gives E_P ⟨D_P,X⟩²=12 for unit traceless X. By duality and Cauchy the squared matrix bias is at most 12(τ+2Bq)².

Use the first n=30000 double detections in 50000 attempts or I/3 if insufficient. The XSC3 count argument gives failure probability ≤exp(−60), since the mean is at least 32000. Conditional on success the retained marks are iid. Nonexpansiveness and squared diameter two give the absolute mean-density risk bound

    96 B²(1/2+q)/n + 12(τ+2Bq)² + 2 exp(−60).

The [receipt](experiments/reference.txt) gives ≤.009757 for exact probes and labels, ≤.012455 for τ=.01 and q=.001, and an inconclusive .128487 against .125 for τ=.05 and q=.01. These are sufficient conditions. Probe preparation accuracy, the detector error envelope and isolation between attempts have not been validated in hardware. The fixed delay and relative phase scale are trusted. A changing input distribution correlated with setting choice is not covered.

## EER4 · NO-GO · Which resource removes the earlier obstruction?

With two identical copies, the folded record measures only purity. Even full direct energy records are invariant under simultaneous conjugation by a common diagonal band unitary since it contributes only an outcome phase to each determinant row. Diagonal probes preserve the same invariance for the unknown signal. The TBL2 pure pair is related by such a unitary and has squared orbit distance one. Hence these energy-only controls have minimax squared orbit risk ≥1/4 on the pair by the triangle inequality, at any sample size. The coherent probes break that invariance. If every prepared probe can have an unknown common diagonal rotation, rotating the unknown state as well restores the ambiguity. This lower bound does not cover all signal-subspace measurements.

DRI3 concerned repeated unknown copies and bounded-time bins. Here the response is linear in the unknown state, uses energy-only coincidences and spends half the electrons on a coherent reference. The result is a different experiment. It does not estimate the conditional trajectory or establish universal uncertainty reformulation.

## OPEN

Can realistic finite temporal capture preserve the folded energy law without assuming an ideal energy PVM and isolated pairs? Quantify a joint time-frequency instrument and the effect of finite reference coherence.
