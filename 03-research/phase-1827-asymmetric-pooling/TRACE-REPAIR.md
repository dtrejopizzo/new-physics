# Two-axis rigidity including mixed flags

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827Z](CONCENTRATION.md) by allowing flag transfers. AP1827D–F remain retracted. This result is for the two-axis mean only. The quantitative slack and perturbation radius were chosen after the initial comparison. [Exact checks](checks/trace.py) and [output](experiments/trace.txt).

## AP1827AB · PROVED · Balanced trace
Use the center of the two-axis disk and η=4/5. On each of n active copies trace out one balanced orbital as in FLAGS, leaving two partners and a flag. Allow an arbitrary additional missed projection P of rank r in these triples and collective decoding. Write I for the arithmetic mean of the two retained directional quantum informations. With T_i the trace of the local block of P and g=4/15,

    I ≤ g [2n − 2r/3 − Σ_i T_i(3−T_i)/200].

Thus the mean divided by η² is at most (3n−r)5/18. Equality in this latter comparison requires and suffices that whole triples be kept or discarded. Other wholly omitted copies contribute zero. At 3n−r=2N this bounds J by 5/9. It does not bound each direction separately or assert simultaneous attainability by a finite classical decoder.

### Tests
Use the flagged center and swap score of [FLAGS](FLAGS.md), retaining its exact partial trace only. Work on the real state Hilbert space of Hermitian columns. A commutator test pairs a donor matrix with [X,a(Pj)] in the real state inner product, for orbital j and estimator X. It vanishes on retained even estimators. Subtracting the dual of the test from the score gives an upper bound on information by the squared norm of the remainder. This follows by completing the square in the score variational formula. For one site diagonalize the partner compression, with eigenvalues p,q. Write f for the flag diagonal, t=p+q, T=t+f. The off-diagonal flag-partner column is unrestricted. Use

    m=(p²+q²)/t,   z=(p−q)²/t,
    A=1.3−0.3m+2z,   B=1.3−0.3m−z/2.

At t=0 set m=z=0. For a phased swap H in these coordinates let its diagonal be d,−d. Use the partner commutator donors of AP1827Z with H replaced by H' having diagonal multiplied by a and off-diagonal by b. For the flag use c(g/k)[S,a_flag], with S=λH on the site, k=8/9 and c=2/3. Choose a=(1−cf/2)/A and b=(1−cf/2)/B. Since 0≤z≤m≤1, both are at most two. H' has squared operator norm a²d²+b²(1−d²). The pairing with the original score in units g is

    t [ad²+b(1−d²)] + cf.

This uses the orthogonal partner commutators of squared norm g, and the flag commutator of squared norm k, which changes flag occupation rather than partner count.

### Costs in units g
For the local diagonal partner component the cost is a²d²[p²+q²+2(p−q)²], including vacuum. For the off-diagonal component it is b²(1−d²)t²/2. The normalized flag diagonal row is λH/2 times cf, by acting on empty and occupied flags. It adds c²f²/2 and cross term cft[ad²+b(1−d²)]. These follow by projecting the opposite single entries onto Hermitian pairs as in AP1827Z. The flagged vacuum value for the partner component is −2λad(p−q), and the flag diagonal vanishes there.

Local mixed rows are disjoint from these terms. Partner donor to flag cancels by λ(0)+(2/3)λ(1)=0. Flag donor to partner has raw cost at most 0.45c² per squared coefficient. Indeed occupied flag and empty partners contribute the squared ratio 4 with probability (2/5)(1/5), and occupied flag with one matching single contributes with probability (2/5)² to the unsupported double. Multiply the sum by (5/3)²g/k². The swap is unitary on singles, so this holds for any recipient vector. The [local audit](checks/trace.py) evaluates both diagonal and swap inputs including vacuum. Complex phases follow by partner rephasing.

For an external creation with supported vacancy probability e, unsupported vacancy probability h and occupied/vacant ratio R, the factor per donor norm squared is

    e(1+R)²/(1+R/R_donor) + h.

The two orders add by CAR. The output/input probability ratio is R/R_donor, yielding the denominator by Hermitian projection. For partners use (e,h,R)=(1/5,2/5,2), for flags (3/5,0,2/3). Partner donors therefore cost at most 1.3 times their squared norm and normalized flag donors at most 0.45c² in units g. To check orthogonality use the original basis, where the flag donor swaps a single as it removes the flag. No reverse can restore this by simple creation. Partner-to-partner reverse terms vanish by the independent zero means of the flags. For a fixed donor site the partner matrix H' multiplies the transfer coefficients by a scaled unitary, so the bound uses its squared norm without requiring orthogonal exterior rows. Different sites' local tests are centered.

