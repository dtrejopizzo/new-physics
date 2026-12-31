# Spectral spread and collective routing

## Record check
[Design](DESIGN.md), [screen](bibliography/), [DB–DC](MIXING.md), [DD](INCIDENCE.md), [FS](HYBRID-STABILITY.md), [CZ–DA](RIGIDITY.md), [CD](FULL-TRIPLES.md). A trial coefficient .205 without a mixing charge failed the chosen comparison near two leading weights .641 and two zero weights. The planes, corner cuts and examples were selected after inspection. [Rational replay](checks/spectral_spread.py), [output](experiments/spectral_spread.txt). Priority OPEN.

## AP1827FT · PROVED · Upper cutoff on mean leading deficit

Use FS's literal half-budget experiment and mean directional SLD information J, with the same disk center and efficiency 4/5. For each missed block Q set x=λ_max(Q), t=Tr Q, B=Tr(Q−Q²). Define

    A=mean(x−t/4)=1/2−D/N,    b=mean B.

Here D/N is the mean retained squared norm of a most strongly discarded local orbital. A lies in [0,1/2]. The following bounds hold simultaneously:

    J ≤ 1/2 + min{.207 A, .25 A−.025 b, .14 A+.10 b}.

Thus J>5/9 requires D/N<863/3726. Indeed .207 A must exceed 1/18. For a fixed premium the opposite cutoff in FS also applies. These are necessary conditions. Neither constant is asserted sharp. The affine inequalities average over recorded parameter-independent randomization with mean A and b.

### Proof

For each pair (λ,p)=(.207,0),(.25,.025),(.14,−.10) majorize DB's coupled local F by

    H=1−t/4+λ(x−t/4)−pB.

At x≤1/64 use DB's E. With w(u)=u/(1.72+3.28u), the sum of its two f terms is at least Σ w≥t/(1.72+3.28/64). Hence 1−E≥t/(3.44+6.56/64+t)≥t/(3.44+10.56/64). For the sharper denominator used in the replay, convexity of f gives sum at least 2f(Σ w/2), hence 1−E≥t/(3.44+6.56/64−1.5t). Dropping the negative term still gives more than (.25+max(p,0))t for positive t. Use B≤t. At smallest eigenvalue ≥24/25 the all-C trial in CZ gives F≤(43/25)(4−t)/(8·24/25). Use B≤4−t and the nonnegative spread.

On the remaining boxes use the DB monotone and tangent certificates. H decreases in each ordered coordinate since (1+λ)/4−λ>|p|. In the tangent test subtract λ from the slope of the first coordinate only. This is affine, so the reciprocal and negative w chords and the middle quadratic Bernstein coefficient remain valid. The two-axis trial uses the same feasible complementary weight test as DB. Intersect both children with the ordered simplex at every split. All comparisons are rational and any unresolved unit cell aborts. The three covers use 532, 619 and 56 terminal boxes respectively. Summing H gives the claim since mean t=2.

### Equality at zero spread

A=0 forces each Q to be scalar. The second plane gives J≤1/2−b/40. Equality at 1/2 requires b=0, forcing each block to be zero or identity and every off-site block to vanish by projection idempotence. This is possible exactly for even N, keeping half the copies intact and discarding half. Additivity gives the converse. For example take two groups of eight copies and independently project each of four orbital families onto Fourier ranks one in the first group and seven in the second. Then A=0 and b=7/16, giving J≤313/640.

### A nonisotropic control

Take 100 copies with three independent orbital Fourier projections of ranks 71,71,8 and zero fourth rank. Append 25 wholly discarded copies. The missed rank is 250. The first 100 local spectra are (.71,.71,.08,0), inside DC's eligibility window. Here b=2427/6250 lies below DB's dense exclusion and D/N=29/125 exceeds the cutoff above. FT rules out a premium independently of local frame choices. This comparison concerns the aggregate exclusions only.

## AP1827FU · PROVED · Exact limiting frontier at vanishing mixing

For every A₀ in [0,1/2], the largest limiting J over sequences with A→A₀ and b→0 is

    1/2 + A₀/9.

More generally J≤1/2+A/9+.26 b. Relative to the rank line 5(4−t)/18, the local target is reduced by (1−x)/9 and increased by .26 B. Check three ranges.

* For x>45/64 use DB's B/10 excess. Since B≥x(1−x), the additional cost fits because .1+64/(45·9)<.26.
* For 7/16≤x≤45/64 use DC's rank comparison and 16/(7·9)<.26.
* Below 7/16 use DD's F≤1−t/6−.03 B. The needed correction (t−x)/9 is at most t/12 since x≥t/4. Use B≥(1−x)t≥9t/16 and (16/9)/12−.03<.26.

