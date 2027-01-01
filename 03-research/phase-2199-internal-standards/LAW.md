# Coordinated retention and the external cost of learning a support
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SC2197](../phase-2197-storage-clock/LAW.md) and [US2198](../phase-2198-unknown-support/LAW.md). Internal derivation. The unit of calibration is one independent pair with a labelled signal.

## IS2199A · CONDITIONAL · Structured experiment
Take the stationary symmetric SC2197F clock. Each of N pairs starts with fair independent bits x. The signal, untouched thereafter, has unknown conditional density ω_x on a fixed finite-dimensional orbital register. Each bit flips independently at rate C/(2ND) over duration D under the alternative, never under the null. Fix C>0 and a late-pulse fraction 0<b<1. Each pair has a recorded early retention mask with identical marginal retention R on the two sites. Masks are iid across pairs, independent of bits, signal and clocks. The two entries within a mask may be dependent. Write

    f=Pr(at least one site loses its early bank).

Use the ideal flag experiment of SC2197F: at each site report flips from the start of its earliest retained pulse onward. On any such flag reject. Otherwise observe late bits y and the signal. Retained early bits then agree with y. In addition m independent trusted null pairs supply their true bit labels and signals. Size ≤a, 0<a<1, is required for every conditional family at each N. Target the known-family limit pointwise for every fixed family. Collective signal effects conditional on classical records are allowed. The theorem concerns this class or subclasses containing the parity family of E. It does not assume every source meets the distinct tensor constraints of RE2196.

## IS2199B · PROVED · The oracle and the calibration law
Put P_x=supp ω_x and λ=(1/8) Σ_{x,i} tr ω_x(I−P_{x^i}), where x^i flips bit i. The oracle limiting power is

    1−(1−a) exp(−C[1−(1−R)(1−b)(1−λ)]).

Indeed only one flip per affected pair matters up to total probability O(1/N). The flipping site is uniform and independent of the mask. A flip is hidden precisely before late writing on a site without an early bank. Its conditional support loss is averaged with the same weights as in SC2197F because marginal retention is equal. That proof and SC2197D therefore apply for every within-pair coupling.

In contrast, the necessary and sufficient external ratio for attaining this limit is

    liminf m/N ≥ max(0, f/a−1).

C–D prove sufficiency and E proves necessity. Equal mean access can thus have different calibration costs at exactly the same limiting oracle power.

## IS2199C · PROVED · Internal standards and honest size
Call pairs with at least one early loss eligible, count L. Conditional on the masks under the null, all labelled registers are independent copies of

    ρ = (1/4) ⊕_y ω_y.

Test the L eligible registers using the other N−L plus m external pairs as trusted references. Under the alternative, any unflagged completely retained pair has had no switch, so it remains a valid internal reference. On the null there is no flag. Conditional on masks this is the US2198E problem, with M=N−L+m references. Apply its finite scaled rejection effect at size a, using its independent pilot. The construction may use a direct sum of label spaces since the actual effects can be dephased in the label strings. In trivial small samples randomize at a. Thus unconditional size is also controlled.

When f>0, L/N tends to f. The ratio condition gives liminf M/L≥(1−a)/a almost surely under a common iid mask sequence. Excess references can be discarded as in US2198E. The scale factor tends to one, the pilot selects rank ρ with probability tending to one, and the number of clean reference copies after the pilot diverges. If f=0 flags alone suffice with size randomization on no flag.

## IS2199D · PROVED · Heterogeneous hidden flips
For a single hidden flip at site i the labelled state is τ_i=(1/4) ⊕_y ω_{y^i}. Its leakage r_i=tr τ_i(I−supp ρ) has mean λ over the two sites. The eligible alternatives need not be iid after conditioning on masks. To justify the conditional procedure, fix any bounded number of flips in distinct pairs. If none are flagged, all unflipped registers still have law ρ. Conditioning on these histories does not change their fair initial labels. The mask law of large numbers continues to hold since only finitely many mask constraints were imposed.

On the correct pilot branch the reference kernel accepts surely. Split the remaining references for the proof into disjoint groups, one per hidden flip. The joint acceptance kernel lies below the product of group acceptance kernels from US2198B,F. Thus for hidden sites i₁,...,i_j, the probability of nonrejection is at most (1−a) times the product of (1−r_i) plus o(1). No locations are supplied to the implemented test. Averaging over iid sites, times and masks for distinct affected pairs gives a factor (1−R)(1−b)(1−λ) per flip, including zero contribution on flagged paths. Truncating the Poisson(C) total count and then removing the truncation proves the oracle lower bound. This argument prices the pilot inside the clean pool.

## IS2199E · PROVED · Necessity within a two-orbital electron family
Use the positive-band planes of [SB2101B](../phase-2101-state-budget/LAW.md) on disjoint channels with one electron each, ordered by channel. Form orthogonal states Φ±=(|00〉±|11〉)/√2 in the two orbital bases. The two Slater configurations have equal particle number. A local phase π on either second orbital exchanges Φ±. Conditional on x apply Z raised to x_i at each site to the same unknown mixture (1−q)Φ+ plus qΦ−, writing kets here for their projectors. This realizes parity-dependent conditional signals. The two one-body marginals are identically maximally mixed. This is a state embedding and does not certify the pulse engineering of Z.

