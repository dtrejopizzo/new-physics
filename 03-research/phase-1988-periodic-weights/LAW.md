# Opposite quartic signs at matched preparation Gram data
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1963](../phase-1963-two-thermal-scores/LAW.md), [1975](../phase-1975-thermal-roof/LAW.md), [1976](../phase-1976-schmidt-energy/LAW.md), [1977](../phase-1977-local-comparison/LAW.md), [1986](../phase-1986-pair-tangents/LAW.md), [1987](../phase-1987-pair-converse/LAW.md). The result uses those proofs with the weight changes detailed below. The internal proof chain and priority still require independent audit.

## PW1988A · PROVED · Periodic law
In the same product reference ω with density diag(1−p,p) per spin, p=(1−b)/2, 0<b<1, set S_P=Σ w_i P_i for P=X,Y. The weights are positive, sum to one and have ratios r_i=w_{i+1}/w_i≤2/3. After a fixed prefix the ratios repeat a word of length l with product 2^(−l). Use the fair sign states ω±λ ω({S_P,·})/2 with uniform delayed question P and λ>0, λ/p≤1/8, 12λ(1−p)/p≤1. As in 1987 take the two powers β_± of optimal mean Shannon regret with d coherent levels and free classical labels.

Write q_{i,j}=w_{i+j}/w_i and use a period average over i in the periodic region. Then as b↓0 after the memory limits,

    ln(2)(β_±−2) = b² + C(w)b⁴ + o(b⁴),
    C(w)=1/2−Σ_{j≥1} average_i m(q_{i,j}),    m(q)=3q²/(2+q²+2q⁴).

The series converges since m(q)≤(3/2)q². Finite changes to the initial weights under these hypotheses do not enter C.

## PW1988B · PROVED · Transfer of the experiment
The positive mixture of single-site perturbations gives the same order bound λ/√(1−b²) as 1963A. The sum B=Σ w_i e01_i has norm ≤1 and a single modular grade, with both right multiplier costs ≤√((1−p)/p). The word estimates, stationarity and inversion of 1965–66 and 1969A use only these bounds, the common grade and the sign-state formula. In particular every word of length j expands with total absolute site weight (Σ w_i)^j≤1, and the modular multipliers of its terms agree. The two spins are B+B* and (B−B*)/i. The spin norms are ≤1 and the discarded tail norm is O(2^(−n)) by periodicity. Thus the finite branch elimination, forward and inverse regret comparison of 1975B–E and the two-copy form of 1976A–C apply unchanged except for a fixed multiplicative tail constant: clipping uses only the tilted flip bound and the prefix comparison sums O(2^(−n)) increments. The Schmidt constraint, thermal marginal and local L_a law of 1977D–E are independent of the score coefficients. No uniform transverse digit distribution or spectral inversion by reading binary digits is used.

For generation let Z_w=[S_X,S_Y]/(2i)=Σ w_i² Z_i. Repeated commutation with Z_w on B, divided at each step by 2w_1², tends in norm to w_1 e01_1 since the remainder is bounded by (w_2/w_1)^(2k) after k steps. Subtract that site and iterate using the next largest weight. Adjoints and products give every local matrix and hence the full product von Neumann algebra.

## PW1988C · PROVED · Unrestricted upper power
Use the joint column R of 1987 with these weights. Normalize each suffix by its first weight. The first-site defect estimate needed in 1987B is uniform: the diagonal commutator of the two maps is s times the difference of right and left multiplication by the weighted Z sum with squared normalized weights, s=√((1−p)/p). Entries differing at the first site have gap at least 2(1−Σ_{j≥1}(2/3)^(2j))=2/5. The two maps have norms ≤3(1+s). The product rule therefore bounds the first-site off-diagonal norm by a constant times ||R M||. For the diagonal part, select off-diagonal first-site entries of the first output. The first-site map on diagonal blocks gives x−s y, while all later terms act on the already bounded off-diagonal part with bounded norm. Dividing by √(1+s²) controls the local diagonal distance to the thermal ray. This proves the required first-site estimate without a whole-prefix gap.

Contract the finite exceptional prefix once, at fixed cost, then use blocks of k sites with k a multiple of l. The restarted weights grow by exactly 2^k after each contraction. Incomplete blocks cost bounded factors for fixed k. Define δ_k as in 1987B at the resulting periodic phase. Its definition ranges over all remaining lengths. The proof there yields the same cap 2+2 log₂ κ+log₂(1−δ_k)/k near zero bias. Indeed the full-block norm multiplier is 2^k κ^k √(1−δ_k); insertion and telescoping require only the first-site estimate just proved. The exceptional prefix has finitely many positive weights and the local exponent remains saturated near zero bias.