The squared exterior mass for partner donors is at most t−p²−q² by idempotence. The combined local mixed and exterior flag-donor mass is f−f². Thus the entire cost charged to this site is at most

    t [d²(Aa²+cfa)+(1−d²)(Bb²+cfb)] + c²[f²/2+0.45f(1−f)].

### Polynomial certificate
Subtract the cost from twice the pairing. Average over the two directions, using mean d²≤1/2 and A≥B. The resulting saving in units g exceeds or equals 2T/3 plus

    t[(1−f/3)²(1/A+1/B)/2−2/3] + f(21−f)/45.

This excess is at least T(3−T)/200. For t=0 this follows directly. Otherwise put α=10tA, β=10tB. After subtracting the claimed slack and multiplying by 45αβ the polynomial is

    25t²(3−f)²(α+β) + [f(21−f)−30t−45T(3−T)/200]αβ.

Its separate degrees are bounded by (6,6,2). The replay evaluates it on the corresponding equally spaced tensor grid and solves the three univariate Bernstein interpolation systems by exact elimination. Distinct nodes ensure uniqueness, and all 147 coefficients are nonnegative. Since Bernstein basis functions are nonnegative throughout the cube this is a continuum proof. Summing gives the bound. Equality without slack forces T=0 or 3 at every site, so projection idempotence gives independent whole triples. Their score norms give the converse.

## AP1827AC · PROVED · Small heterogeneous imbalance
Replace balanced weights by (1±x_i)/2 with |x_i|≤ε=1/10000. The unpenalized two-axis ceiling above persists, with equality exactly for whole triples retained only at balanced sites. This radius is sufficient only.

Use the partial trace table in [IMBALANCE](IMBALANCE.md), independently obtained by expanding each branch wedge. In the original basis the center changes relatively by at most ε, with identical support and unchanged partner single weight sum at each flag. The tangent is multiplied by y_i=√(1−x_i²). In every test freeze the donor density at balance, multiply its functional by y_i, and use actual spectators. These still vanish on retained estimators. The local residual functional therefore scales by y_i. Local centering holds because commutators kill identity.

For local Hermitian functionals the reciprocal norm weights on the partner swap entries are unchanged since the denominator is the sum of the single weights. Only other entries can increase cost. Their balanced squared cost is bounded by both the whole local residual cost and the local test cost, since the original tangent occupies only the swap entries. In units g the former averages at most 2−2T/3 by the nonnegative external cost accounting in AP1827AB. The latter is at most 16T: the partner part costs at most 12t, its flag cross term at most 2t, and flag plus mixed terms at most f. Thus the average local increase is at most 17ε min(T,3−T).

Group external transfers by unordered site pair. With both endpoints balanced and coefficients scaled by their donor y_i, let M be the sum of squared ordered projection entries for this pair. Raw squared cost is at most 8.8M in units g, since dropping the Hermitian denominator gives at most 2.2 per partner donor times ||H'||²≤4, and the flag cost is smaller. Ordered transfers are disjoint before projection in the original basis after contracting the donor coefficients. Changing the recipient density changes each raw amplitude by at most ε times its balanced magnitude: the two recipient weights enter with the same phase, and unsupported creation has just one weight. Thus the error norm before changing the test norm is at most ε√(8.8M). The actual two-site test norm is at least 1−ε times the balanced norm. By the triangle inequality the extra squared cost over the balanced projected cost is at most

    8.8 M [((1+ε)/(1−ε))²−1] < 36 ε M.

Balanced projected costs with the y_i factors still obey the original bounds by reverse cancellation. Distinct site pairs stay orthogonal by site charge. Summing M counts each exterior row once, bounded locally by min(T,3−T) since the exterior mass is Tr(Q−Q²) for the local compression Q. The combined increase is therefore at most 53ε min(T,3−T), strictly absorbed at interior traces by the slack since 53ε<3/400. For whole triples the information retained scales by y_i², proving the equality claim.

## Open boundary
These two-axis results do not reinstate the withdrawn one-direction claims. Larger imbalance and planes without local omissions remain open in general.