At q=0 every isolated flip is detected by the oracle, since λ=1. With no flips, the alternative equals the q=0 null, including all references. Attaining the oracle power therefore forces rejection tending to a there and to one conditional on each fixed positive total flip count. For f>0 this includes any fixed positive number j of hidden flips in distinct pairs with no flags, an event of positive limiting probability. Dephase the test in the labelled parity basis: all these states commute. A hidden flip is exactly a reversed sign after correcting by the late parity.

Take a subsequence m/N→γ finite. Under a drifting null q=d/N, d>0, keep only cases with no reversed signs among references or completely retained pairs. For j=0 total reversals their conditional law is the original pure null. For fixed j>0 eligible reversals, positions are uniformly distributed among distinct pairs before imposing eligibility. Their masks are iid conditioned on eligibility, with other masks unchanged. This is the same law of observations as j distinct hidden flips except that the latter tilt each affected mask by its number of missing sites. The tilt before normalization is one or two, so the likelihood ratio in the needed direction is at most 2^j. The late bits are still fair and there is no other mark distinguishing the cases. Thus rejection tends to one for these drifting-null configurations as well. Extra randomization or collective signal measurements cannot distinguish identical diagonal components.

The limiting lower size, by summing nonnegative fixed-count contributions, is

    exp(−(γ+1−f)d) [1−(1−a) exp(−fd)].

The derivative at zero is f−a(1+γ). A positive derivative violates honesty. This proves B, including for structured families containing just these mixtures. It requires size protection over arbitrary small q and oracle attainment at the pure boundary. With known rank the obstruction can disappear.

## IS2199F · PROVED · Retention design and actual counts
Since max(0,2R−1)≤Pr(both retained)≤R, the attainable range of f is [1−R,min(1,2(1−R))]. Pairwise all-or-none scheduling minimizes f. Independent retention gives f=1−R². At size .05 and R=.95 the respective external ratios are zero and .95. Disjoint losses give one. The independent schedule needs R≥√.95 to avoid external references. These statements compare equal mean numbers of retained banks, not equal hardware cost. Common random scheduling can enforce the paired design when access is controllable. Discarding data after independent hardware loss cannot restore a lost bank.

For SC2197G's calibrated count regime with k_N/log N diverging, strictly increasing pulse areas, known nonzero survival and invertible confusion, the canonical labels and flags can be recovered with vanishing error probability. Under the null the simultaneous frequency bound is uniform in the signal. Reserve a vanishing allowance by scaling the test. The converse persists because the ideal flag experiment can simulate the unflagged count laws and allow arbitrary rejection on flagged trials. The transfer is asymptotic and does not apply directly to RE's fixed banks of eight and seven.

## IS2199G · PROVED · A finite parity test with no external reference
Consider ideal flags and the commuting parity family, f≤a. Measure the sign after late parity correction. Choose the minority sign with ties assigned to a fixed sign and write k for its count. If k>0 and every minority position is eligible, reject. Put z=f^k for k>0 and z=0 for k=0. Otherwise randomize with probability (a−z)/(1−z). Under the null signs are independent of masks, and the conditional probability of the deterministic rejection event given signs is z. Size is exactly a for every q without a spectral gap. For fixed interior q the minority count diverges, randomization tends to a, and all eligible minority events have vanishing probability since the number of switched pairs is tight and unchanged majority and minority signs each have a positive fraction of completely retained positions. This yields the oracle at λ=0 by rejection on flags.

For q=0 or 1, paired retention and c=C/N, the per-pair probability of no visible flag and no hidden parity reversal is

    u=R exp(−c)+(1−R) exp(−bc) [1+exp(−2(1−b)c)]/2.

This follows by even parity of the sum of both independent early flip counts when both banks are absent. A nonzero set of fewer than N/2 reversed signs without flags is always detected. At least floor(N/2) reversals require that many Poisson events, bounded in probability by C²/[2 binomial(floor(N/2),2)] for N≥4 using the second factorial moment. Thus power is at least 1−(1−a)u^N minus that tail. The no-flip component alone gives upper bound 1−(1−a)exp(−C). No coherent measurement across pairs is needed in this subfamily.

## IS2199H · NUMERICAL · Scope
[Exact checks](checks/control.py), [results](experiments/control.txt). At C=5, N=100000, b=1/42, R=.95, a=.05, ideal flags and pure parity partners, power is between .993598 and .993599 without external training. The replay checks 152 conditional-size cases, the derivative threshold and directed Taylor and integer bounds. These are not finite noisy triple-test probabilities. The external ratio compares number of reference pairs per test pair in the asymptotic law. It leaves coherence storage, sign measurement, control of retention and independent priority unresolved.
