# CLOSED · A phase-risk bound with actual terminal recurrences
## Record check
[Screen](bibliography/). Reopen [1804 D](../phase-1804-clock-guard/FINAL-MEMO.md) by allowing returns rather than trying to approximate every pulse by a fresh one. The purity estimate and four-slot budget were selected during analysis. Priority OPEN.

## RC1805A · PROVED · A schedule with exact returns
Take N=100000, B=4 and M=N−B. In [1802 A](../phase-1802-passive-reset/FINAL-MEMO.md) use M digit values, the original spectral scale and pitch π in U units. For the first M calls the separate-band polynomial spaces through degree seven are orthogonal by the same geometric sum. But every frequency is ±[17+(2j+16)/M−16] for an integer j. At time Mπ every phase equals (−1)^M. With equal jitter on corresponding contacts the entire last B endpoint waveforms are therefore repeats up to sign of the first B. This is a different spectrum from the guarded grid of 1804. No common-scale tolerance from that phase is assumed here.

Keep [1803](../phase-1803-private-sign-reset/FINAL-MEMO.md) area errors ≤.02 and center jitter ≤.005 in U units. In the prefix the pulse projection norm error is δ=.24⁸/8! and the total half trace distance cost is D=2M·1.6δ. This is a full joint state comparison with the physical remainder of the chains retained, by the Fock-norm integral in 1802 B. It applies even when the later contacts return. Changing the uniform digit grid changes the single-pulse amplitude by at most 1.6(3/800)·16(1/N+1/M) by the midpoint coupling in 1804 C. Use
    r=[10⁻¹¹+.02+1.6(δ+(3/800)·16(1/N+1/M))]²,
    h=[.001²/.499+r/2]/20.
The prefix comparisons of 1803 C therefore hold with this h, including the thermal range of 1803. They describe the prefix marginal only. No discarded bath state is substituted back into the experiment.

## RC1805B · PROVED · Why returning quantum memory can be bounded here
Keep fixed independent private tunnel signs in the sense of independent fair draws at both stages in every slot, with sign-independent magnitudes and errors and no disclosure. The old dot is initially diagonal, and the readout is nondemolition in dot number. Suppose the dot and all other systems are jointly block diagonal in that dot's occupation just before a reset. For dot parity Z, the two signed reset unitaries satisfy U₋=Z U₊ Z, also for arbitrary finite-duration contacts with a previously used chain. Averaging the sign therefore pinches the entire output in dot number. This argument keeps the chain, including all of its memory. The opposite dot is untouched.

At signal capture the discarded outgoing stream never returns. Changing the sign negates the incoming packet term of the retained dot row. Equivalently one can first dephase the incident packet by a fair parity, since the complement of that row is discarded. This follows on the complete retained single-dot algebra by substituting the row in the annihilator, its adjoint and occupation, with spectator operators left unchanged. Chiral packets are disjoint, so these input pinchings commute to the start. Conditional on their full classical pattern, at each loading the output occupation equals the input signal bit with probability .95, otherwise the post-reset bit. Indeed the two incident occupations are diagonal and the row weights are .95 and .05. The retained dot is again block diagonal jointly with all spectators. The number-controlled interaction and counting preserve this property. In particular the rail phase never feeds into the subsequent occupation law. Given a history of the occupations the emitted rails are the same product states as in 1798. This uses independent input rails and no coupling back from the reader. A coherent controller accessing a spent chain is outside the reader algebra.

Consequently in the suffix, conditional on the entire chiral pattern and past loaded outcomes, the reset probability can be arbitrary in [0,1]. The probability of a selected loaded bit differs from its fresh fair-reset value by at most q=.05/2. This holds even after averaging any hidden intervening history. It does not assume that a returning reset is an independent occupation draw.

