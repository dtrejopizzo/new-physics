# CLOSED · An explicit but impractical synchronized schedule

## Record check

[816 CRG2–4](../phase-816-clock-rigidity/FINAL-MEMO.md) used compactness without a margin. [815](../phase-815-private-timing/FINAL-MEMO.md) specifies legal private timing. [811 HDR3–4](../phase-811-harmonic-drift/FINAL-MEMO.md) supplies the two-copy scores. [Sources](bibliography/README.md), [rational checks](checks/menu.py), [receipt](experiments/menu.txt). The binary rounding and the illustrative field accuracy were chosen during analysis. Priority OPEN. This certificate is intentionally conservative.

## FCD1 · PROVED · A legal lag menu

Use units R=1, two copies, private scheduling, and the hidden clock model of CRG1. Put

    n=10^800, M=10^2500, ε=10^(−5000).

If Ω≤π+ε, take M possible centers i/n, 0≤i<M. For any mixture of admissible paths at least one of the following real expectations has magnitude greater than ε:

    C_j(k)= E [ Σ_{i=0}^{M−1−k} cos(j(φ((i+k)/n)−φ(i/n))) / M ],
    j=1,2 and n≤k<M.

Only two selected times will actually be used per block. The assertion concerns the largest absolute expectation after averaging over arbitrary blocks, not the average of their separate maxima.

### Quantitative spectral step

Suppose all the specified expectations are at most ε in modulus. The full real autocorrelation polynomial with coefficients C₁(|k|) is nonnegative by averaging squared moduli and their reflection. Truncate before n, add 2Mε to the constant term and divide by 1+2Mε. The result is nonnegative and normalized. As in CRG2 factor it into the squared modulus of a unit vector polynomial of length n. Its first coefficient is at least

    (1−1/M) cos((π+ε)/n)/(1+2Mε).

The difference from the top eigenvalue cos(π/(n+1)) is at most 20/n³ by the mean value bound on cosine and the stated sizes. The gap to the next eigenvalue is ≥1/n² by the sine product identity and sin x≥2x/π on [0,π/2]. Consequently the factor is within √(40/n) of the top sine vector after phase alignment. Every lag inner product changes by at most twice this. For 0≤k<n the sine vector overlap is a Riemann sum for

    F(t)=(1−t)cos(πt)+sin(πt)/π,  t=k/n.

Its error is ≤100/n: the integrand 2 sin(πx)sin(π(x+t)) has both first derivatives bounded by 4π, the mesh is 1/(n+1), and replacing k/(n+1) by k/n moves the endpoint and argument by ≤1/n. Undoing normalization costs ≤2Mε.

Reflect each real lift over the last center, repeat periodically and randomize time origin uniformly on this period. This stationary lift has the same speed cap. At grid lags at most two, the period average sampled at grid origins differs from the original zero-padded correlation by at most 10n/M, counting boundary terms on both halves. Passing to continuous origins and interpolating the lag costs at most 50/n for either harmonic by Lipschitz continuity. Rescale the reflected lift by π/(π+ε) to cap speed by π, changing either cosine by at most 4ε on these lags. Hence the stationary first correlation is within 10^(−350) of F throughout [0,1] and of zero on [1,2]. Its second correlation at one is within 10^(−350) of zero.

## FCD2 · PROVED · Finite switching approximation

Write v=φ'/π for this stationary lift, |v|≤1. Choose a random-origin mesh of spacing h=10^(−75), independently of the path. In each mesh cell round its average v to a sign independently conditional on the path and mesh, with conditional mean that average. Write σ for the resulting stationary step process. For two consecutive averages X,Y, stationarity and Taylor expansion give

    E X² = 1−2h/3 + error,      E XY = 1−2h + error,

each error bounded by 100h². Indeed for t=h,2h use 1−F(t)=π²t²/2−π²t³/3 up to 30t⁴ (differentiate F or expand the two terms). The squared average over length t has expectation 2(1−C₁(t))/(πt)² up to π²t²/12 by the fourth-order cosine bound, where here C₁ is the stationary correlation. Use E XY=2 E[(X+Y)/2]²−E X². The spectral error divided by h² is below h².

The switch intensity is λ=(1−E XY)/(2h) since neighboring roundings are conditionally independent. The expected absolute pointwise rounding error averaged over the mesh is 1−E X², by |σ−v|=1−σv. Integrating σ at speed π gives stationary increment correlations D_j. With this mesh the deviations of λ from one, D₁ from F on [0,1], D₁(2) from zero and D₂(1) from zero are all ≤ρ=10^(−65), by integrating the velocity error over at most two time units.

## FCD3 · PROVED · Quantitative contradiction

