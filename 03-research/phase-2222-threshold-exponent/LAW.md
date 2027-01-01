# Partial decoding with two exact prices
## Record check
[Design](DESIGN.md), [GS comparison](bibliography/), [all hits](../phase-2215-coherent-selection/LAW.md), [single-bank reduction](../phase-2221-nonorthogonal-anchors/LAW.md). The last reduction is used only for the application.

## TE2222A · CONDITIONAL · Operational model
Under NA2221A–B with independent identical root records the worst wrong declaration for one specified bank is G, the following guessing probability. Given n independent draws of a finite ensemble with prior-weighted positive matrices R_x on a finite dimensional space, sum ρ of trace one, output guesses at exactly h distinct indices and obtain at least r hits. Allow any joint POVM. Assume 0<r<h<n and put α=h/n, β=r/n. An erasure flag may be included in R_x. Shared side information invalidating the product model is excluded.

## TE2222B · PROVED · Upper bound
For one draw allow abstention. Write a for answer probability and c for unconditional hit probability. Their attainable set K is compact convex by linearity and compactness of finite POVMs. For real s and t≥0 set z=exp(s), y=exp(t) and

    W=max_K (1−a+z(a−c)+zyc),    L=inf_{s,t} (log W−αs−βt).

Then G≤exp(nL). Indeed the reward operators are ρ for silence and z(ρ+(y−1)R_x) for answer x. The minimum trace of a common Hermitian upper bound equals W by finite SDP duality (strict feasibility by uniform effects and a large scalar dual). Tensoring this bound dominates each word reward since the factors are positive and independent. Its trace is W^n. On success the exponential reward is at least z^h y^r. The same reasoning works when s is negative because the answer count is exact.

## TE2222C · PROVED · Attaining the tilted means
The minimum exists. For u=s+t the objective dominates max(0,u+log p)−αu+(α−β)t by silence and always guessing a label of prior p>0. This grows without bound at infinity. For any active POVM at the minimum the log reward gradient is

    (z(a−c+yc), zyc)/W.

Active gradients form a compact convex set since active pairs form a face and W is common. The directional derivative of log W is their maximum scalar product with the direction. Active pairs give the lower bound. For the upper bound take optimizers along a vanishing step subsequence, use compactness to get an active limit and uniform first-order expansion near the minimum. Thus for t>0 the set contains (α,β), since otherwise strict separation gives a descent direction. At t=0 it intersects the ray (α,β+v), v≥0. Otherwise strict separation from the closed ray gives a direction with nonnegative second coordinate whose maximum gradient product lies strictly below its product with (α,β), again impossible. A single randomized POVM therefore realizes the required gradient.

## TE2222D · PROVED · Lower bound
Apply that POVM independently. Fill blanks or truncate by index whenever necessary, without observing correctness. Under exponential reweighting the three probabilities are proportional to (1−a,z(a−c),zyc). For t>0 the counts (n−h,h−r,r) are their means. The probability of these counts is at least 1/((n+1)(h+1)) by first counting answers and then conditional hits. Each binomial with integer mean has a mode there by the successive probability ratio, hence mass at least the reciprocal number of outcomes. Undoing the tilt on this event multiplies by exp(nL). At t=0 the answer mean is h and the conditional hit probability is at least r/h. Couple by uniform draws to dominate the binomial at r/h and undo the tilt on exactly h answers. Consequently

    exp(nL)/((n+1)(h+1)) ≤ G ≤ exp(nL).

For ratios converging inside the open triangle the log success per draw tends to L at the limiting ratios by locally uniform coercivity in C. This does not imply finite-block optimality of independent readout.

## TE2222E · PROVED · Transition
Let B(a)=max c at answer rate a. It is concave and continuous in the interior. For β<B(α) use a slightly smaller rate with c>β and fill missing answers. The law of large numbers gives success tending to one. For β>B(α) the active gradients at zero are K and miss the ray in C, so L<0. At equality L=0 by Jensen applied to a pair (α,β), with zero prices attaining zero. The polynomial lower bound alone leaves the boundary limit undecided.

## TE2222F · PROVED · Cyclic frontier
Take the four equiprobable one-electron vectors of CS2215D with amplitudes √p, √q i^x, √q i^(2x), √q i^(3x), p=1−ε, q=ε/3, 0<ε<3/4. Average over cyclic shifts with corresponding answer relabeling. For seed effect M of guess zero, summing its four diagonal-unitary translates removes off-diagonals, so u_j=4M_jj lies in [0,1]. Write p_j for the four weights. Then a=Σp_j u_j and c≤(Σ√(p_j u_j))²/4 by positivity of each two-by-two minor. A rank-one seed with positive amplitudes √u_j/2 attains this. Equalize p_j u_j up to caps, since transferring mass from a larger to a smaller unsaturated coordinate increases the square-root sum. Hence

    B(a)=a for a≤4q, and (√(a−ε)+√(3ε))²/4 otherwise.

## TE2222G · NO-GO · Neither endpoint suffices as a linear rule
For ε=.01 and a=.49, B=.1875. Perfect confidence would predict .49 if extrapolated. Forced guessing scaled by a gives less than .17 since √.99<1 and √.03<.174. At β=.18 the forced linear rule misses achievable success tending to one. At β=.20 the confidence rule misses exponential decay.

## TE2222H · NUMERICAL · Exact arithmetic example
With ε=.01, z=1/2, y=21/5, b=z(y−1), D=1−z−b/4, maximize 1+(z−1)a+bB(a). It increases through the first branch and the second has derivative −D+b√(3ε)/(4√(a−ε)). The maximum at a=ε+3εb²/(16D²)=.49 gives W=211/200. Tilted counts for n=844 give h=436 and r=315. They certify minimizing prices by convexity of log W (maximum of log sums of exponentials). The initial n=211 check failed because the hit mean was 78.75. Scaling all counts by four preserves ratios. [Exact replay](checks/control.py) bounds G below by the unweighted multinomial event and above by W^n/(z^h y^r). For comparison assume independent honest readiness .9^4 and independent conditional correctness .99^4 per row, selecting the first h ready rows. The product of the two binomial tails gives honest success. [Output](experiments/control.txt) floors probabilities in specified units. These parameters are illustrative, without detector validation or a whole-protocol error guarantee.
