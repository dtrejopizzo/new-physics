# Common drift and a variable variance allowance

## Record check

13 December 2026. See [design](DESIGN.md) and [sources](bibliography/README.md). Searches across the project, context and [register through 039-152](../../05-meta-and-planning/ROUTES-INDEX.md) for common histories, adaptive testing, likelihood overlap and martingales locate [FCO1](OVERLAP.md), [FCH1](PACKING.md), [FCZ1](LOSS.md), [FDJ3](ANGULAR.md) and [FEJ1–4](TRANSPORT.md). Reopen 039-138, 139 and 141 by retaining the physical cost of large increments in an exponential moment and choosing the variance and spatial costs together.

Use the same seven [FCN1–3](COHERENT.md) devices, disjoint success sets and [frozen rule](DESIGN.md). All edges use the same fixed stochastic eight-word bright encoder with dedicated rejection and the same adaptive bare probe at a common history. Include independent learner randomness, allow mixed probes and pad shorter policies. No raw side channel, retained ancilla or change in test resources is assumed. Write $d=4t^2$ and keep $t=.0001965$, $s=.000053$, $u=.3958$, $y=.753$, $c=.0025$ and the directional and mean information bounds of FDJ4 and FEJ3.

## FFT1 · PROVED · Common drift

At a fixed history and on one axis let $p_i$ be the central probabilities and $1\pm Z_i$ the two one-step likelihood ratios to the center. With the stacked amplitudes of FCZ1, $p_i\ge a_i^2+s b_i^2$, $p_i Z_i=4t g_i$ and $g_i^2\le a_i^2 b_i^2$. Put $x=Z_i^2$ on a positive cell. Then
$$
 x\le 4d b_i^2/p_i,\qquad
 a_i^2/p_i\le 1-sx/(4d)\le 1-85x,\qquad
 p_i x/(1-85x)\le 4d g_i^2/a_i^2 .
$$
The last quotient on the right is zero at $a_i=0$. Here $x<.055^2$. On this interval
$$
 (1-x)^{-160}\le \frac{1+75x}{1-85x}.
$$
Both sides equal one at zero. The logarithmic derivative on the right is $160/[(1+75x)(1-85x)]\ge160/(1-x)$.

By FDJ3 the increment of $D_n$ is $-\log(1-x)/4$. The conditional exponential moment at 640 is at most $1+640d c_n\le \exp(640d\kappa_n)$. Iterating under the central law, bounding the exponential of the maximum by the sum over three axes and applying Jensen gives
$$
 \mathbb E_0 D_*\le .981dj+\log(3)/640 < .981dj+1.1/640 .
$$
Use this in FEJ1. No independence of axes is required. The fixed additive allowance can be worse than FEJ1 at a very short prefix.

## FFT2 · PROVED · Adjustable comparison steps

In FCH1 take $r=.028$, $L=330$ below its allowed curvature and choose a deterministic $0<\beta_i<1$ at each step with $i=N-j-1$ observations still to come. Use
$$
 A_i=1+(4\beta_i L)^{-1},\quad
 h_{n,i}=d\kappa_n A_i,\quad
 C_i=\frac{.294 A_i/[36(1-\beta_i)L]+.179r^2/12}{(1-r^2)^2}.
$$
Indeed $|x|-\beta_i L x^2\le(4\beta_i L)^{-1}$ for the midpoint increment x of FCH1. Its remaining square completion is unchanged. Telescope FCO1 using $v_{n,i}=c+\sum_{k<i} h_{n,k}$, so that adding the current step gives the preceding comparison variance. The initial value uses $c+\sum_{k<N}h_{n,k}$. The credit in FDJ3 remains valid since every $A_i\ge1$. The FEJ2 suffix bounds still hold when $V\ge c+\sum_{k\le i} h_{n,k}$ for every axis. Iterating conditional expectations gives a suffix affinity bounded below by the product of the deterministic one-step lower bounds. The Bernoulli loss is bounded by their summed losses.

## FFT3 · CONDITIONAL · At least 27,320,001 launches

Run `python3 -I -S -B -W error checks/split.py` from this phase. The [checker](checks/split.py) uses the certified FDJ4 and FEJ3 radii directly. See the [receipt](experiments/split.txt), Python 3.9.6. It uses integers, fractions and square roots bracketed to $10^{-16}$, the Gaussian tail and testing weights of FCH1 and negative exponential bounds of FEJ4.

Use $N=27{,}320{,}000$, $h_0=.977d$, $h_1=.997d$. The lists `ends` and `splits` pair V and $\beta_i$. Take the first V covering $c+(i+1)h_1$. The code checks $h_0\le h_{n,i}\le h_1$ throughout. For a block $l\le i<r'$ bound each decreasing variance power by its value at $c+l h_0$ plus its integral over $[l,r']$ with argument $c+xh_0$ for the sum. Use the largest step in that block for FEJ2 and $h_1^2$ for the FCO1 time remainder over all N. On each common credit block $j_0\le j<j_1$ of 10,000 among the first sixteen million steps use FFT1 at $j_1$ and
$$
 L_{\rm block}=c+(N-j_1)h_0,\qquad
 H_{\rm block}=c+\max_n\kappa_n\,d\left(\sum_{i<N} A_i-j_0\right).
$$
These enclose all comparison variances there because each removed factor is at least one.

Before costs the mean exceeds .039804415351. Space and time cost below .000224403263 and .000000675355. The credit exceeds .001665994376. The full rational lower estimate exceeds .041245331110, above the FCZ1 ceiling .041242250105. This excludes N and all shorter policies, even for the spectral law alone.

The schedule was selected after inspection. For discovery, at representative variance V minimize $.024V/(4L\beta)+.294f(V)/[36L(1-\beta)\sqrt V]$ using the FEJ2 factor f, then round and interpolate. An exploratory cutoff on the standardized Gaussian coordinate showed little gain at small V and was discarded. The same schedule at 27,330,000 gives a lower estimate about .04120910. At the claimed count substituting the FEJ1 drift gives .04116862 and fixing every split to one third gives .04117067. These failures concern the estimates alone. The minimum remains OPEN.