Use CRG3 switch averages E_* for this stationary sign process. Put H(t)=σ(0−)∫_{−t}^0 σ(v)dv and d(t)=t−H(t), nondecreasing with slope between zero and two. Let s=sin πt, z=cos πt, S=sin πH(t), Z=cos πH(t). As proved by the derivative jump identity in CRG3,

    D₁''+π²D₁=2πλ E_* S,    D₂''+4π²D₂=4πλ E_* sin(2πH).

First, D₁(1/2) by variation of constants gives

    0≤∫₀^(1/2) z E_*(s−S) dt ≤ 2ρ.

For each switch, s−S≥2d(t)² there by the sine difference formula and |H|≤t. During the last d(1/2)/4 of that interval, d(t)≥d(1/2)/2 and z≥2(1/2−t). Thus E_* d(1/2)^4≤64ρ and E_* d(1/2)≤10^(−12). In particular H(t)≥1−t−d(1/2) for t≥1/2. For earlier times H(t)≥t−d(1/2). At all times S≥−π d(1/2).

Next, the sign correlation r(t)=E σ(0)σ(t) has distributional derivative −2λ E_*[σ(0−)σ(−t)] by summing jumps. Integrating to one gives λ E_* d(1)=λ−1+(1+r(1))/2. Also

    1−D₁(2) ≤ π E |∫₀¹ [σ(t)+σ(t+1)]dt| ≤ π(1+r(1)).

Hence E_* d(1)≥1/7. On 0.97≤t≤0.98 this implies E_* d(t)≥0.08.

Finally the signed integral I=∫₀¹ s z² E_*(s−S) dt has |I|≤100ρ. To see it, write G=λF−D₁, so G''+π²G=2πλ(s−E_*S) and |G|≤2ρ. Integrate by parts twice against s z²=(sin πt+sin 3πt)/4, zero at both endpoints. The endpoint derivatives have magnitude ≤π and the remaining integrand multiplier has modulus ≤2π². On the other hand variation of constants at one gives

    D₂(1)=1−λ+2λ ∫₀¹ sin(2πt) E_*[sin(2πt)−sin(2πH)] dt.

The integrand before averaging equals 4s z²(s−S)−4s z S(Z−z). The second term may be negative on the first half. There |Z−z|≤πd(1/2), so its integral in expectation costs at most 4π·10^(−12). On the second half Z≥z and |Z−z|≤2, hence the negative part costs at most 8π·10^(−12). On [0.97,0.98], s≥0.04, |z|≥1/2 and S≥s−πd(1/2) whenever H≥1−t−d(1/2) and H≤t. Also Z−z≥2d(t)² for H≥0 by the cosine difference formula. For H<0, d(1/2)≥1−t≥0.02, so the missing lower bound 2d(t)² is at most 400 d(1/2). Thus the contribution on this interval, allowing a total error ≤1000·10^(−12) across the whole integral, is at least

    0.01 · 4 · 0.04 · (1/2) · 0.02 · 2 · 0.08² = 2/9765625

by Jensen. This contradicts |D₂(1)|≤ρ. The finite design therefore has the asserted margin.

## FCD4 · NUMERICAL · Shot budget for a specified accuracy

Choose one lag uniformly from n through M−1 and one index uniformly from zero through M−1. If the second index would be outside the block, report zero and skip the pair. Otherwise choose target order privately and fairly. Compute both normalized harmonic products of HDR3. Multiply by M−n and place them at the selected lag, with all other entries zero. Use block spacing M/n+1. Thus for each edge angle θ the mean vector has entries exp(ijθ) times the real C_j(k) averaged over blocks. At least one has modulus above ε. With single-copy T=2/5 each entry has second moment ≤10⁴ M. All selections are independent for each predetermined path.

For the unit Lipschitz field on the circle with range h_field=1/2, use 64 consecutive grid edges of length 1/64. Per edge use B=10^15100 independent blocks. By summing second moments over entries and edges, the chance any mean error exceeds ε·10^(−6) is at most

    64 · 2 M² · 10⁴ / [B (ε·10^(−6))²].

Choose the largest observed magnitude on each edge. Its true magnitude exceeds ε/2 on the good event. Halve the principal argument of its square and divide by its harmonic order. Since |θ|≤π/128, there is no branch ambiguity and each angle error is below 10^(−5) (the complex relative error is at most 2·10^(−6)). Multiply successive edge estimates from an arbitrary origin, then hold each value on its following grid cell. Integrated squared chord error modulo rotation is at most (64·10^(−5)+1/64)² on the good event and at most four otherwise. The receipt verifies a conservative bound below 0.01. Maximum input cost is 64 B pairs of acquisitions, or 1024 B electrons. This is a sufficient bound, not a lower bound on required shots. It does not demonstrate feasibility at 100000 trials. The next issue is designing a much smaller separating menu.