For attainment use two types of independent blocks. A two-copy block keeps one whole copy and discards one, giving A=0 and J=1/2. A three-copy block discards one whole copy and one balanced orbital in each of the other two. By CD this gives A=1/2 and J=5/9. Both use exactly half the modes and b=0. Taking 2j three-copy blocks and 3(n−j) two-copy blocks realizes A=j/(2n). Density of these fractions proves the statement. Attainment concerns the normalized SLD trace of the output model, without claiming a single classical decoder attains both directional SLD bounds.

The unresolved regime has positive mixing and intermediate spread. A premium h>0 over 5/9 must satisfy .26 b≥h+(D/N)/9 as well as FT and FS.

## AP1827FV · PROVED · A strict fixed-spread comparison at positive mixing

### Record check
[Design](DESIGN.md), [screen](bibliography/), [BT](ANGLE-COST.md), [DB](MIXING.md), [L](EQUALITY.md). L compares against the unconstrained 5/9 ceiling. Here the comparison is against FU at the receiver's actual A. The previous interpolated third-direction trial lost the sign near equal small second and third weights. The independent weights, windows and margins below were selected after exploration. At u=.1 with zero trailing mass the charged trial fails its local inequality, as the [exact replay](checks/face_stability.py) confirms. This is a certificate obstruction only. [Output](experiments/face_stability.txt). Priority OPEN.

### Statement

Use FT's half-budget model. At each site let x≥y≥z≥w be the local missed eigenvalues, u=1−x, s=y+z+w and t=x+s. Partition sites into any of the following classes.

* Central sites satisfy u,s≤1/20. Require Σ(s−u)≤0 over these sites together.
* One-sided sites satisfy s≤u≤1/10.
* End sites satisfy x≤1/64 or w≥24/25.

Then for arbitrary intersite routing, in the same two-axis normalization,

    J ≤ 1/2 + A/9 − b/2000.

In particular any positive mixing loses strictly against the independent limiting frontier at the same spread. The assertion compares SLD traces. It gives no upper bound on an advantage over a particular suboptimal classical decoder.

### Two local comparisons

Write H=1−t/4+(x−t/4)/9=5/6+u/6−5s/18. We prove

    F ≤ H + .068(s−u) − (u+s)/2000      on central sites,
    F ≤ H − u/500                       on one-sided sites.

For end sites the two corner arguments of FT directly give F≤1−t/4−B/40. Since B≤u+s on every site and u+s≤2u on one-sided sites, summing proves the claim.

For the local proof take DB's E on one axis. On BT's imaginary axis use the single complementary weight option. Normalize the C weights to sum two, with entries

    2−B₂−H₃, B₂=2.9y+.4z, H₃=2.3z, 0,

and normalized ordinary coefficient G=2y/3. Explicitly in BT's notation let λ=1−H₃/2, d=(λ−B₂)/λ, h=H₃/λ and g=G/λ. They are feasible because B₂≥H₃+1.5G by y≥z and B₂≤λ. Vanishing eigenvalues with zero weights are omitted. If y=0 use the rank-one C test directly. Dividing BT's numerator by (1+h/2)² gives the ordinary-axis price parameter bounded above by Z/x, where

    Z = .86 {u(2−B₂−H₃)² + x[(8.41y+2.48z)(1−y)+5.29z(1−z)]}
        + (268/75)[uG²+(4/9)xy(1−y)]
        + (5/2)x[(1−H₃−G)²+(1−B₂)²].

Indeed B₂²/y≤8.41y+2.48z by z²≤yz. Thus F≤(E+Z/(x+Z))/2. Write E=P/Q by combining the two positive denominators from DB. All denominators are positive since each paired w-function sum is below 2/5 in these domains. For the respective right side L the polynomial to check is

    (2LQ−P)(x+Z)−ZQ.

### Continuous certificate

Use nonnegative coordinates a=y−z, b'=2(z−w), c=3w, so s=a+b'+c. On central sites take independent d'=u in [0,1/20] and s≤1/20. On one-sided sites take d'=u−s with d'+a+b'+c≤1/10. The replay expands over rational sparse monomials. In a simplex of radius r and degree n, the Bernstein coefficient at index m for monomial h is zero unless h≤m componentwise. Otherwise it is

    r^|h| Π_i binom(m_i,h_i) / Π_i binom(n−Σ_{j<i} h_j,h_i).

This follows by expanding the unused barycentric power of one, with the slack coordinate implicit. Use the product with a degree-eight interval basis on the first domain and a single degree-eight simplex on the second. Both constant vertices vanish. All other 1484 and 494 coefficients respectively are strictly positive. No sampling approximation enters.

### Nonuniform control

For n divisible by four take n active copies and n/2 fully omitted. On the active cycle miss orthonormal vectors √(1−δ_i)u_i+√δ_i v_{i+1}, with local orthonormal pairs and alternating δ_i=1/20,1/40. The active local leading deficit is δ_i and trailing mass δ_{i−1}. Half the active sites violate the pointwise trace cut. Nevertheless the aggregate charge cancels. Here b=23/480 at every batch size, so the strict loss persists as the system grows. This is a sufficient upper bound, not an exact calculation of the attained loss.
