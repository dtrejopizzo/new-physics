# Transporting a common probe bound and discounting the last steps

## Record check

13 December 2026. Read the [decision](DESIGN.md), [guidelines](../../GUIDELINES.md), [routes through 039-131](../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../05-meta-and-planning/CLAIMS.md), status, [context](../../01-context/), [local literature comparisons](bibliography/), [FDJ1–5](ANGULAR.md), [FCZ1–3](LOSS.md), [FCH1–2](PACKING.md) and [FCO1](OVERLAP.md). Reopen the common-probe comparison by bounding the maximum accumulated pair drift, testing general cell prices and comparing early and late histories under success. Searched for predictable variance and adaptive controlled discrimination, including [martingale concentration notes, §7.4](https://cs.nyu.edu/~anupamg/RA-f25/notes/lec7-latexed.pdf). Only elementary second moments are used below. Numerical parameters were chosen after inspection.

Use exactly the [FCN1–3](COHERENT.md) seven stationary devices with $u=.3958$, $s=.000053$, $t=.0001965$, $d=4t^2$, the FDJ angular notation and the same disjointness proof. The information bounds concern one fresh probe at the same history and the same stochastic eight-word bright encoder, with rejection separate. All claims allow feedback, independent learner randomness and padding of shorter runs. No extra property of a successful sampler is assumed beyond the disjointness and probability requirements.

## FEJ1 · PROVED · A longer interval of useful histories

Use FDJ3 equations (4)–(5), including the same $y=.753$ and $\epsilon=.055$, with arbitrary positive smoothing c. At prefix length j write $D_*=\max_n D_n$ as there. The FDJ4 radii give $\kappa_n<.981$. Suppose the three conditional information terms have mean at most a. Then
$$
 \mathbb E_0 D_*\le M_j:=
 \frac{.981dj+\epsilon\sqrt{adj/2}}{1-\epsilon^2}.
$$
Indeed, for each n subtract the conditional means from the successive $Z_n^2$ and sum, obtaining $U_n$. The sum of the three second moments of U is at most $12\epsilon^2 adj$ by orthogonality across times and $Z_n^4\le\epsilon^2 Z_n^2$. The maximum coordinate of U is at most its mean plus $\sqrt{2/3}\|U\|_2$ by projecting a coordinate vector off the all-ones line. Take expectations and use Cauchy–Schwarz. Restore the conditional means, bounded by $4(.981)d$ per step and coordinate, then use the logarithm bound of FDJ3 and divide by $4(1-\epsilon^2)$.

At any variance $v>0$, drift $D\ge0$ and $|X|\le2(v+D)+.8$,
$$
 e^{-X^2/(2v)}\cosh((1+(y+D)/v)X)\ge1 .
$$
As in FDJ3 it suffices to test the endpoint. There the log lower bound is $(y-.4)|X|/v-\log 2>0$. Beyond this interval one of the half log likelihood ratios Y is below $-2v-.8$. Since $\mathbb E_0e^{-2Y}=1$, on a block with $0<L\le v_n\le H$, at each fixed j the probability of an exception on any of the six edges is at most $6e^{-4L-1.6}$.

Use $K_0,F$ of FDJ3 with this L and H. The function F is decreasing and convex since $(L+y+D)^2\ge4Ly>L$. The three sign averages of the kernels in (5), including the change of measure, are bounded below simultaneously by $K_0 F(D_*)$ off the exceptional event. They are always nonnegative. Thus using $F\le1$, Jensen and $\frac13\sum_n(\kappa_n-c_n)\ge b-a>0$, the mean credit per step is at least
$$
 d(b-a)K_0\,[F(M_j)-6e^{-4L-1.6}]_+.                         \tag{1}
$$

## FEJ2 · PROVED · Smaller late errors conditional on success

Suppose a policy succeeds on every device. Use an overbar for the average over the six edges from the center. At prefix length j let $w_j$ denote the geometric likelihood weight of FCO1, and let $z=y+Y$ be its shifted log coordinate. Use the auxiliary path law q appropriate to each edge. The terminal weighted overlap satisfies
$$
 \overline{\mathbb E_q w_Ne^{-|y+Y_N|}}\le T=.05(e^{-y}+e^y/6)
$$
by FCZ1. Also $\overline{\mathbb E_q w_N}<.315$. Indeed split the affinity on the outer success region and its complement. Cauchy–Schwarz bounds the pieces by the square roots of the central probability of that region and the outer failure probability. Average and use disjointness to get $\sqrt{.05/6}+\sqrt{.05}<.315$.

Let h denote the FCH1 variance step for a particular edge. In its notation $\mathbb E_q x^2\le h$ conditionally by $R\le A$ and the z-budget there. As $|x|<.029$, $\sqrt{1-x^2}\ge1-.51x^2$. Conditional suffix affinity is at least $(1-.51h)^{N-j}$ by iteration. If $(N-j)h\le V$ on all edges, this is at least $e^{-.52V}$ since $h<.00000016$. The suffix TV distance is at most $\sqrt{1.02V}$ by Cauchy–Schwarz on the sum and difference of the square roots and Bernoulli's inequality. These comparisons hold after any fixed common prefix including the seed. Factoring affinity and using $\min(ab,cd)\ge\min(a,c)\min(b,d)$ for the weighted overlap now give
$$
 \overline{\mathbb E_q w_j}\le .315 e^{.52V},\qquad
 \overline{\mathbb E_q w_j e^{-|z|}}\le T/(1-\sqrt{1.02V})
$$
with the latter used only for $V\le.36$.

Recall the spatial remainder $h C v^{-3/2}$ of FCH1 where $v=c+(N-j-1)h$. Its derivative estimates for $K_y^2/K$ and the positive part of $K_{yy}$ can both be multiplied by
$$
 \exp(1.74\sqrt V+V/2+.03-|z|)
$$
if $v\le V$. In fact, for nonnegative standardized absolute argument r, the profiles $r^2e^{-r^2/2}$ and $(r^2-1)_+e^{-r^2/2}$ have their maxima at $\sqrt2,\sqrt3$ respectively. Their log second derivatives on their positive intervals are at most $-1$. Multiplication by $e^{\sqrt V r}$ therefore increases either maximum by a factor at most $e^{1.74\sqrt V+V/2}$ by completing the square. The shift of the kernel argument from z in the second derivative estimate has magnitude at most $\operatorname{atanh}(.029)<.03$. This proves the replacement in both terms of C after completing the same square in $|x|$ as in FCH1. The principal kernel term and the credit (1) stay unchanged.

Consequently one may charge the largest spatial remainder on each step across edges, multiplied by
$$
 \min\{1, .315e^{.52V}, T e^{1.74\sqrt V+V/2+.03}/(1-\sqrt{1.02V})\}
$$
when V bounds both the remaining variance budget and v. Omit the last option above .36. The time remainder is left at full cost.

## FEJ3 · NUMERICAL · A price per bright cell

In FDJ2 use $l=.33$ and, on its same retained square, $p_i$ equal to the ith integer in [prices.txt](checks/prices.txt) divided by $10^6$, indexed in the order of the 8625 bright rows before restriction. The proof of (3) there holds unchanged for these prices since the positive parts use a fixed number per cell independent of the facility location. With $g=128$ and $r_*=.377$, [transport.py](checks/transport.py) tests all $513^2$ grid points with the FDJ4 interpolation correction and $.00002 I$ slack. It uses exactly the digested FDJ4 moment and row routines. The integer interval updates are as in FDJ4 with the price numerator in units of $1/(100\cdot 10^{20})$. After multiplying the fixed part by 25 the coefficient subtracted for the positive parts is $25\cdot4(1-l)=67$.

The FDJ4 transfer applies. Prices and positive parts are at most 1.24. The B, squared C and bright-product norm errors cost at most $6\cdot10^{-6} + 2\cdot10^{-7}(1+|1-1/l|)$ in total. The remaining Gram, price and rounding costs fit within $10^{-6}$ by the same entry bounds. Thus (3) holds throughout the square. It proves $a=(.377/u)^2$ as a uniform upper bound on the mean information. Use the unchanged three separate bounds of FDJ4.

For discovery only, start with the FDJ2 prices. On a coarse square grid look for a center requiring the largest squared radius in (3). Weight each cell by the expectation of its packet effect in an approximate Euclidean unit null vector at the active radius, divided by the packet trace. Add this weight times $.003/(1+k/100)$ to the price at iteration k, multiplying the signed update by $-7$ when the cell contributes to the positive part. Clip to $[0,1.24]$. A scan of l from .25 to .50 in steps of .05 at spacing $1/16$ favored .30 and .35. The saved vector uses .33, spacing $1/32$ and the best of 5000 iterations, rounded to millionths. This was a binary64 search. Only the supplied integer witness is needed to reproduce the comparison. A control without the state weights at .40 and spacing $1/16$ reached about .37916 before safety margins. An early heuristic with misordered effect components was discarded before selecting the supplied vector.

## FEJ4 · CONDITIONAL · At least 27,270,001 launches

Take $N=27{,}270{,}000$ and $c=.0025$. Run `python3 -I -S -B -W error checks/transport.py` from this phase. The reviewed [receipt](experiments/transport.txt) took about 18 seconds on standard-library Python 3.9.6. Use the FCH1 bounds for the three FDJ4 edges with smoothing c, adding back exactly the full charged spatial term $C I_3$ before replacing it by FEJ2. All steps h lie between $.979d$ and $.984d$.

* For FEJ2 let $i=N-j-1$. Use successive bounds V of .004, .01, .02, .04, .09, .16, .25, .36, .64, 1, 1.5, 2.2 and 5. Use the smallest listed V with $c+(i+1)(.984)d\le V$. On a block $l\le i<r$ put $h_0=.979d$. Bound the sum of $v^{-3/2}$ by the first term plus the integral on $[l,r]$ of $(c+x h_0)^{-3/2}$. Multiply by $.984d$, the largest C and the FEJ2 factor.
* For FEJ1 use the first 16 million steps in blocks of 50,000. On $j_0\le j<j_1$ take $L=c+(N-j_1)(.979)d$, $H=c+(N-j_0)(.984)d$ and $M_{j_1}$ in (1).
* Arithmetic is integer and rational with bracketed square roots. For $0\le x\le10$ use the degree-23 lower Taylor polynomial for $\exp(-x/8)$, take its eighth power and round down to multiples of $10^{-12}$. The loss is below $10^{-11}$ by $8(1.25)^{24}/24!+10^{-12}$. Use this allowance before squaring for the tail upper bound. Use $\pi<3.142$ for the lower kernel. Round each block credit down to multiples of $10^{-15}$.

The mean before the spatial cost exceeds .039893807437. The replacement cost is below .000215496993 and the common credit exceeds .001579168606. The resulting lower bound exceeds .041257479050 while success requires a mean below .041242250105. This contradiction excludes N and all shorter budgets, even for the spectral law alone. All physical perturbations and tests of admissibility are those of FCN3.

At the same count, replacing .377 by .382 in the common information step gives a lower estimate about .04072341. Keeping .377 and increasing N to 27,275,000 gives about .04123933. Neither comparison certifies exclusion. These controls do not establish feasibility. There is no assertion that the price vector, likelihood bounds or count are optimal. This argument needs the transmitted training alphabet and a common probe at each history. It gives no corresponding count for unrestricted raw observations or quantum side information.
