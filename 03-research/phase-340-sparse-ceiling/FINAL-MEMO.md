# CLOSED · Exact sparse lifts of the occupation contrast

## Record check

[339-1](../phase-339-missing-contexts/FINAL-MEMO.md) reopens by requiring local validity on all preassigned tables. [Search](bibliography/). Priority OPEN. Use MCT1 packets and signs. No fixed-charge promise. We count positive-probability joint settings in a state-independent single-trial design. Private random score processing is allowed. Local responses depend on their own signed setting only and shared randomness independent of settings.

## SCL1 · PROVED · Complete correlation coefficient region

Write c_xy=(−1)^(xy). Require expected score F=Σ c_xy ⟨A_x B_y⟩/4 on every preparation and local upper bound 1/2. The possible coefficients w of raw products U_xs V_yt, including sampling probabilities, are exactly

    16 w_xs,yt = c_xy s t + z_xy,
    Σ z_xy = 0,    Σ |z_xy| ≤ 2.

This describes the projection onto correlation coefficients. Arbitrary marginal additions need not be valid.

**Reduction.** Expand each conditional mean score on the two signs in 1,U,V,UV. The total constant vanishes on the maximally mixed four modes. Average a local table with its simultaneous output flip to cancel linear terms. Hence the correlation part alone has local upper bound 1/2. On the physical side I,C,A₀,A₁ are linearly independent by vacuum, double and single sectors, and likewise on the right. Their tensor coefficients are identifiable by states within local number blocks since all terms preserve local charge. Therefore w must reproduce the target bilinear coefficients exactly.

Put D_xs,yt=4st w_xs,yt and transform deterministic outputs to a_xs=sU_xs, b_yt=tV_yt. Then aᵀDb≤2, each block sums to c_xy, and physical charge cancellation requires

    Σ_yt t D_xs,yt summed also over s = 0 for each x,
    Σ_xs s D_xs,yt summed also over t = 0 for each y,
    Σ_xsyt st D_xs,yt = 0.

**Forced balance.** Set b_yt=b_y independent of t. The sum over x,s of absolute row responses is at most two by optimizing a. The aggregated rows already attain two in absolute sum since c b has one zero and one entry ±2. Whenever row x aggregates to zero both signed responses must vanish. Choosing b orthogonal to row x of c shows that (Σ_t D_xs,yt)_y is proportional to that row, say with factor p_xs. The second charge equation and invertibility of c force p_x+−p_x−=0 for both x. The block sums give p_xs=1/2. Transposition gives the same column balance. Consequently D_xs,yt=(c_xy+st z_xy)/4 and the last equation gives zero total z.

**Sharp remaining constraint.** Each transformed local pair has half-sum and half-difference (m_x,n_x), exactly one ±1 and the other zero. Write (p_y,q_y) on the right. The rescaled score is

    mᵀ c p + nᵀ z q.

Choose n,q supported on one coordinate each. The complementary single c entry and that z entry can be aligned independently, giving 1+|z_xy|≤2. If two entries of z are positive and two negative, their sign matrix factors into row and column signs (product +1), so full n,q achieve Σ|z|≤2. Otherwise zero sum and the single-entry bound imply the same by using the sign with at most one strict occurrence. Conversely the all-mean case has maximum two and the all-difference case is bounded by the absolute sum. In every mixed case at most two terms contribute, each at most one. This proves sufficiency for the correlation score. Local equality is attained by all-mean CHSH maximizers.

## SCL2 · PROVED · Minimum twelve with no increase in score range

Each block has four nonzero coefficients unless |z_xy|=1, when it has two. At most two blocks can reach that endpoint. Twelve therefore suffices and is necessary even allowing marginal terms, since absent pairs have zero product coefficient. Equality requires exactly one +1 and one −1 with the other two zero. There are twelve ordered choices. The [check](checks/ceiling.py) independently tests every extremal minimum design on all 256 local tables and verifies the physical operator coefficients. It also tests the balanced eight-pair endpoint attempts, all of which allow local score one.

For example take z=(1,−1,0,0) in row order. Draw x,y uniformly. For x=0 draw s fair and set t=(−1)^y s. For x=1 draw both signs independently fair. This realizes probabilities |w| since each block has mass 1/4 and nonzero coefficients have sign c_xy st. Return c_xy st UV. Thus the bounded ±1 output has exactly the original uniform law on every common input. With fresh independent draws the local bound holds conditionally on every past history under the stated independence.

## SCL3 · PROVED · Common electronic response

For a fixed binary parity response with conditional mean α+βU+γV+δUV the same signed score has mean δF. Indeed the change from uniform signed weights is z_xy/16. Its constant term cancels by zero sum, and summing either single occupation over its signs leaves twice the same local charge independent of axis. The product change likewise couples only the two charges and vanishes. Uniform signed weights cancel all lower terms. This identity permits arbitrary common joint electronics on physical inputs. A joint processor of classical local outputs may violate locality and is outside the local bound. No robustness against setting leakage follows.

## OPEN

The correlated signs can disclose a remote sign. Reprice the designated-hit audit under sparse sampling, including the entropy and retrieval cost of hiding the designation. No multi-copy or nonlinear support lower bound is claimed.
