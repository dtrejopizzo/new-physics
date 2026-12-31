# CLOSED · Recovering the lower spin branch

## Record check

[Design](DESIGN.md), [screen](bibliography/), [spin rotations](../phase-896-mixed-token-clock/FINAL-MEMO.md), [shared norm](../phase-1241-shared-reference-risk/FINAL-MEMO.md), [noise and window](../phase-1243-diffusing-stream/FINAL-MEMO.md). Same independent Gaussian kicks of variances a,b after each launch, survival flags, stable probe phase, one sine reference, squared chord loss, N=100000 and d=1391. Change the instrument, allowing a fresh neutral outcome bit and classical spin tracking. No independent phase standard.

## RC1244A · PROVED · Exact first moment with unequal phase histories

After k survivors encode magnetic index m as q=k/2+m−floor(k/2)+W/2 in the W+1 memory, with W even. Track spin J classically. Start at J=m=0. Add the next qubit by the MTCL2 two-column rotation at each total magnetic index. Write the upper or lower spin label to a neutral bit, measure it, and continue with that spin. The outgoing electron carries the deterministic difference of successive floor terms. Input and output weights therefore agree. At a window boundary first reject total indices outside the next range, reporting uniformly. For a missing parent restrict the two-column isometry to the present input, retaining both possible outputs. The orthogonal label makes the encoding isometric at each weight, so it can be completed with stationary flags. Erasures leave the register unchanged before the kick. This requires a coherent controlled rotation and a classical outcome per survivor, not a unitary on the electron and ladder alone.

Let n be the final survivor count. For an input string of weight j>0 define T by summing all strings obtained by changing one occupied bit to zero, each with coefficient

    1/√[j(n−j+1)].

Set T zero on vacuum. At weight j=n/2+m this is collective lowering divided by the maximum-spin lowering coefficient. Its spin-J matrix entry is √[(J+m)(J−m+1)/(j(n−j+1))]≤1 whenever the transition exists. Hence T is a contraction, diagonal in the multiplicity path, and a weighted shift in the final register. Tensor with the reference one-step raising shift to obtain the invariant first moment, compressing to the available window. Use SR1241A's dilation. The required weights depend on the final spin, not earlier branch labels.

To justify this reduction for unequal inputs, in the virtual n-qubit tensor product prefix spin Casimirs commute with all later collective spin components, with prefix magnetic indices of equal or greater length, and with T. Thus each intermediate spin measurement may be deferred past all subsequent window tests, kicks and final readout. It need not commute with earlier kicks. By MTCL2 the physical branch recursion is precisely this successive change of basis. Removing the final unread path labels in the deferred picture leaves only diagonal prefix window projections and kicks. The offset between memory weight and prefix excitation is deterministic and cancels. This argument requires no block diagonality assumption on the noisy state.

Write t_i for the launch of survivor i. In the string basis each contributing edge differs at just i. Its phase factor relative to the incident signal therefore contains exactly the kicks from t_i through N, regardless of all other bits. Before windowing each bit occurs on binom(n−1,j−1) edges of weight j. Multiplying the total count by the coefficient above and by 2^(−n) gives √(p_j p_{j−1}) for p_j=binom(n,j)/2^n. Write A_n for their sum, A_0=0, and C=cos(π/(d+1)) E A_n over flags. Since the launch subset given n is uniform, the exact unwindowed risk is

    R = 2 − 2 C exp(−bN/2) [Σ_{s=1}^N exp(−as/2)]/N.

In particular R at zero noise is the collective optimum, and its derivatives there are C(N+1)/2 for memory and CN for reference. The quadratic term of DS1243B is avoidable. At finite width each edge survives only when both endpoints pass every prefix window. The same nonnegative expansion bounds memory sensitivity by (N+1)/2 throughout, since dropping edges decreases the derivative. The noise variables are variances per launch.

## RC1244B · PROVED · Direct comparison at equal ladder sizes

On a fixed weight edge layer both endpoint marginals are uniform by permutation symmetry of the full edge set. The removed fraction is at most the sum of the two endpoint exit probabilities. With each adjacent affinity divided by its endpoint population at most √N, the excess risk over the unwindowed formula lies between zero and 4√N times the unconditional walk exit probability. DS1243C bounds this by 8√N exp(−35) at W=2400. This charges all aborts without conditioning on success.

At b=0 use 0.9999<C≤1 and x(1−aN/4)≤2(1−exp(−x/2))≤x for 0≤x≤aN at the tested levels. The [rational check](checks/recycle.py) combines the [ideal interval](../phase-1241-shared-reference-risk/experiments/threshold.txt) and the mean age (N+1)/2. The [receipt](experiments/recycle.txt) gives risk below 0.0000176 at a=1.1·10⁻¹³ and above it at 1.34·10⁻¹³. DS1243C already fails at 10⁻¹⁷. Both risks are monotone by their respective positive expansions. Thus the ratio of critical memory variances exceeds 11000, not a ratio of angular standard deviations or of information. These levels were selected after deriving the bounds.

## OPEN

The gain concerns the monitored reset comparator and ideal branch processing. The extra neutral readout, fidelity of spin-dependent pulses, cumulative latch errors and thermal implementation are unpriced. Determine whether a lower bound on linear sensitivity follows for any invariant storage-only protocol with no earlier access to the reference. Priority remains open.
