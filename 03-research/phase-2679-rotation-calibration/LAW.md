# A paid phase standard for two-electron tomography
## Record check
[GS comparison](bibliography/), [disk and aperture](../phase-2678-complement-disk/LAW.md), [earlier drift control](../phase-2658-passive-contrast/LAW.md). Route 2631-6 treats a gauge pair. Here the source has fixed total charge. Reopen 2678 with a noisy reference, unknown fixed affine response and priced calibration. Priority open.

## RC2679A · CONDITIONAL · Experiment
Use CD2678A–D with b=0.1, WT=2000. Write z=v₁+i v₂. A trusted phase on the first input orbital implements z↦iz up to choice of phase sign: each complementary coherence changes occupation of that orbital by one, and conjugating G₀ rotates its first Majorana. Apply k quarter turns before the window. Grant these to passive competitors too (absorbed into their full-line modes). One fixed paired setting reports a sign of mean c+Re(a z) for unrotated input, |a|≥g>0. The form follows by linearity for any fixed device and independent common spectator. Positivity throughout the unit disk gives |a|≤1. Independent trials, no postselection. Calibration copies have unknown common coordinate w with |w−1|≤ε and |w|≤1, same spectator and controls. Each standard consumes one trial. The floor and standard tolerance are assumed engineering guarantees, not inferred from these data.

## RC2679B · PROVED · Sharp passive center trace
For full-line passive modes, let w₀ be the squared projected wedge norm in CD2678C. Center word probabilities dominate w₀ times (1,2,2,1)/6 in order 00,10,01,11. To see this, rotate the counted pair to diagonalize its signal Gram, with eigenvalues λ₁,λ₂. Each rotated mode mixes one signal and one spectator mode with weights λ_i and 1−λ_i, with orthogonal partners within each list. Pad unused directions at endpoints. The two signal modes at center have diagonal occupation law (1,2,2,1)/6 by the uniform two-particle mixture. The reduced spectator pair may have coherence.

In the rotated basis each diagonal output probability is a mixture over selecting signal or spectator independently per row with those weights: terms exchanging signal occupation vanish by diagonality. In particular both signal choices give weight λ₁λ₂=w₀. For the one-particle block one must also control coherence before rotating back. Its off-diagonal is the one-body coherence, equal up to convention to sqrt((1−λ₁)(1−λ₂)) times the spectator coherence. Equivalently the reduced output is obtained from the spectator pair by mixing with the diagonal signal. The diagonal mixture argument alone does not imply a positive residual block.

For spectator probabilities p₁₀,p₀₁ the residual 10 diagonal is at least

    p₁₀ [(1−λ₁)(1−λ₂)+λ₁(1−λ₂)/2+(1−λ₁)λ₂/2]
    = p₁₀ [1−(λ₁+λ₂)/2].

The analogous lower bound holds for 01 with p₀₁. Their product dominates the squared coherence by arithmetic-geometric mean and spectator positivity. Thus subtraction leaves a positive block. Rotating back preserves the bound since its one-particle part is scalar. This corrects the potential shortcut of discarding coherence.

Each slope has norm ≤w₀/6 by CD2678C. Summing squared slopes divided by center probabilities gives trace ≤w₀/2≤1/2, including w₀=0 by constancy. Equality is possible on the full line: take (f₁+i f₂)/√2 and (f₃+i f₄)/√2. Their wedge is an X eigenvector. Indeed the ordered Majorana product takes 13 to 24 and 14 to −23, with the reverse signs fixed by involution (indices denote occupied pairs). The wedge coefficients on 13,14,23,24 are (1,i,i,−1)/2. Thus the coincidence slope reaches 1/6.

## RC2679C · PROVED · Passive risk
For each fixed setting at v the trace is at most 1/[2(1−b)] by CD2678C. For adaptive choices the prior cannot be symmetrized separately at each step because the history contains information. Use the uniform bound. CD2678E integration by parts with the same radial prior yields worst squared risk at least

    L=4/(24/b²+N/(2(1−b))).

This grants N unknown copies to the passive arm and oracle knowledge of all response parameters. Standards independent of v cannot improve this bound.

## RC2679D · PROVED · Stable inversion
With n divisible by four use n/4 copies per phase k=0,1,2,3. Average the sign times 2i^(−k). The resulting complex Y has mean az since the constant and second harmonics sum to zero, and mean squared fluctuation at most 4/n by independence. Repeat on m standards for Z with mean aw. Estimate z by Y h(Z), projected to the disk, where

    h(Z)=conj(Z)/max(g²,|Z|²).

Then |h|≤1/g and |1−a h|≤|a−Z|/g. For |Z|≥g this follows by division. Otherwise g²|a−Z|²−|g²−a conj(Z)|²=(|a|²−g²)(g²−|Z|²)≥0. Conditioning on Z removes the cross term. Thus uniformly

    risk ≤ U=(4/n + b²(4/m + ε²))/g².

Choose m=9100, n=90900, ε=1/100. The sufficient gain condition is g>sqrt((4/n+b²(4/m+ε²))/L). This is a certificate threshold, not an impossibility threshold. Without a standard or phase convention the mean model admits the alias (a,z)↦(−a,−z) even with all four turns. Binary sign laws then agree, so opposite radius-b points force worst risk at least b² by averaging squared distances.

## RC2679E · PROVED · Noise envelope
Use the first CD2678D setting only. Its noiseless slope modulus is at least 1−0.000401. Add independent identically distributed extra orbital phase per trial with second moment around a fixed phase ≤0.04 rad², same for samples and standards. The mean phasor has modulus ≥0.98 by cos t≥1−t²/2. An arbitrary constant phase is harmless. Independent symmetric classical flips of each reported occupation with probabilities ≤0.03 fixed across trials multiply parity contrast by at least 0.94². Therefore g=0.86 is valid. These are readout flips, not particle losses. Fixed common spectator response is included. Phase-dependent drift, imperfect relative quarter turns and preparation outside the disk are not covered.

## RC2679F · NUMERICAL · Comparison
[Exact arithmetic](checks/control.py), [output](experiments/control.txt). U<L at N=100000. The controls include the residual determinant inequality and the stable division identity. The earlier 22 percent guarantee used noiseless controls and a weaker passive bound. No hardware or priority clearance.

Post-inspection correction: the first trial g=0.82 for four percent flips failed the sufficient risk inequality. The replay preserves this failed screen. Three percent is a sufficient example selected afterwards.

### Post-inspection refinement of C and F
A sharper lower bound restores the four percent certificate. At radius r the two same-sign coincidence slopes belong to 00,11 and the opposite slopes to 10,01. Use the center floors before dividing, with signed coincidence shift t w₀/6, |t|≤r. Thus trace is bounded by

    w₀ [1/(1+t)+1/(2−t)]/3 ≤ f(r)=[1/(1−r)+1/(2+r)]/3.

The endpoint follows by maximizing the reciprocal of (1+t)(2−t). This envelope is independent of the adaptive history. By convexity use the chord between 0 and b. The prior has E r²=b²/4 by integrating 3u(1−u)² on [0,1] for u=r²/b². Hence E r≤b/2 and the prior average trace per trial is at most (f(0)+f(b))/2. In C replace 1/[2(1−b)] by this average inside the integrated score bound. With g=0.82 (0.92² times 0.98 times 0.999599 exceeds it) the four percent case now passes, without changing the receiver or the allocation. Both comparisons are retained.
