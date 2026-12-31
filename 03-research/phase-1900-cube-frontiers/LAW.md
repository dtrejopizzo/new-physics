# Exact limiting frontiers after rare sign surgery
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RC1899A–C](../phase-1899-rare-cube/LAW.md), [component normalization](../phase-1895-stable-record/LAW.md), [ensemble transfer](../phase-1898-reverse-record/LAW.md). The new question concerns both optima on the same modified system. Use n=16m, y_i=(1+i/n)/256, x_i=1−y_i, D the product density, b_i=1/√n and the sign change at weight m. Use X_i for the original signed flips and X̂_i for the modified ones. Write d_i=√n l_i ∈ [1−2^(1−m),1]. These are normalized supports, not success probabilities.

## CF1900A · PROVED · Calibrated upper bound
A calibrated record has sign effects with margins η_i X̂_i. Its weighted normalized support is V=Σ η_i/√n. Average by simultaneous outcome sign changes and diagonal sign conjugations as in RC1899B. The averaged effects are 2^(−n) D_s G D_s with G positive, unit diagonal and edge entries η_i σ_i(S). Conversely every such G works by character orthogonality.

Let P be a diagonal probability uniform inside each layer, assigning mass r_k² to layer k≤m, with r_k≥0 and Σ r_k²=1. The symmetry X=Σ X_i/√n has norm one by anticommutation. Consequently

    1 ≥ Tr X √P G √P
      = (2V/n) Σ_{k=0}^{m−1} r_k r_{k+1} √((n−k)(k+1)).

Indeed both signs coincide on these edges and each direction has binomial(n−1,k) edges between the layers. Take equal r on the last h+1 layers for 1≤h≤m. Since the edge weights increase up to the middle,

    V ≤ n(h+1)/(2h √((n−m+h)(m−h+1))).

Taking h→∞ with h/m→0 gives limsup at most 8/√15.

## CF1900B · PROVED · Matching Gram construction
On the subset basis let A=Σ E_i*/√n be the signed raising operator of the original slots. Then A²=0 and A*A+AA*=I by the canonical relations. Thus Q=A*A and R=AA* are complementary layer-preserving projections, with diagonal (n−k)/n and k/n on layer k. Write A_k for the map from layer k to k+1.

Set η=√n/(2√(m(n−m+1))). On layers 0 through m build a positive matrix by adding, for each k<m, the following block on those adjacent layers:

    [ a_k Q_k                 η√n A_k* ]
    [ η√n A_k                 b_{k+1} R_{k+1} ],
    a_k=n/(2(n−k)),     b_{k+1}=n/(2(k+1)).

Positivity follows from the partial isometry A_k since a_k b_{k+1}≥nη². Each incident block contributes 1/2 to each diagonal entry in its layer. All required low edge entries are exact. Add η times the all-ones matrix on the union of layers m through n, extended by zero. This supplies the high edges and adds η≤1/2 on layer m and above. Fill remaining diagonal slack positively. The resulting G meets A and gives V=√n η. Hence

    lim V_cal = 8/√15.

The optimized measurement uses the full cube, including the cutoff layer.

## CF1900C · PROVED · Delayed support by diagonal repair
Write c_i=1/(2√(x_i y_i)), a_i=b_i c_i/d_i, L=√Σ a_i². In the isolated tasks the frequency components of the signed parent are unchanged by the surgery. Their denominators are multiplied by d_i. Thus by ST1895B and SF1893B the weighted operator for answer string s is √D (Σ s_i a_i X_i) √D. In particular the unrestricted support is at most L, since the middle operator has norm L. For a lower bound one may replace d_i by one in the optimized support: any individual answer with negative contribution can be reversed without changing the others, so the support is monotone in these positive coefficients.

Let L₀²=Σ b_i² c_i², p_i=b_i² c_i²/L₀² and Z=Σ √p_i X_i, a symmetry. Set S=(I+Z)D(I+Z)/2. It is positive of trace one and ZS=S. Its diagonal entries are

    S_{zz}=D_{zz}(1+q_z)/2,    q_z=Σ p_i D_{flip_i(z)}/D_{zz},

where the numerator denotes the diagonal probability after flipping bit i. Scale by diagonal T with entries √(D_{zz}/S_{zz}) to obtain S'=TST with diagonal D. The ensemble 2^(−n) D_s S' D_s sums to D and defines a record by sandwiching with D^(−1/2). Its objective with unmodified denominators is L₀ Tr Z S'. Since (I−Z)S=0,

    1−Tr Z S' ≤ 2 Tr (T−I)² S
                ≤ (1/2) E_D (q−1)²
                = (1/2) Σ p_i² (4 c_i²−4).

The first inequality expands both factors around I. The second uses |√u−1|≤|u−1|. Under D the ratios are independent with mean one and variance (x_i−y_i)²/(x_i y_i). The loss is O(1/n) since all c_i are uniformly bounded and p_i=O(1/n). Also L≤L₀/(1−2^(1−m)). Taking the Riemann integral gives

    lim V_free = √[64 log(255/127)].

Indeed integrate 64/[(1+t)(1−(1+t)/256)] from zero to one. The asymptotic support ratio is √[15 log(255/127)] > 3. This separation concerns one record with subsequent question selection in both strategies. It is specific to these marginals and tasks.

## CF1900D · NUMERICAL · Finite separation
At n=2048, h=16, the [rational script](checks/control.py) certifies V_cal < 2.327 and V_free ≥ 6.358. It rounds each c_i² down and c_i⁴(4c_i²−4) up before summation, then takes an integer square root downward. [Output](experiments/control.txt). No exponential-size matrix is constructed. This is an analytic protocol, not a device or shot-budget certificate.
