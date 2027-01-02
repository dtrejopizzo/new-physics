# Certifying a risk regime from the signed data

## Record check
[Design](DESIGN.md), [screen](bibliography/), [earlier report](../phase-535-contrast-free-certificate/FINAL-MEMO.md), [gain](../phase-3004-unknown-gain/LAW.md), [start](../phase-3003-signed-start/LAW.md). Reopen 3004-7 by testing a sufficient composite regime rather than classifying its original box. Design constants and thresholds selected analytically before any experimental data. An exploratory fourth-moment expansion omitted the cubic-linear term and returned a negative fourth moment. The replay includes that term.

## OG3005A · CONDITIONAL · Observable statement
Use the stable ideal signed experiment of SS3003A with η,p,μ unknown in [0,1], independent fresh rounds and fixed phases. N=12500η⁴, k=(p²+(1−p)²)μ/√2. Keep the same risk, oracle comparator and expected score constraint E sum H≥gkN, g=12/13. For

    η≥.95, k≥.655

one fixed estimator below beats the compressed oracle worst phase risk by over 6.9 percent. The model implies √2 k≤μ≤1 and k≤1/√2. No separate p or μ estimate is required. The test in F can certify this sufficient regime with controlled false certification. The procedure always forms the estimate, including failed tests. The certificate concerns the unconditional risk of the procedure at the true parameters.

## OG3005B · PROVED · Two independent halves
Keep the SS3003 pilot. Let D count nonzero outcomes and T the required pilot length on the extended stream. On D<9000 or T>600 return the two disk origins. Otherwise use n=D−T remaining nonzero draws with c=.897, s=√(1−c²), the first analyzer at its pilot center and the second displaced by minus a fresh fair sign ε times arccos c. Continue this schedule even when the estimator will return zero. Always run 50000 paired rounds.

For each arm use the following sample, with j=(−1)^y:

    A: 2 I{x=0} j ε (H−.68)/(.675 s)
    B: −2 I{x=1} ε (H−.68 c)/(.718 s).

Estimate the residual sine by its sample mean. For the cosine use one minus half the product of the two sample means on disjoint halves of lengths floor(n/2),ceil(n/2). Rotate and project to the disk. The means are z=λ sin θ where (θ,λ) is (A,kμ cos B/.675) or (B,k/.718) by IF3000A. For the first arm λ is independent of A by pilot independence. The half product has conditional mean z² and avoids the variance bias of squaring a single mean.

## OG3005C · PROVED · Error bounds
Write d=1−cos θ. E gives E d≤d₁=.01239, E d²≤d₂=.000473, E d⁴≤d₄=.000003. In each rectangle k in [k₋,k₊], η in [e,f], take (h,b,w)=(.675,.68,1) or (.718,.68c,c). Conditional one-sample variance is bounded by A₀+B₀d where

    A₀=2(1+b²−2bk₋w)/(s²h²), B₀=4bk₊w/(s²h²).

This is the uncentered second moment bound by averaging the sign over the selected setting. Let [u,v] bound the multiplier before the other cosine: [1.414 k₋²/h,k₊/h] for A or [k₋/h,k₊/h] for B. Let E₀ bound E(1−λ)². For A use the maximum of

    (1−u)²+2 max(0,1−u)u d₁+u²d₂,   (1−v)²+2 max(0,1−v)v d₁+v²d₂.

Indeed the true quadratic is convex in the multiplier and negative linear terms can be dropped. For B use max((1−u)²,(1−v)²).

Set L=12500e⁴−359 and R=1/(L−1)+(12500e⁴+1041)/(8399(L−1)²)+10⁻¹⁴. As in UG3004B this bounds the expected reciprocal of n−1 on the good event by flooring n−1 at 8399, with a decreasing bound in N. The bad event has probability below 10⁻¹⁴. The combined risk is at most

    (A₀+B₀d₁)R + 2d₁E₀ + d₄/2 + 2d₂(1+v)²E₀
    + 2v²(A₀d₁+B₀d₂)R + (A₀²+2A₀B₀d₁+B₀²d₂)R/8399 + 10⁻¹⁴.

The sine bias uses sin² θ≤2d. Cosine bias is d²/2+(1−λ²)sin² θ/2, bounded in square by twice each square. The half means have independent errors of variance ≤2(A₀+B₀d)/(n−1). Expanding their product gives the final two variance terms. Counts are independent of pilot residuals.

## OG3005D · PROVED · Matching the score
The normalized completed pilot credit exceeds 200 by E. Subtract 600·10⁻¹⁴ for shortage as in SS3003C. The residual design contributes at least (N−359)(1−d₁)(1+c)/2 in expectation after division by k. The combined bound minus gN increases in N. The comparator lower bound is SS3003F evaluated at η=f and k=k₊, also valid by direct compressed score differentiation at the physical endpoint since k<1. This proof does not differentiate the full model at singular cells.

## OG3005E · NUMERICAL · Certificate
[Exact replay](checks/control.py), [output](experiments/control.txt). All 2650 closed rectangles of side .001 in [.95,1] times [.655,.708] satisfy the score inequality and both upper bounds below .931 times the corresponding oracle lower bound. The extended upper endpoint only relaxes the inequalities. Pilot moments follow UG3004E through fourth order. For signed sums x,y and d=x²+y² expand (x cos θ+y sin θ)^j/d^(j/2) for j=1 through 4, pairing exchanged terms by symmetry. The 256-grid integrates all harmonics through degree 174 exactly. Floor errors at scale 10²⁵ cost less than 10¹² units even for the fourth centered moment: each inverse square root error is multiplied by at most 6·85³ before division, and the sum of binomial weights through order four is at most 16 per centered expansion. Bernstein coefficients enclose these polynomials across the full gain interval.

## OG3005F · PROVED · Test using the same observations
Issue the certificate only if D≥10520, T≤600 and the average post-pilot H on the n nonzero draws is at least .647. If η<.95, the first event has probability below exp(−4) by the binomial upper tail. If k<.655, conditional on counts and pilot history the post-pilot mean is at most .655(1+c)/2, and n≥9920 on the count conditions. Hoeffding gives probability below exp(−3) using 9900 draws. For a false regime at least one argument applies, so the false certificate probability is below exp(−3)<.05 (the exponential series through degree eight exceeds 20). No union over estimates or conditional-on-passing risk assertion is used.

For example at η=1 and k≥.707, the count conditions fail with probability below 10⁻¹⁴ by the same binomial tails. The cosine deficit averaged with weights 1,c has expectation at most d₁. By Markov it is ≤.023 with probability above .46. On that event the mean exceeds .655, giving a test pass probability at least .46(1−exp(−.31))−10⁻¹⁴. This conservative example proves nonvacuity, not high acceptance at the original benchmark.

## OG3005G · OPEN · Power
Find a useful lower guarantee for certificate issuance at the nominal point under realistic readout. This test does not validate the stable graph model itself. Classifying p separately is unnecessary, consistent with the previous indistinguishability audit.
