# CLOSED · Programmable noise inputs
## Record check
[Screen](bibliography/). Reopen [1650 E](../phase-1650-edge-pair/FINAL-MEMO.md). The variance audit and coherent obstruction were added after testing the vacuum setting. Priority OPEN.

## PI1651A · PROVED · Two-axis correction
Each component of the old sum-count estimator uses m=N/2 independent shots. With sign-difference variance V its component cost is V/(4mη²t²). Summing both equal bounds gives V/(Nη²t²). The original 1650 calculation omitted the second component. On 2026-12-30 EP1650B and EP1650D were withdrawn and replaced by EC1650B,D. The corrected fixed-output comparison for one electron at t=.10 still gives a 29.5609 percent reduction at η=.99. The previous .20 claim is unsupported.

## PI1651B · PROVED · Reproducing the whole spectator count record
Keep the same two captured bath dots per rail, source coefficients and inaccessible port. Permit the receiver to program which bath superposition enters the interface before measuring only S. The source remains inaccessible. Start with ideal filled and empty incident modes after the capture signs of 1650. Each negative-frequency dot is occupied independently with probability a and each positive-frequency dot is empty. The noise and spectator outputs of a splitter with noise share w of the negative band have probabilities aw for noise occupancy and a(1−w) for spectator occupancy. They never coincide on one rail.

Consider spectator counting after any common rail unitary U with identical splitter settings on those rails. The captured negative modes have state proportional to identity in each total charge sector (independent equal Bernoulli modes), as do the empty modes. Hence the product pair description is unchanged in the rotated frame. Spectator counts commute with the source mixer. With detection efficiency η sample each spectator click privately with probability ηa(1−w). On a click supply the empty mode as B. Without a click choose the negative dot with probability
    w/[1−ηa(1−w)]
and otherwise supply the empty mode. This lies in [0,1] and a zero-probability branch can be skipped. The occupied probability conditional on no click is exactly the required aw divided by the no-click probability. Number counting erases off-diagonal terms on the measured mode, leaving a diagonal conditional B state. Independence across rotated pairs gives the whole conditional state, not just means. Rotate programmed B back by U inverse and perform the unchanged source mixing and any subsequent signal measurement. For the two-axis protocol with equal rail transmission, the inverse can instead be absorbed by applying the analysis rotation to the source component in the algebraic description. The physical inverse is a bath-only rotation and needs no source access.

This is a signal-only implementation with classical labels, unchanged t, and the same captured modes. It works for unknown paths and either source family, including arbitrary decoders of the simulated record. Parameter-independent splitter settings and known a,η are assumed. On the actual shared lines the two records are within 2ε in total variation by 1650 A. Thus the original separate spectator counts cannot give a substantial improvement over this programmable class. It does not cover coherent interference between S and E after the interface.

## PI1651C · PROVED · A simpler control beats the specified estimator
Use the positive band alone, nominal t, one-electron source and the same two quadrature settings. In the ideal register the difference of the two S counts is ±1 on detection and zero otherwise. Its second moment is ηt. The scaled mean gives worst complex risk ≤1/(Nηt)+8R²ε.

For the original clipped sum-count estimator at z=0 the exact variance per shot is
    V=2ηp(1−ηp)+ηa(1−ηa/2)−η²(1−t)a²+η²t²/2
by the covariances of 1650 B, with p=(t+(1−t)a)/2. Since |D|≤2, E D⁴≤4V. Expanding the independent centered sum gives component fourth moment at most
    F=[4V/m³+3(m−1)V²/m³]/(2ηt)⁴.
Clipping each component removes at most F/R² in expectation. The old rule's worst risk is therefore at least V/(Nη²t²)−2F/R²−8R²ε. This is a check on the particular decoder, not a converse against every decoder of the original record.

## PI1651D · NO-GO · Coherent mixing changes the simulation question
For a single electron let the common power be unknown in {.19,.20,.21}. Any one-copy measurement after source-independent bath programming, with no spectator access and fixed signal effects, has event probabilities polynomial of degree at most two in t. Indeed normal-order the two-mode effects. Only charge-balanced monomials contribute for invariant inputs. Surviving terms have equal numbers of source creators and annihilators by definite source charge, giving products of t and 1−t of total degree at most two. In fact the quadratic term can be present for double occupation, so an unrestricted three-point affine test is invalid.

For the narrower class of single occupation events after a fixed passive rotation (or mixtures), response is affine. Mixing S and E equally on one rail instead yields click probability η[p+a/2+a√(1−t)]/2 in the ideal register at z=0. Its midpoint second difference divided by four lower bounds uniform event error against affine rules. For the unrestricted polynomial class, exact simulation on a continuous interval also fails, since the third derivative of the square root is nonzero. On the actual dephased register the cross coefficient is proportional to the difference in incident occupations and remains nonzero by the thermal bound. This witnesses sensitivity to the nuisance only. It does not prove a gain for estimating z.

## PI1651E · NUMERICAL · Decision
[Replay](experiments/local.txt). At .10 the empty control costs at most .000202021 versus at least .000277822 for the clipped old decoder. At .20 the corresponding bounds are .000101011 and .000126357. The single-occupation midpoint obstruction exceeds .00000428. Next test joint coherent S,E readout against all programmable signal-only measurements for the actual coherence parameter. Device validation, priority and the four gates remain open.
