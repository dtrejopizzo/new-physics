# CLOSED · A dimension-free modulus at compatible experiments

## Record check

[824](../phase-824-bayes-restriction/FINAL-MEMO.md) gives the quadratic decomposition and a nonmonotonicity example. Here we vary the entire experiment and allow the faithful mean to approach singularity. [Priority limitations](bibliography/). All claims DERIVED.

## UBS1 · PROVED · Transport through a score

Use BRS1 with two targets. Write |D|_w²=w(D*D), and S for any full Bayes estimate. For a contraction D in M put H=D*D. Complex linear extension of the score equation yields

    w(S H S) = 2 b(H S) − w(H S²) ≤ 3 |D|_w.

Indeed apply the equation to HS. In absolute value the first functional b(HS) is bounded by sqrt(w(H²) w(S²)) by state Cauchy–Schwarz and prior averaging with bounded targets. The last term is bounded by sqrt(w(H²) w(S⁴)). Use H²≤H. Consequently |DS|_w ≤ g(|D|_w) with g(t)=min(1,sqrt(3t)). This special right multiplication estimate uses statistical domination. Arbitrary contractions in place of S fail it: take a two-level mean diag(1−ε,ε), D the second projection and S the swap. Then |DS|_w²=1−ε.

## UBS2 · PROVED · Uniform stability

Let A,B be full commuting scores and a,b the restricted scores. Put L=|a−A|_w²+|b−B|_w² and t=min(1,sqrt(L)/2). For any words of length ≤d, replacing restricted letters by corresponding full letters changes the word by at most

    h_d = 2d g^{∘d}(t)

in weighted norm. Telescope with full suffixes and restricted prefixes. Apply UBS1 successively to half the letter difference and its right products, all contractions. Left factors contract and g dominates identity on [0,1].

For integer n≥1 let x_j=2j/n−1 and f_j(x) the square root of the binomial probability for j successes in n trials with parameter (1+x)/2. Choose any real polynomials p_j uniformly within ε>0 of f_j on [-1,1]. Write d for maximum degree and C for maximum sum of absolute monomial coefficients. Then

    J(N) ≤ 1/n + (n+1) (2ε + 2 C h_{d+1})².

Indeed first use Kraus operators F_j=f_j(a) summing in squares to I, report x_j, then measure b sharply. This is an allowed joint POVM in N. First excess over separate optimum is w((I−a²)/n) by the binomial variance and unbiasedness. Second excess by BRS1 is

    w(b²) + sum_j w(F_j b² F_j − b F_j b F_j − F_j b F_j b)

which equals sum_j |b F_j−F_j b|_w² by completeness. Each commutator costs at most 2ε in norm to replace the function by its polynomial. Compare both polynomial word orders to the commuting full pair by the word bound. Squaring and summing proves the estimate.

For explicit polynomials use degree m Bernstein averages of f_j on the rescaled interval. Binomial probabilities change by at most n times the parameter difference via coupling each trial with the same uniform draw. Square roots thus change by at most sqrt(n times that difference). Jensen and binomial variance give ε=sqrt(n)/(4m)^(1/4). Each Bernstein basis term has absolute coefficient sum at most its binomial coefficient by expanding powers of (1±x)/2, hence C≤2^m. Taking the infimum over n,m gives a universal upper modulus tending to zero: first fix large n, then large m, then send L to zero for these fixed choices. No compactness of a family of states, density inverse, trace or spectral gap was used.

## UBS3 · PROVED · No uniform little-o of L

Use the quadrant experiment BRS3 at c=1/2 with prior weight p and a disjoint, observed scalar block of weight 1−p with independent uniform angle. Both algebras retain the block label. Scores vanish on the scalar block. Every record decomposes blockwise and independently optimal records combine by direct sum. Thus L=p·2(2/pi)²(1−c²), J(N)=p·(2/pi)²c²=L/6. All means are faithful for 0<p<1. This rules out a uniform o(L) bound while leaving linear upper stability undecided.

## OPEN

The modulus is qualitative in practical terms. Determine whether linear control holds or a family gives divergent J(N)/L. Full compatibility is essential to this proof. There is no claim for nonzero initial penalty, unrestricted targets, an entropy converse or an implementable electronic instrument.
