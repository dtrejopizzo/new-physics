# CLOSED · A whole-input lower bound for smooth drift
## Record check
[Screen](bibliography/). Reopen [1617 C](../phase-1617-lag-products/FINAL-MEMO.md) beyond fixed order. Range selected from convergence after analysis. Priority OPEN.

## SM1618A · PROVED · A smooth path prior with exact cancellations
Use the two-disk source of [1615 A](../phase-1615-affine-span/FINAL-MEMO.md), N independent inputs conditional on a fixed path. Both disk coordinates rotate by exp(iφ_j) before any channel. No external record of the path. No cuts, absolute second differences ≤κ radians per slot squared. Let 0<κ≤1/4, B=1/κ and L the smallest even integer ≥32B. Partition time from zero into length L blocks, extending beyond the final slot. Start with independent uniform intercept and slope on [−π,π]. In each block independently add acceleration
    U/L + (4V/L²) sign(c−t) + W
where c is the integer block center, U,V independent uniform on [−π,π], W independent uniform on [−κ/2,κ/2]. Integrate twice continuously with zero initial perturbations. The acceleration bound π/L+4π/L²+κ/2≤κ implies the discrete bound by integration against the unit triangular kernel. After this block its contribution equals
    U(t−c)+V+WL(t−c).
Indeed the sign term has integral zero and first moment about c equal to −L²/4 before scaling.

For distinct signed times with signs ±1, consider the mean exponential of the signed phase sum. Initial angles require zero signed count and time sum. At every empty block the U,V average requires those same balances on the whole suffix since times and c are integers. Thus each maximal consecutive run of occupied blocks balances separately. Each run needs at least four times. Its earlier blocks contribute only affine functions, which cancel. Consequently the surviving coefficient factors across runs.

## SM1618B · PROVED · Summing all body orders
For a balanced run of m signed times define Q=Σ sign_j j²/2, an integer by parity. The coefficients of W across its blocks sum to Q since equal unit acceleration throughout gives a quadratic modulo affine terms. At most m blocks occur. At least one coefficient has magnitude ≥|Q|/m. The squared modulus of the averaged exponential is therefore at most
    min(1,(2mB/|Q|)²),
with value one at zero. Other independent factors can only reduce it.

The sum of these bounds over all single runs of size m is at most
    C^m N B^(m−3) log(eB).
Here and below C is absolute and may increase. Fix the earliest time in N ways. All times lie within mL of it. Reserve a positive time x and a negative time y other than the earliest, possible since m≥4. Reserve one further noninitial time w. Choose the other m−4 ordered-by-time locations as a subset in at most binomial(mL,m−4)≤(CB)^(m−4) ways (handle m=4 separately), and all needed signs in ≤2^m ways. Ignoring order constraints on the reserved slots only increases the sum.

Time balance fixes D=x−y as an affine function of w with slope ±1. Distinctness excludes D=0. For fixed w, Q is constant plus Dy. Summing the displayed envelope over integral y costs ≤C(1+mB/|D|) by counting the central interval and summing inverse squares outside it. As w varies each nonzero D occurs at most once and |D|≤mL for feasible pairs. Hence the remaining cost is ≤C mB log(emB), absorbed in the claimed estimate. This includes exact quadratic resonances.

For z=(u,0), 0<u≤1, the null input is tracial on dimension 4^N. Relative to this null the likelihood operator expands in orthogonal tensor words of identities and the two off-diagonal matrix units of the first disk, each occupied site carrying a factor u times its phase character. Single-site normalized Hilbert-Schmidt norms are ≤1. Write s=u². Squared distance of the averaged likelihood from identity in normalized trace is bounded by the sum over nonempty signed supports with weight s per occupied site times squared phase coefficient. By the run factorization this is at most exp(T)−1, where
    T = Σ_{m≥4} C^m N B^(m−3) log(eB) s^m.
Indeed each set of k disjoint separated runs occurs k! times in the unrestricted ordered product. For CBs≤1/2 this gives T≤C' N B log(eB) s⁴. No truncation in support size is used.

## SM1618C · PROVED · Matching minimax order
Choose s=c min(1/B,(NB log(eB))^(−1/4)) with c sufficiently small. Trace distance from null is ≤√(exp(T)−1)/2≤1/2 by Cauchy. Every collective measurement, including any common channel and adaptive readout, has variation distance at most this. The deterministic worst risk dominates the equal prior mixture of the null and this path ensemble. Their targets X=zz* differ by s in Frobenius norm. Nearest-target testing gives squared risk ≥s²/16.

Combining with [1616 C](../phase-1616-hidden-resets/FINAL-MEMO.md) and [1617 B](../phase-1617-lag-products/FINAL-MEMO.md), whenever B³≤N log(eB), B≤N, the minimax squared Frobenius risk is
    Θ(1/N + κ⁴ + 1/√(NB log(eB))).
The upper assumes access to fixed calibrated independent bounded unbiased local vectors as in 1617. The lower allows unrestricted input measurements. For κ=N^(−1/4) the last term dominates, giving order N^(−5/8)/√log N. Thus in this range higher orders cannot improve the pooled reconstruction rate even though the estimator uses nonlinear adaptation. This does not imply that its constant is optimal or that measuring four isolated copies is sufficient.

For B³>N log(eB) the series argument gives only the additional lower term of order B^(−2). The missing range where pooling still exceeds the regular floor remains OPEN. Drift on an independently observable standard, correlated thermal implementations and unknown calibration are outside the matching assertion. No device or universal uncertainty conclusion follows.

## SM1618D · NUMERICAL
[Exact checks](experiments/local.txt) verify the two integrated ramp coefficients by midpoint integration on unit cells for U,V, enumerate signed supports up to 16 slots and test the reserved-pair identity including three-run configurations. Next test finer random offset scales inside the slope mixing blocks against high-order clusters. All gates OPEN.
