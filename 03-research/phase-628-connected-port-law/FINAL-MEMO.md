# CLOSED · Connected occupation and the port identity

## Record check

[627-1](../phase-627-adaptive-port-equivalence/FINAL-MEMO.md) reopens with correlated residuals. [623](../phase-623-occupied-bell-capture/FINAL-MEMO.md) supplies the occupation transfer. [Search limits](bibliography/README.md). The reference statistic, mimic and two overlap regimes were selected after design. [Exact checks](checks/connected.py) support the [receipt](experiments/connected.txt). No priority claim.

## CPL1 · PROVED · An invertible conditional diagnostic

Fix one common normalized envelope on two rails as in THA1, with squared signal overlap 0<q<1. The independent signal is a tagged equatorial electron. Assume the residual pair is gauge invariant and U(2) invariant, with equal means m, double occupancy h and connected moment κ=h−m². This is an assumption on the compressed residual orbitals. Any such table embeds in continuum CAR by a diagonal distribution on those orbitals and an independent even complement. It need not be a Gibbs state.

After ideal measurement apply a fresh pair of classical detection flags independent of the state and settings, each with mean η>0 and joint mean ζ. There are no dark counts. With L=η(1−q)m, U=L+ηq and d=U−L the single-port fringe ranges from L to U. OBC2 gives the double probability

    D=ζ(1−q)[qm+(1−q)h],
    D−LU=(ζ−η²)LU/η² + ζ(1−q)² κ.

Indeed before thinning the two mean counts in the input eigenbasis are q+(1−q)m and (1−q)m. The double event needs both flags. With w=U+L−2D the two single probabilities are (w±d cos t)/2 and the remaining empty probability is 1−w−D. These formulas include all attempts.

The adaptive single-port phase information H remains APE1's endpoint value. The uniform complementary phase information J is

    J=w−√(w²−d²),    w=(J²+d²)/(2J).

Both are per tag before dividing by four for efficient collision information. Because w≥d>0, J increases strictly with D. Substituting D=LU gives H. Thus for independent thinning the sign of J−H equals the sign of κ. Given calibrated η,q,ζ>0 and the endpoints, D or the inverted J recovers κ. Without calibration, ζ=0 even erases h altogether. The comparison fixes the envelope: maxima taken at different envelopes cannot be inserted into this inversion.

## CPL2 · NO-GO · Classical explanations

At q=m=1/2 and η=0.8 the pairs (h,ζ)=(0.28,0.64) and (0.25,0.6656) produce identical D and identical marginals. Both flag laws are feasible because 2η−1≤ζ≤η. The latter bath is independent. Every sequence of passive rail rotations and reads of either or both matched outputs, even chosen by past records, has the same law by conditional multiplication. This refutes identification with unknown loss correlation.

Even with perfect calibration the bath itself has a classical simulation. Its probabilities in any common rotated basis are 1−2m+h, m−h, m−h, h by number sector and invariance. The four number words are Slater states, so this ensemble lies in the convex Gaussian hull. A positive κ excludes the single gauge-invariant Wick model at these marginals but not a shared classical mixture. No contextuality conclusion follows.

## CPL3 · PROVED · Near-perfect signal capture hides the bath

At fixed m the range max(0,2m−1)≤h≤m gives |h−m²|≤1/4. Relative to the independent bath with the same means and detector law the four event differences are ±ζ(1−q)²κ. Total variation per attempt is therefore at most (1−q)²/2. This holds also for any matched basis by invariance. For the [626 taper](../phase-626-thermal-aperture/FINAL-MEMO.md), 1−q≤7/93312. Even with 100000 attempts and adaptive orientation or port selection, total variation is below 0.0003 by sequential maximal coupling until the first different outcome. A size 0.01 test has power below 0.0103 in this experiment. The bound is for independent fresh pairs with common thinning, not coherent pooling or direct bath access.

## CPL4 · CONDITIONAL · Finite calibration at deliberately low overlap

Use 50000 reference attempts presenting two definitely occupied detector inputs downstream of the aperture and 50000 independent tagged signal attempts at known q=1/5. The exact overlap is achievable in the continuum by mixing the THA3 taper with a normalized compactly supported direction orthogonal to it and the signal, tuning the mixing weight. No guarantee of unchanged RMS cost or a common residual law across different envelopes is needed. The target κ is only that of the selected low-overlap gate.

Estimate η by mean half-count and ζ by double frequency on references. On live trials estimate s=(U+L)/2 and D by the same two statistics, for any common rail rotation. Test the plug-in value of

    T=η² D−ζ(s²−η² q²/4)=η² ζ(1−q)²κ.

All four means are of bounded [0,1] variables. On the unit cube the sum of absolute partial derivatives is at most 6+q²/2 by differentiating each term. Thus with e=0.0085 and probability above 0.99, Hoeffding and union bound give absolute error ≤(6+q²/2)e=0.05117 since 8 exp(−100000 e²)<0.01. Reject independence for absolute estimate above this threshold. At η=0.9, ζ=0.81, m=1/2 and h=0 or 1/2, |T|=0.104976 exceeds twice the threshold. Both signs therefore have power above 0.99. This is a calibration test of the bath, not a joint phase guarantee. The detector flags must transfer between reference and live attempts. Unknown loading errors or count-dependent dead time are not covered.

## OPEN

Changing envelopes generally changes κ. Determine which cross-mode correlations can be recovered by a common family of gates and whether those records can exclude convex Gaussian mixtures without hidden assumptions on transfer.
