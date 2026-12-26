# Planar confidence regions under adaptive sampling

## Record check

13 December 2026. See the [prior decision](DESIGN.md), [training question](README.md), [register](../../05-meta-and-planning/ROUTES-INDEX.md), [search limits](bibliography/) and [context](../../01-context/). This improves on 039-155 by using a continuum of shifts in the same two score directions. It retains the shared price from [FEJ3](TRANSPORT.md). The test now bounds the area where one decoder works and compares the mass of its complement to the allowed failure probability. All constants followed inspection. The class of permitted learners, stationary fault ball, strict tolerance and confidence are unchanged. The proof uses the standard coarea, planar isoperimetric and Brunn–Minkowski inequalities.

## FGL1 · PROVED · A planar concentration inequality

Let $f$ be smooth, strictly positive and strictly log concave on the closed disk $K$ of radius $T=2.2$. Put $C=-\Delta\log f$, $D>12\pi$, $\lambda=D/(4\pi)$, $A=.805$, $p=\exp(-\lambda A)$ and $B=\max_{\partial K} f$. For every measurable $S\subset K$ of area at most $A$,
$$
 \int_{K\setminus S} f\ \ge\
 p\int_K f-.18\int_K f(C-D)_+-.5 B.
$$

Sort $f$ decreasingly by area $s$, writing $F(s)$ on $[0,L]$ with $L=\pi T^2$. The first $A$ maximizes captured mass by layer cake. Until $s_0=|\{f>B\}|$ the levels are smooth closed curves away from the peak, since a critical point of a strictly concave log density is its unique maximum. Write $U=\{f>F(s)\}$. Coarea gives $-1/F'=\int_{\partial U}1/|\nabla f|$. The divergence theorem gives $\int_{\partial U}|\nabla f|=F\int_U C$. Thus
$$
 4\pi s\le |\partial U|^2 \le -\frac F{F'}\int_U C,\qquad
 F'+\lambda F\ge -\frac{1}{4\pi s}\int_K f(C-D)_+ .
$$
For the last step use $f\ge F$ on $U$. Multiply by $w(s)=p(\exp(\lambda s)-1)/\lambda$ up to $A$ and $(1-p)/\lambda$ thereafter. Then $\lambda w-w'=\mathbf1_{s>A}-p$ almost everywhere. Integrate by parts up to $s_0$, taking limits away from the peak and boundary. The coefficient of the excess integral is at most
$$
 \frac{A+\log(L/A)/\lambda}{4\pi}<.18
$$
since $w\le\min(s,1/\lambda)$. The upper endpoint costs at most $B/\lambda$. The remaining negative portion is bounded by $pAB$, and $1/\lambda+pA<.5$. If $s_0=0$, the latter bound alone suffices.

## FGL2 · NUMERICAL · Which shifts are admissible and how much area can one decoder cover?

Use [FCN1–3](COHERENT.md) with $u=.3958$, $h=.000393$, $s=.000024$ and tilt vector $h x$ for $x\in K$. The scalar $h$ is distinct from the score functions $h_n$. The [three-copy isometry](PACKING.md) normalizes throughout $K$ since $s>h^2T^2$. Require performance only for $\|x\|\le R=1.365$. The larger disk is a mathematical extension for integration.

For unit $n$ put $H_{\rm abs}=M^*|h_n|$. At multiples of five degrees up to sign, the [checker](checks/volume.py) verifies
$$
 H_{\rm abs}+C_n^2/(2l)+l I/2\preceq .331 I,\qquad l=.043.
$$
In packet coordinates the square is bounded above by the ordinary packet square divided by .995. Rounding forms at $10^{-16}$ costs less than $10^{-10}$ per entry after summation. The [ALT2](../phase-035-alphabet/) column error times seven and packet conversion cost less than $10^{-6}$ per entry for either moment as in [FDJ4](ANGULAR.md), hence less than $3\cdot10^{-6}$ in operator norm for each. For the square term the cost is below $6.5\cdot10^{-6}$ using the packet first moment norm below .09. This last estimate follows by interpolating the FCN2 bound .08 with $\sec(15^\circ)<1.036$ and multiplying by 1.005. The guard .00001 covers these errors, the $10^{-10}$ Gram allowance and the fixed point angle error below $10^{-12}$.

On the contracted input $\zeta=W^{-1}\psi$ the summed absolute cross term per unit tilt is at most $2(\langle\zeta,H_{\rm abs}\zeta\rangle+\|C_n\zeta\|)/u$ by Cauchy–Schwarz. Use $y\le l/2+y^2/(2l)$ and $\|\zeta\|\le1$. Any intervening unit vector is a positive combination of its neighbors with coefficient sum at most $\sec(2.5^\circ)<1/.999$. The cross term is linear before taking absolute values. The total variation, including the quadratic and normalization charges of FCH2, is at most $2s+.839hR=.000498077355<.0005$.

Fix a rule successful somewhere on this smaller disk. For each FCN mask with axis $n$, define $w_n$ by
$$
 w_n\cdot m=\Re\operatorname{tr}(\rho V^\dagger D_n F(h_m)),
$$
where $D_n$ is the rule's diagonal probability of the chosen mask. By FCN1–3,
$$
 w_n\cdot n\ge g=.08(.6376)-L_*,\qquad
 |w_n\cdot n^\perp|\le .08(.0015)+L_*,
$$
$$
 L_*=2.06[.00005(1+2s)+1.08s]+R(1.036)(.000170703)
       +2\cdot10^{-7}+.025[.08(.116)+.00055].
$$
The original tilt cost is multiplied by $R\sec(15^\circ)$ at most by linearity. Perpendicular directions occur among the same six axes up to sign. The checker verifies perpendicular contrast below .0015 by the FCN2 midpoint integration **on the original longitudinal masks**. The remaining FCN estimates hold in absolute value with the same mask bounds and the moment bounds for the tested axis.

For two successful parameters $x,x'$ the difference of the conjugated errors gives
$h|w_n\cdot(x-x')|\le .00005(1+2s)u<hg$.
Consequently the successful set has width below one in each $w_n$ direction. Its six axes deviate by less than .016 radians from the original axes by the checked ratio. The difference set lies in the intersection of twelve halfplanes at unit distance. For a polygon circumscribed around the unit circle, the area equals the semiperimeter, the sum of tangents of the twelve successive half-gaps between normals. Each half-gap differs from $\pi/12$ by at most .016 and their deviations sum to zero. Taylor bounds the area by $12(.268+.35\cdot.016^2)$ since $\tan(\pi/12)=2-\sqrt3$ and $\tan t\sec^2 t<.35$ throughout this interval. Brunn–Minkowski gives a factor four between the difference area and the original area, yielding an upper bound below .805 on the latter. The six closed event constraints alone give a measurable superset with this same bound.

## FGL3 · PROVED · Observed curvature given FEJ3

Put $N=29{,}500{,}000$, $k=.0085$, $b=5.5$ and $M=8Nh^2(.377/u)^2$. Condition on all independent learner seeds and pad shorter policies as in [FFT3](SPLIT.md). At each common history the center gives word i probability $p_i$, changing to $p_i(1+x\cdot Z_i)$. Omit common null words. With [FCZ1](LOSS.md) stacked amplitudes $a_i$ and two real inner products $g_i$ we have $p_i Z_i=2h g_i$ and
$$
 p_i\ge a_i^2+s\|g_i\|^2/a_i^2.
$$
The quotient is zero when $a_i=0$. Put $z_i=\|Z_i\|\le h/\sqrt{s}<.081$, $c=s/(4h^2)$. Then $p_i(1-cz_i^2)\ge a_i^2$ and
$$
 \sum_i\frac{p_i z_i^2}{1-cz_i^2}
 \le 4h^2\sum_i\frac{\|g_i\|^2}{a_i^2}\le M/N .
$$
The last inequality uses [FEJ3](TRANSPORT.md) since averaging the three squared projections gives half the squared norm. Changing $s$ only changes the input by a contraction $W^{-1}$. The FEJ3 operator comparison holds on all inputs with the same eight bright words and separate rejection. Mixed probes can be stacked.

At $r=\|x\|\le T$ put $v_i=1+x\cdot Z_i$. The contribution to the negative log likelihood Laplacian is $J_i=z_i^2/v_i^2$. Since $e^y\le 1+y/(1-y/2)$ for $0\le y<2$ by the power series and $8J_i<2$,
$$
 \sum_i p_i v_i e^{8J_i}
 \le 1+8\sum_i \frac{p_i z_i^2}{v_i-4z_i^2/v_i}
 \le \exp(8(1+kr^2)M/N).
$$
Indeed $v_i-4z_i^2/v_i\ge 1-rz_i-4.9z_i^2$. Subtract $(1-cz_i^2)/(1+kr^2)$ from the latter. The difference is
$$
 \frac{k r^2}{1+kr^2}-r z_i+
 \left(\frac{c}{1+kr^2}-4.9\right) z_i^2\ge0 ,
$$
because the product of the two quadratic coefficients is at least
$\frac{k}{1+kT^2}(\frac{c}{1+kT^2}-4.9)>.2646>1/4$.
Iteration bounds the moment of the sum by $\exp(8(1+kr^2)M)$. By Jensen the expected sum is at most $(1+kr^2)M<36$. Conditional score increments have mean zero, so their cross terms vanish. The expected sum therefore bounds the Fisher information of the full history in every unit direction.

**Arithmetic review, 13 December 2026.** The first draft used $k$ for the first quadratic coefficient instead of its lower bound $k/(1+kT^2)$. The tightened check above passes. The reported count and the rounded failure masses are unchanged.

## FGL4 · CONDITIONAL · At least 29,500,001 launches

Multiply each transcript probability by $b\exp(-br^2/2)/(2\pi)$ on $K$ to form $f$. The Gaussian makes the log density strictly concave because each history likelihood is a product of positive affine factors. Use FGL1 with $D=2b+M+.82$. Since $C=2b+\sum J_i$ along the transcript, the integrated curvature excess summed over histories is at most
$$
 \frac{\exp(-8(.82))}{8}\frac{b}{b-16Mk}.
$$
This uses $y_+\le e^{8y}/8$, FGL3 and integration of the resulting Gaussian over the plane. The sum of boundary maxima is at most $b\exp(-bT^2/2)(1+6\pi T)/(2\pi)$. Indeed the maximum on a circle is bounded by the average plus half the integrated absolute derivative. Summed absolute tangential probability derivatives per unit length are bounded by six by Fisher Cauchy–Schwarz. Integrate seeds afterwards.

Use the successful subset within $R$ only, counting everything outside it as failure. Denote this prior-weighted failure mass by $P$. Summing FGL1 gives
$$
 P\ge \exp(-D\cdot.805/(4\pi))
  -.18\frac{\exp(-8(.82))b}{8(b-16Mk)}
  -\exp(-bT^2/2)(1+6\pi T)>.056135949.
$$
The final charge covers both the boundary term and the omitted Gaussian mass. Uniform success would require $P\le .05+.95\exp(-bR^2/2)<.055655301$. This contradiction excludes the stated N and all shorter horizons. The witness uses the spectral marginal alone. The result depends on the full stationary fault ball and common training alphabet, without access to an external quantum memory. The minimum remains open.

Run `python3 -I -S -B -W error checks/volume.py` from the phase directory. The [rational checker](checks/volume.py) reuses digested FCN2 arithmetic. The [receipt](experiments/volume.txt) uses degrees 61 and 60 as lower and upper Taylor bounds on negative exponentials with nonnegative arguments at most 14. Discovery used floating point scans of the residual, prior, radius and boundary charges. A first uniform envelope charged worst-case shifts throughout the disk and gave little or no gain at a TV factor of .81. The integrated excess avoids this charge. No floating result enters verification.

## Related work

**CITED.** [Nicola and Tilli, preprint v1](../../00-references/training-cost/2106.03423v1.pdf), pp. 9–10, Proposition 3.3, (3.13)–(3.14), prove the rearrangement differential inequality for their short-time Fourier problem. FGL1 applies the method with averaged curvature excess and a disk boundary charge. See [item 44](../../00-references/training-cost/). Broader historical, citing, cited and journal comparisons are incomplete. No priority or hardware assertion.