## RC1805C · PROVED · Sharper separated-receiver benchmark
First use ideal fair resets throughout. On each preassigned slot select the hidden loaded occupation for simulating the rail, or the earlier dot bit for a remote count, but never both. These bits are internal to the simulation. By [1800 A,C](../phase-1800-short-train/FINAL-MEMO.md) each conditional probability differs from 1/2 by at most m=.000445811. For the full pattern distribution P, conditioning one bit at a time gives
    2^N Σ P(z)² ≤ (1+4m²)^N
by the conditional second moment of the likelihood against fair bits.

Grant ideal pure balanced rails before contrast loss (fixed dephasing later simulates any allowed lower visibility), and perfect remote bit flags. Given z, outputs are product pure states. In a rail slot the squared overlap for opposite bits is cos²(γ/2)≤s², s=1/2000, by the .001 gate tolerance. For a remote slot it is zero. Thus for every unknown angle θ the output mixture ρ_θ satisfies
    2^N Tr ρ_θ² ≤ (1+s²)^N (1+4m²)^N.
Indeed the overlap matrix on strings has row sums at most (1+s²)^N, and 2P(z)P(w)≤P(z)²+P(w)². Its trace is computed on N two-dimensional factors, retaining the encoded flags.

Use the maximally mixed state as a parameter-independent comparison for any collective POVM. Its outcome distribution Q dominates the actual distribution P_θ, with chi-square divergence at most 2^N Tr ρ_θ²−1 by Hilbert–Schmidt Cauchy–Schwarz on each effect against the density difference and summation (or integrate using the trace measure). Take a uniform angle prior. Under Q the cosine of estimation error has mean zero and second moment 1/2 after prior averaging. The likelihood difference therefore bounds the actual mean cosine by
    C=√[x/(2(1−x))],    x=N(s²+4m²)<1,
using exp(x)≤1/(1−x). The worst squared chord loss is at least 2−2C. This controls even collective decoding with known nuisance values, without granting either pre-interaction access or a same-slot paired record.

## RC1805D · CONDITIONAL · Transfer to the returning train
Keep the 1798–1803 signal and readout assumptions, including fixed schedules and independent rails. Conditional on the common signal pattern, use the full loaded prefix comparison from 1803 C:
    χ=2M h²/[q(1−q)],     Q₀=√[χ/(1−χ)]/2.
The prefix total variation is at most Q₀. Couple the full prefixes first and then only the selected suffix bits sequentially. On matched histories each such bit incurs mismatch probability at most q by B. The fair-reset comparison bit depends only on the fixed signal pattern and a fresh coin. No access to latent bits is granted in the output comparison. The separate lower bound becomes
    2−2C−4(Q₀+Bq+D).

For the joint estimator use 50000 references followed by n=50000 signals and the two normalized empirical directions of 1798 C. The B suffix slots are all signals. Couple prefix loaded bits sequentially as in 1803 C, with mismatch probability at most p=2h per slot. Allow every suffix statistic to change arbitrarily within its radius-two disk. Relative to fair resets, the root mean squared perturbation of the relative unit direction is bounded by
    R=16√(p²+p/n)/c+8B/(cn)+2√(2·10⁻⁹),   c=.145.
The extra term follows since B changes move the signal mean by at most 4B/n and normalization costs at most 2/c when the reference radius exceeds c. The preceding prefix mismatch estimate uses denominator n even for the shortened prefix by padding the mismatch indicators with zeros. The last term covers the two fair-reference radial tails. No shot is removed. The resulting joint squared risk is bounded by (√.007621357+R)²+4D.

## RC1805E · NUMERICAL · Verdict
[Replay](checks/local.py) uses upward rational square roots and the previous recorded constants. [Output](experiments/local.txt) gives joint risk ≤.009364657 and separate risk ≥1.058652201. Thus even complete terminal contact recurrence need not destroy phase recovery. The count four is a sufficient example, not an optimal threshold. The result does not handle arbitrary earlier returns that can affect future reset supplies, nor does it validate the particular rounded spectrum of 1804 D. Next test intermittent returns followed by otherwise fresh contacts and identify the needed memory-isolation condition. The classical flag explanation and the physical resource limitations remain. All gates OPEN.
