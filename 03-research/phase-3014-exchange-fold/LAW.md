# Charge-preserving readout under continuous diffusion

## Record check
[Design](DESIGN.md), [screen](bibliography/), [3013](../phase-3013-timed-register/LAW.md), [897 SLCG1](../phase-897-slew-limited-clock-gates/FINAL-MEMO.md). Reopen 3013-7 with a different interaction set. All frequencies below are angular.

## EF3014A · CONDITIONAL · Driven contract
Take the [3010](../phase-3010-distributed-reference/LAW.md) input after flagged erasure. Use the first survivor as a register R with eigenvalues 0,…,511, and let Q=R plus the sum of all remaining rail-one occupations. In each fold interval h evolve by

    ρ′ = −i[H/ℏ,ρ] − D_c[Q,[Q,ρ]] − D_r[R,[R,ρ]].

Rates are nonnegative inverse seconds. Count the processed bit at the end of each interval and keep the zero branch. One yields a uniform random estimate as in [3012](../phase-3012-rail-compression/LAW.md). Counting can equivalently be deferred with processed bits isolated. Allow a final register Fourier interval h_F with total rate D_F on R, then exact path counting. Zero survivors give uniform output. Assume instantaneous flag routing and embedding, no additional storage or preparation error. Finite dimensions suffice for each flagged branch. Propagators are trace norm contractions even on cross operators: each double-commutator exponential is an average of unitary conjugations by a Gaussian angle of variance 2D times duration, as seen entrywise. Time slicing gives the evolution by first-order expansion with vanishing accumulated error for Lipschitz controls. Accepted projections and partial traces also contract by operator norm duality.

## EF3014B · PROVED · Direct exchange and finite slew
In fold t=2,…,M simultaneously rotate blocks (|j,0>, |j−1,1>) for j=1,…,t by the real rotation of 3012B through θ_j=arcsin √(j/t). Leave other states fixed. The Hamiltonian divided by ℏ has terms i g_j(t') (r_j† r_{j−1} b_0† b_1 − h.c.), with r and b annihilators on register and active bit rails, and integrated rate θ_j. Their even bilinears act without relative fermionic signs. This pair hopping conserves Q. The Dicke recursion maps weight j to |j,0> at each ideal step. This assumes separately tunable exchange matrix elements, beyond diagonal density phases alone.

Set |g_j|≤G and |g_j′|≤S almost everywhere with zero endpoints. Peak area for duration h is the integral of min(G,Su,S(h−u)) over 0≤u≤h. Thus for area a use

    T(a;G,S)=2√(a/S) if a≤G²/S, otherwise a/G+G/S.

Take h=T(π/2;G,S) and scale that envelope by 2θ_j/π. Aggregate Euclidean caps √500 G and √500 S suffice. For aggregate caps P,L replace G,S by min(G,P/√500), min(S,L/√500) throughout the fold schedule. For the Fourier multiport choose a Hermitian logarithm with eigenangles in [−π,π] by spectral decomposition, and scale its signed generator to implement the transform with h_F=T(π;G_F,S_F) under operator norm and derivative caps. This assumes arbitrary one-body matrix control. With doubled effective caps h_F=h. At most 499h+h_F is needed after routing, with no instantaneous control jumps.

## EF3014C · PROVED · Harmonic reduction
Until the Fourier interval, the dynamics preserves differences of Q. Ideal Fourier scoring selects just adjacent weights since M≤500 and the grid size is 512. Failure trials have zero first moment. On an adjacent cross operator the common term is exactly −D_c times that operator throughout. Thus common attenuation is exp(−(M−1)hD_c) for M≥1. In the real basis all fold propagators preserve real matrices, so the score relative to the true phase stays real before Fourier noise. For a fixed erased string the initial adjacent coefficients are nonnegative and sum to at most its probability by twice-product bounds. It suffices to control a single normalized Dicke cross operator, then average with these weights.

## EF3014D · PROVED · Differential exposure
Remove the common scalar. Duhamel subtraction (differentiate noisy suffix times ideal prefix) bounds absolute score change per fold by D_r times the integral of the trace norm of [R,[R,|u><v|]] on the ideal moving pair. The suffix contracts by A and the score observable has norm at most one. Center R at a scalar z. Expanding the double commutator and using the rank-one trace norm gives a bound (a_u+a_v)² where a_u=⟨(R−z)^4⟩_u^(1/4), likewise v, by Cauchy.

For initial weights j and j+1 take z=t j/M. In the ideal prefix the processed total including the active bit has law X equal to the number of ones in t draws without replacement from the corresponding string, by equal Dicke amplitudes and conservation of that subtotal during the fold. R differs from X by at most one. The two means differ by at most one. For k=min(t,M−t), the centered X has fourth moment at most k². Indeed use the complementary sample if shorter. For k>0 reveal successive sampled bits. The conditional expectations of the final sum change by centered increments of conditional range at most one, since changing the next bit changes the forecast by 1−(k−i)/(M−i) at draw i. For such increments the conditional log moment generating function has second derivative at most 1/4 (tilted variance on an interval of length one), hence is bounded by λ²/8. Iteration and optimizing the exponential tail at λ=4x/k give two-sided probability at most 2 exp(−2x²/k). Integrating against 4x³ gives k². For k=0 the subtotal is deterministic. The fourth-norm triangle inequality now gives a_u,a_v≤√k+2.

Consequently the differential score penalty is at most B D_r h with B=sum over t=2,…,500 of 4(√min(t,500−t)+2)². Shorter records only reduce the bound. This argument does not commute register noise through the exchange.

## EF3014E · NUMERICAL · Full measurement bound
For the final Fourier interval Duhamel on a normalized state costs at most 511²D_F h_F in trace norm since centering R at 255.5 bounds each commutator by 511. Disk loss ranges over [0,4], so this costs at most twice that in risk by total variation, even for a biased final response. Use the nominal per-station graph comparison of [3010E](../phase-3010-distributed-reference/LAW.md), independent reference and graph, and real harmonic transfer before the final interval. Relative to ideal readout, a real score change δ increases the disk risk by at most 2|δ| since both radii are at most one. Thus add

    2(499 D_c h + B D_r h + 511² D_F h_F)

to the nominal bound .001441−(22/7)²/502²+.000164060204. The [integer and rational check](checks/control.py) rounds roots upward and gives B<342288. At five percent independent erasure, h_F=h, D_c h=D_r h=2×10⁻¹¹ and D_F=D_c+D_r, the [upper risk](experiments/control.txt) is below .001600466 against .001604. These post-design parameters are sufficient, with no measured device rates implied.

## EF3014F · NO-GO · Moving all noise to the end
Within one exchange block start with the equal superposition and apply a π/4 fold. Ideal output is the first basis vector and subsequent register diffusion preserves its population. During the fold positive D_r strictly reduces purity initially because the off-diagonal is nonzero: differentiating purity gives −2D_r times the squared Hilbert–Schmidt commutator norm. It cannot increase later. Unit first population is then impossible. Boundary noise alone misses this effect.

## EF3014G · OPEN · Hardware
Establish whether the exchange coefficients can be generated with bounded spatial couplings and detuning, including control of unintended transitions. The certificate does not show that a real chip supplies the needed rates, flags or noiseless preparation.
