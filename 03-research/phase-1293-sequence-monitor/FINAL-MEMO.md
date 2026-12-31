# CLOSED · Whole-sequence phase monitor

## Record check

[Coverage](bibliography/). MS1292D invalidates inference from single-pulse statistics. Monitor complete command strings. All results DERIVED. Constants and the decision-specific allocation were selected during analysis.

## SM1293A · PROVED · Memory-independent score bound within a run

Keep the six-mode register, arbitrary leakage, Q and binary readout of DC1290A. Use ten independent uniform 13-root commands with nominal sum T modulo 2π. The actual angle is T+e, where the wrapped discrepancy e in [−π,π] can depend arbitrarily on the entire command string and shared randomness within a run. Require scalar rotations, command-independent covariant storage as in MS1292B and no side information about commands reaching the analyzer. The ideal no-error observable may drift predictably. Conditional on each history and input type the command and error law is the same as in the independently repeated monitors. In particular this does not assume independence of pulses. It does assume transfer between runs.

Prepare a separate single electron uniformly in K=128 orthogonal paths indexed 0,...,K−1. Path j picks up phase j(T+e). Undo the nominal phases with a trusted independent reference and project back on the uniform mode. The conditional dark probability is

d(e)=1−|Σ_j exp(ije)/K|²,   p=E d(e).

For |e|≤π/K expand d as the average of 1−cos((j−k)e) over ordered pairs. Using 1−cos x≥2x²/π² on this range of differences and mean squared index difference (K²−1)/6 gives d≥(K²−1)e²/(3π²). For larger errors the geometric series gives bright amplitude ≤1/(K sin(π/(2K)))≤2/3 by sin x≥x−x³/6 and 3.1<π<22/7. Thus d≥5/9 there.

The conditional expectation of the score 2Y exp(−6iT) differs from its nominal value by at most min(12|e|,4) at fixed commands and error, by the commutator estimate PC1291B. The nominal comparison uses the same analyzer and storage, chosen independently of the current commands. Averaging with Cauchy–Schwarz on the small-error set and the probability bound on the other gives

b(p)=12π√(3p/(K²−1)) + 36p/5.

Therefore the nominal relation E X=g z holds to additive error ≤b(p) for science and likewise for the Slater probe with c=1/4. This bound requires no harmonic factorization. A finite reference cannot improve its small-p exponent uniformly for this score. For the lower-order example of PC1291B with e=δ sin(4T), the score bias is δ+O(δ²) with remainder ≤4δ², whereas p≤(K²−1)δ²/12 by 1−cos x≤x²/2. Hence a bound o(√p) fails as δ tends to zero.

## SM1293B · PROVED · Separate null and estimation thresholds

Use 10000 independent full-sequence monitors and require zero dark events. At p≥.00065 passing has probability below .00151 by the exact binomial bound. For p≤.00065 use b≤.018. Keep two blocks of 9000 Slater pilots followed by 36000 private trials each. Use DC1290B pilot directions w and averages S,C but change science probability to 1/3 and probe probability to 2/3, using the corresponding inverse weights. No postselection within these trials.

For the true z and |z|≤R the complex residual increment S−zC before averaging has modulus bounded by B_R=max(6,12R) because the branches are exclusive. Its predictable bias is bounded by (1+4R)b. For either real or imaginary direction a centered deviation of size a has one-sided tail exp(−72000 a²/(2 B_R²)) by the conditional interval Hoeffding proof in MS1292C. Thus on passing, issue the confidence disk

|S−zC|≤.244+5(.018),  |z|≤1,

using a=.172 and R=1. The unconditional chance of issuing an incorrect disk is below .005. For the convex Gaussian null use DC1290C's |z|≤.5 and instead a=.086, R=.5. Reject when

|S|>.5|C|+.122+3(.018).

The probability of false rejection is below .005 since for either test the four-tail bound plus .00151 is below .005. The bounds concern separate decisions, without a conditional-on-pass interpretation. If the monitor fails, withhold inference.

## SM1293C · PROVED · Power and resources

For power assume |z|=1, p≤10^(−7), and nominal g constant within each block with magnitude ≥.95, including storage. This is a stringent design point, not a consequence of passing. The prior matched positive-frequency example with bare gain ≥.999 and storage retention ≥.97 suffices for the gain condition. Then b≤.0002 and monitor stoppage probability is ≤.001. Pilot mean bias is ≤4b. By the π/8 cone argument of MS1292C the probability of any bad pilot is bounded by

4 exp(−9000(.95·.38−.0008)²/128).

**RETRACTED · 2026-12-29.** The following original paragraph used the null residual range for C. Its deviation claim and proof are withdrawn. The corrected argument below retains the power conclusion.

> On good pilots Re C≥.95·.92−.0008−.09>.78 except for an additional exp(−72000·.09²/72) probability because the real probe increment lies in [−6,6]. With eight directions the residual norm is at most .19+.001 except for 8 exp(−72000·.19²·.85/288) probability. These are predictable deviations with no conditioning on future pilot successes. Since .78/2>.122+.054+.191, rejection follows. Total miss probability including monitor stoppage is below .01 by the [check](checks/local.py).

**Corrected proof.** Write G for the average of the predictable pilot-weighted gains. On good pilots |G|≥.95·.92=.874. The increments of S,C have moduli bounded by 6,12 respectively. Their average conditional means differ from zG,G by at most .0002,.0008. Eight projections per variable control both centered deviations at radii .10,.20 except with probability ≤16 exp(−8.5), since 72000·.85·.10²/72=8.5 and the C exponent is identical. Thus |S|−.5|C|≥.437−.1002−.1004>.176. Together with monitor and pilot costs this proves miss probability below .01. No conditioning on pilot success enters the concentration step.

The 100000 runs require 1000000 command slots plus preparation, inverse reference operations and readout. Monitoring requires K paths and spectral diameter 127 times the unit angular drive. Centering reduces the peak generator norm to 63.5 without changing interference. At fixed operator norm budgets M,J for angular drive and derivative, use PC1291D with scalar caps M/63.5 and J/63.5 on the monitor. To test identical waveforms use this slower slot on both systems and recheck storage at that duration. One continuum realization of the path space uses 128 separate chiral lines carrying identical normalized positive-energy packets. An ideal energy-independent path unitary performs the projection. The shared scalar drive, inverse and path coherence are physical assumptions. No implementation or independent certification of these resources is inferred from the trial count.

## SM1293D · PROVED · Detection and a transfer obstruction

The common tripling fault of MS1292D gives e=2T when active. Conditional on activation the average bright probability equals the fraction of ordered path pairs congruent modulo 13 by character orthogonality. There are eleven classes of size ten and two of size nine. Thus at α=.002, p=.002(1−1262/16384)>.00065. This formerly hidden fault now fails with probability above .99849.

Conversely a controller applying the correct drive to monitor paths but tripling it on register paths passes every monitor. PC1291A then gives identical binary transcripts for a Slater input and a unit-coherence input with different analyzers. Arbitrary inter-run changes keyed to the announced monitor schedule have the same effect. The result does not certify monitor transfer or protect against device-dependent loading of the drive.

## OPEN

Replace announced testing with private routing and derive a bound under cross-run memory. Price the independent inverse reference and test whether fewer paths suffice under matched laboratory caps.