In 1987C–D each projected pair now has ratio q_{i,j}. For fixed maximum lag h only finitely many such ratios occur, all strictly between zero and one. The same injectivity and normal equations yield distance squared m(q_{i,j}). The suffix perturbation after dividing by the first pair weight is bounded by a constant times (2/3)^(k−i) for block position i. Thus a fixed buffer still suffices, and the discarded orthogonal pair costs add just as in 1987D. Dividing by k and sending k through multiples of l gives the period average for each lag because only finitely many boundary pairs are omitted. Removing the distance tolerance then increasing h proves the upper coefficient in A.

## PW1988D · PROVED · Attainment
In the right-to-left sweep of 1986 use the same fixed h but at site i insert each ratio q_{i,j} in place of 2^(−j) in the minimizing pair coefficients of 1986D. At the first h steps omit corrections. Each coefficient set is bounded uniformly at fixed h. The tail after a fresh weight w has total weight ≤2w. Thus the stability induction of 1986B has finite constants depending on h, and z contracts by at most (2/3)(1+O_h(b)). The tangent halving factor in 1984C becomes the consecutive weight ratio ≤2/3. This preserves the O_h(b) bound on the tangent ratio U.

For precision the squared uncorrected tangent ratio at position i obeys
    U_i²=r_i² U_{i+1}²+2b² r_i²+O_h(b³)+o_t(1),
where t is processed depth. Indeed the preceding sign in the residual expansion contributes a flip of amplitude 2r_i, whose squared thermal factor is (1−b²)/2, and the old tangent rescales by r_i. Orthogonality on the preceding site removes the cross term. The order-b² root remainder times the O_h(b) tangent gives the stated error. Iterating with r_i²≤4/9 gives U_i²=2b² Σ_{j≥1} q_{i,j}²+O_h(b³)+o_t(1), including the uniformly vanishing initial boundary term. The sign convention is that larger indices have already been processed.

Consequently the untouched deep tangent in 1986C costs 2Σ_{j>h}q_{i,j}² in the quartic step coefficient, by multiplying U_{i+h}² by q_{i,h}². The recent flips have amplitudes 2q_{i,j} and the same orthogonal support calculation gives the step cost

    Σ_{j≤h} m(q_{i,j}) + 2Σ_{j>h}q_{i,j}².

The initial squared residual on sites n+1 to 2n is comparable to 4^(−n), and the unused tail has root norm O(4^(−n)). Taking the log step means as in 1986E averages the periodic costs. The finitely many exceptional prefix steps and fixed initialization vanish in the memory limit. The same forward reports give the lower coefficient, first for fixed h and then h→∞ by the geometric bound. This matches C.

## PW1988E · PROVED · Matched counterexample
Compare dyadic weights with a normalized tail t whose ratios repeat four copies of 2/3 followed by four copies of 3/8. The product is 1/256. Direct geometric summation gives t₁=20655/56344 and H=Σ t_i²=3041205735/12748189193<1/3. Prepend weight x and take remaining weights (1−x)t_i, where x is the unique solution above 1/2 of

    x²+(1−x)²H=1/3.

Existence and uniqueness follow from strict increase on [1/2,1], with the left endpoint below 1/3. The first ratio is at most t₁<2/3. Thus the two experiments have identical reference, signal amplitude, full score algebra, norm-one scores (align any finite prefix), and preparation Gram matrix

    ω(S_P S_Q)_{P,Q=X,Y} = (1/3) [[1,i b],[−i b,1]].

This follows by product centering and XY=iZ. In particular the mean commutator is 2ib/3. Both have the same baseline and quadratic powers. The [exact enclosure](experiments/control.txt) gives positive dyadic C and negative periodic C. Therefore even these matched data do not determine the quartic sign. The two score operators themselves differ. This result does not concern unitarily equivalent experiments or exclude an invariant using the full score data.

## PW1988F · NUMERICAL · Controls
[Integer and rational checks](checks/control.py) sum all eight starting phases. After N lags the missing positive series is at most (3/2)(4/9)^(N+1)/(1−4/9). The coefficient interval subtracts that bound from the partial coefficient before outward rounding.
