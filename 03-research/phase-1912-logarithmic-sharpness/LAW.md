# Sharp order of reverse transfer with one hidden sign
## Record check
[Design](DESIGN.md), [screen](bibliography/), [IP1911A–B](../phase-1911-inclusion-profile/LAW.md). Write W for full SLD Fisher information, L for its restriction drop and D for the entropy curvature drop. We prove that along a sequence W/D tends to infinity and L/D is of order log(W/D). This concerns a uniform modulus, not its best constant.

## LS1912A · PROVED · A realizable rational residual
Take integer m≥2, n=4m, and λ_i=i/(8m) for i=±1,…,±2m. Use basis 0, the n indices and a last site *. For a sign σ define S_σ with diagonal 1,r_i=(1−λ_i)/(1+λ_i),1 and only off-diagonals σβ between each i and *, β=1/(16n). Since 3/5≤r_i≤5/3 and the perturbation norm is β√n, we have I/2≤S_σ≤2I. Write Z=Tr S_σ. The full density is block diagonal in a hidden qubit with blocks S_σ/(2Z). Restrict to matrices acting trivially on the qubit. The visible density is the sign average divided by Z.

Let A have real off-diagonals a_i between 0 and i only. Use tangent blocks κA/(2Z), κ=1/[4(1+‖a‖₂)]. They are centered and order dominated since ‖A‖=‖a‖₂. Set η=κ²/Z. In the notation of IP1911A write

    d_i(x)=(1+xλ_i)/(1+λ_i),    v(x)=β(1−x)/2,
    R(x)=v(x) Σ_i a_i/d_i(x),    h(x)=1−v(x)² Σ_i 1/d_i(x).

The loss profile equals

    a(x)=η [R(x)²/h(x)+R(−x)²/h(−x)].

Indeed off-diagonal sign blocks have no linear term and separate in both quadratic costs. Within each sign only the column from 0 into the remaining sites and its reverse row matter since S_σ splits off 0. The column metric before normalization has diagonal d_i,1 and couplings σv. The row replaces x by −x. Restriction cancels these couplings. Optimizing the column first in the i entries leaves the last coordinate with quadratic coefficient h and linear coefficient of modulus |R| before tangent scaling. Completing its square gives the formula after sign averaging. The metric is at least I/2, hence 1/2≤h≤1 by minimizing with last coordinate fixed to one. Also W≤4η‖a‖₂² by the inverse metric bound.

## LS1912B · PROVED · Concentration at exponential cost or less
Put k=2m+1 and define

    Q(x)=Π_i(1+λ_i x),
    P(x)=(1−x²)^(m−1) sin(k arcsin x)/(k x).

Use the continuous value at zero. The sine quotient is an even polynomial of degree at most 2m by binomial expansion. Thus deg P≤n−2. Choose

    c_i=P(−1/λ_i)/Π_{j≠i}(1−λ_j/λ_i),
    a_i=2c_i/[β(1+λ_i)].

Polynomial interpolation at the n roots of Q proves Σ c_i/(1+λ_i x)=P/Q. Hence R=(1−x)P/Q and L=a(0)≥2η.

For |x|≤1, Q≥(1−x²/16)^(2m)≥(1−x²)^(m−1), since (1−u/16)^4≥1−u on [0,1] and 4(m−1)≥2m. Consequently |R|≤2 min(1,1/(k|x|)) by the sine multiple inequality (sum the k unit phases in the geometric series). Its square has uniform-probability integral at most 8/k by splitting at 1/k. Thus D≤32η/k. Conversely for |x|≤1/(4k), k|arcsin x|≤1/2, so the sine quotient is at least 1/2. Bernoulli's inequality gives (1−x²)^(m−1)≥1/2, while Q≤1 and 1−x≥1/2. Hence |R|≥1/8 and D≥η/(256k).

The coefficient growth matters. The sum of absolute coefficients of P is at most 2^(m−1) 2^k 2^m by expanding the odd sine powers times integer powers of 1−x². Since |λ_i|≤1, |λ_i|^(n−1)|P(−1/λ_i)| obeys the same bound. In increasing node order the product of distances from node number j to all others is at least

    (8m)^(1−n) (j−1)! (n−j)! ≥ (8m)^(1−n) (n−1)!/2^(n−1).

Using log(N!)≥∫₁ᴺ log t dt shows that the reciprocal grows at most exponentially in n. Thus ‖a‖₂²≤exp(O(m)) with absolute constants, despite the near-zero nodes. We obtain

    k/16 ≤ L/D ≤ W/D ≤ 1024 k ‖a‖₂².

In particular log(W/D)=O(m), so the lower ratio is at least a constant times log(W/D) for large m. IP1911B supplies the matching upper order. No uniform linear or sublogarithmic multiplier suffices, even for references of condition number at most four and one discarded qubit.

## LS1912C · PROVED · One fixed inclusion and reference
On the Hilbert direct sum of the visible spaces take all bounded operators, with a single hidden qubit added for the full algebra. Use the block-diagonal full reference mixing the above normalized states with weights 2^(1−m) for m≥2. It is faithful normal. For direction m use only its tangent multiplied by that block's weight. Order domination persists. The full and restricted quadratic suprema scale by the same weight because all cross-block entries cost nonnegative terms without linear reward, and the optimizing block lifts by zero. Both ratios are unchanged. Tensor with a fixed type III factor with faithful normal state as in IP1911C. Slicing and constant lifts again preserve both suprema. This gives the obstruction with a single fixed reference on a type III inclusion. The finite condition-number claim concerns the finite building blocks only.

## LS1912D · NUMERICAL · Controls
[Exact arithmetic](checks/control.py) verifies the cleared rational interpolation identity by unisolvent samples, the Schur bounds at those points and the midpoint for selected sizes. [Output](experiments/control.txt). The integral and asymptotic estimates above are analytic.
