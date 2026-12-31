# CLOSED · Reuse, rank growth and a correlated disk experiment
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1525-4. The uniform ensemble, entropy test and finite calibration scheme are post-design. Use [1525](../phase-1525-memory-spectrum/FINAL-MEMO.md) controls sequentially on fresh independent electronic inputs, retaining only the same d-dimensional memory initially in ρ. No reset, record-dependent external control, access to past emitted systems or advance information on private settings. Random unitary schedules independent of the source may be fixed in advance. They can be conditioned on throughout the bounds when specified. Each realization obeys the action cap in every trial. Block actions are free. Universal erasure means a common device removes every complementary cross direction at each output for all product preparations and passive settings. In particular each marginal must be blind after any independent earlier mixture. Exact assertions are before collection.

## MR1526A · PROVED · Exact horizon at τ=π/4
N successive universal erasures are possible iff

    d ≥ rank(ρ) r^N.

For necessity feed the maximally mixed charge-r state each time, available by private signed permutations. To test a current marginal after those earlier inputs use the balanced witness of 1524 A with private L and b averaging. Condition at the output on the spectator word occupying all r−1 spectator sites. It has positive probability and D charge one. The two test inputs give respectively uniform L and occupied b. The outgoing b probabilities must coincide. Each directional transfer is ≤1/2, hence both equal 1/2, even conditional on almost every fixed external schedule by saturation.

For each such schedule let the incoming memory marginal have rank h. The block T from L to b obeys T* T≤I/2. Equality in the uniform L test makes T an isometry times 1/√2 on the full rh-dimensional input support (the positive defect has zero expectation there). In the actual maximally mixed trial this L input occurs with nonzero weight. The b output in D charge one has electronic dimension one, so tracing the outgoing electrons leaves a positive summand of rank rh in the memory. Other summands cannot lower rank. This argument only uses marginals, even with prior correlations. Iterate h→at least rh. Conversely identify an initial support of rank h with a factor of dimension h times N pure r-level registers in a subspace of dimension h r^N. Use one distinct register per trial in 1525 A–C and extend controls by identity off that subspace. This erases even the joint dependence. For r=1 the factor is one.

## MR1526B · PROVED · No indefinite erasure below the passive threshold
Let s=sin²(min(τ,π/2)), q=1/(r+1), and w=(r+1)/C(2r,r), the probability of D charge one for the uniform input. With the same independent uniform inputs, let u_i be the b output probability in that sector. Erasure forces both conditional inputs to give u_i, so u_i≥1−s by the b input alone. The emitted electronic entropy deficit relative to uniform is at least w times the binary divergence D(u_i||q) by measuring charge and b and coarse graining. Indeed the input and output charge weights agree. The entropy deficit bound follows also by maximizing entropy at fixed block probabilities with normalized identities.

Joint unitary evolution or its independent random mixture cannot decrease total entropy. Subadditivity over the emitted systems and memory therefore gives

    N w D(1−s || q) ≤ log d − S(ρ)    when 1−s>q.

This uses natural logs and the monotonicity of binary divergence above q. It holds for a random schedule correlated across time by treating the entire process as a mixture of joint unitaries. Thus no fixed finite memory sustains exact erasure strictly below arctan sqrt(r); at or above that threshold 1524 B already uses only independent passive randomness. This is a resource inequality, not heat dissipated. The rank theorem is sharper for exact minimum-action erasure.

## MR1526C · PROVED · Private calibration with memory
Take r=2 and the 1471 disk, same collection and private sector randomization F as in [1524 D](../phase-1524-transfer-budget/FINAL-MEMO.md). At each trial independently choose balanced signal settings with probability 2/3 (uniform quadrature and fair polarity) or the split-word setting with probability 1/3. Their input parity means conditional on either spectator bit, after averaging polarity, are −1/4 and −1/2. Thus the mean parity is −1/3. For each spectator value the single same-plane word has conditional probability 1/3 and F uniformizes the other two. F dephases all inter-word terms: L and b signs distinguish the words at fixed total charge with one spectator. Consequently the private average input is I/6 independently of z, even on a repeated unknown disk.

Let Y_i be the actual outgoing parity before collection and X_i the collected signed parity (zero off charge two). One can include Y_i as a latent measurement: the pulled-back collected count effects commute with b and spectator occupation by orbital phase covariance. Inserting the corresponding dephasing leaves all joint outcome and subsequent memory laws unchanged after tracing the emitted signal. Condition on past private settings, records and latent outcomes, fixing any external schedule. Current conditional memory is independent of current private randomness. Write g_i for the mean of the two spectator-sector parity slopes as in 1524 D. They can now depend on history.

For a sector let a be the probability of changing positive to negative parity and b' the reverse; its slope is g=1−a−b'. With uniform input the positive output probability is (1−a)/3+2b'/3=1−a−2g/3. Since a≤s, averaging yields

    g_i ≥ g0 − (3/4)(E_past Y_i + 1/3),    g0=1−3s/2.

For the full sequence of latent parities after forgetting settings and records, its law is dominated by d times the iid uniform-input parity law. Indeed replace ρ by I/d, using ρ≤d I/d and positivity of the entire experiment. With this replacement the joint state stays uniformly mixed under each scheduled unitary on fresh uniform signals, and parity readout on the departing register leaves memory uniform. Therefore the positive part of mean Y + 1/3 has second moment ≤2(log d+1)/N, by integrating min(1,d exp(−Nt²/2)). Martingale differences Y_i−E_past Y_i have average RMS ≤1/√N. For the path average G of the slopes,

    RMS[(g0−G)_+] ≤ (3/4)(sqrt(2(log d+1))+1)/√N = B.

This does not assert independent records under the actual memory.

## MR1526D · PROVED · Finite disk bound
Let H=1/25, C=572/1250. On a balanced trial take vector U_i equal to the chosen coordinate unit vector times 3 X_i polarity/(2H), otherwise zero. Take V_i=X_i/H times 3/2 on balanced and −3 on split trials. By 1524 D the conditional means are g_i z and g_i: the polarity-weighted signal mean per coordinate is 2H g_i z_j and the balanced-minus-split mean is H g_i. Conditional second moments are ≤(3/2)C/H² and (9/2)C/H² by the fixed charge probability bound. Thus for the sample means U,V the errors U−Gz and V−G have RMS ≤sqrt(429/N) and sqrt(1287/N) by martingale orthogonality.

For g0>0 clip V to [g0,1], divide U by that result and project to the disk. The clipped denominator differs from G by at most |V−G|+(g0−G)_+, since G≤1. Uniform squared risk is bounded by

    [(sqrt(429/N)+sqrt(1287/N)+B)/g0]².

At τ=π/4, d=2 and N=100000 this is below .56. For any fixed d and τ<arctan sqrt(2), this gives O(1/N) risk despite unrestricted temporal memory correlations within the model. Fresh pure two-level memories instead allow risk one at π/4. The numerical upper bound need not be sharp. The environment could evade the argument by refreshing a register, learning private settings before coupling, or sending information to external control electronics.

## Decision
The minimum-action eraser consumes rank capacity exponentially in the number of exact uses. Next determine the asymptotic initial memory cost at intermediate actions and test whether compression can match the entropy lower bound at small nonzero erasure error. Priority, physical implementation and all gates remain open.
