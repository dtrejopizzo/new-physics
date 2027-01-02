# Which detector flags matter?
## Record check
[Sources](bibliography/), [TO2705](../phase-2705-thinned-oracle/LAW.md), [MR2704E](../phase-2704-matched-reference/LAW.md), [LO2681](../phase-2681-loss-order/LAW.md). Reopen TO2705F by exposing a noisy function of the masks. Priority pending.

## LT2706A · CONDITIONAL · Side channel
Use TO2705 with a finite tag Z generated solely from the two independent final Bernoulli retention indicators after each setting is fixed. Channels are independent across trials. The tag does not report the pre-loss occupation. I may ignore all tags, retaining risk at most U=38682766156201/3906250000000000. For Q distinguish the analytical upstream survival flags in the lower bound from the physical construction without those flags. Orientation is free for Q.

## LT2706B · PROVED · Exact balanced information
Let B be the parity sign of the pre-loss balanced word, positive for equal bits, and Y the thinned word. At zero signal the pre-loss word is uniform. For scalar contrast x the input likelihood ratio is 1+xB, so the output likelihood ratio is 1+xL with L=E₀[B|Y,Z]. Thus the exact center information is K=E₀ L². Refining a tag increases K by the expected squared change of the conditional mean, by orthogonality. The endpoints are K₀=η²/(2−η)² by TO2705C and K₁=η² because a missing bit has independent fair parity at center. Reporting only whether both bits were retained already attains K₁: in that case parity is observed and otherwise its conditional mean is zero. The positive tag occurs with probability .000144 regardless of occupancy. Silence is informative too.

The TO2705B simulation still works: keep Z and on replacement draw a fresh mask from its conditional law given Z before thinning the independent remainder. The tag marginal is independent of x. Hence TO2705C–E apply with d=τ²b²K. For an independent coin revealing both masks with probability p and reporting no tag otherwise, K=(1−p)K₀+pK₁. This is not the selective joint-retention tag.

## LT2706C · PROVED · Prefix improvement
Write D=Nd, J=D/(1−b), R=5J/√18, X=√J. At prefix k, TO2705D gives E r²≤R²(k/N)² for the second harmonic and E|m₁|≤X√(k/N). In TO2705E average the increasing bounds over k=0,...,N−1 by their integrals over the unit interval. The resulting oracle lower bound is
b²[1−D(1+R+R²/3+(2X/3+3R/2)/9)/4].
At p≤.03 take R≤.047 and X≤.2. The risk exceeds .009904, above U. This proof grants Q the upstream flags, arbitrary adaptive settings and the added tag.

## LT2706D · PROVED · Physical oracle control
Without upstream flags, measure the full-line two Majorana occupations whose parity is G in the selected direction as in CD2678B (pair consecutive Majoranas into annihilation modes and fix one sign). The unattenuated central real Majorana pair moments vanish by scalar one-body density and zero anomalous moments. They remain zero after uniform source attenuation because distinct orbital Majoranas have zero vacuum cross moments. For the fourfold product each term containing vacuum fields vanishes for the same reason by independence of the four vacuum orbitals. Thus both marginals are fair and parity mean equals τ² times the projected disk coordinate. This realizes B with x=τ² n·v.

Choose independent uniform signed coordinate axes n. Report W=2nL/(τ²K). Conditional on n, E L=xK. Averaging signs cancels the cubic term x E₀ L³ in E L². Hence E W=v and E|W|²=4/(τ⁴K). For N trials let V=4/(Nτ⁴K). Shrink the mean by b²/(b²+V) and project onto the disk. Squared risk is at most b²V/(b²+V) by independence. This uses no masks except the declared tag and no upstream flags.

## LT2706E · PROVED · Certificate boundary
At p=.12 the constructive Q bound is below .009901, already less than U. With the joint-retention indicator it is below .009716. Hence U cannot certify superiority to these enhanced Q experiments. This does not compare the actual optimal risks of I and Q, nor establish a sharp transition between .03 and .12. An I receiver using tags may also improve.

## LT2706F · OPEN · Priority and interpretation
The finite comparison survives some random audits. The same frequency of positive tags need not imply the same information. A physical side channel must be specified by its conditional law, including its null output. No claim of independent priority or experimental device behavior.

## LT2706G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Enumerate all hidden word and mask combinations, not sampled records.
