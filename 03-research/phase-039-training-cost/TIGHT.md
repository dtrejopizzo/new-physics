# A finite test under nearly matching information bounds

## Record check
13 December 2026. See [FCO1](OVERLAP.md), [FDF3](FINITE.md), [FGR1–6](REGION.md), [FGD1–7](ENDPOINT.md), [FGW1–5](WINDOWS.md), [routes through 039-200](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [design](DESIGN.md) and [bibliography](bibliography/). Revisit the endpoint threshold when another required event has a weaker Fisher ceiling. Use the two original endpoint ceilings to absorb part of the signed cubic, then evaluate a centered subsegment as in FGD6. This retains the old path, reset, alphabet, loss, tolerance and reference requirements. The tested pair changes for k greater than one. The count concerns the two specified devices only. The ordinary binary one-call control remains FGD1. All auxiliary constants followed inspection.

## FGT1 · PROVED · A cubic allowance paid by the endpoint bounds

Let $a=.000393$, let $X$ be a word score at the original midpoint and write $u=E X^2$, $m=E X^3$. Suppose the original left and right information ceilings for every allowed code and probe are $U+a m_0$ and $U-a m_0$, with $.956\le U<.96$ and $|m_0|\le.042$. We allow choices after any earlier observations and condition on all seeds. By $1/(1+t)\ge1-t$ the endpoint informations $E[X^2/(1\mp aX)]$ give
$$
 u+a|m-m_0|\le U.
$$
The factor is the original half-width $a$ even when testing a smaller pair. Let $1\le k\le10$ be an integer and $A=a/k$. Test x equal to $a\pm A$. Write $D=A^2 U$, $d=.000000149$, so $D\le d/k^2$. Refine the score by setting $\theta=U-a|m-m_0|-u$ and drawing Y on $\pm\sqrt{X^2+\theta}$ with conditional mean X, using zero at a zero radius. Give the refined outcomes their midpoint probabilities multiplied by $1\pm AY$ at the two devices. Forgetting the split recovers the original observations. By FGR5 and Jensen,
$$
 E Y^2=U-a|m-m_0|,\quad E Y^3=m,\quad E Y^4<107,\quad E|Y|^3<6.3 .
$$
Indeed the third moment adds $\theta E X=0$, the fourth adds at most $U^2$, and the absolute third adds at most $1.5\theta\sqrt U$ to the bound 4.8 by the derivative of the power $3/2$. With $z=AY$ we have $|\operatorname{atanh}z|<.03/k$, $|m-m_0|<2.443$ and $0\le D-Ez^2\le.00101 D$.

## FGT2 · PROVED · A bound for all smoothed histories

Use the FGD2–3 process with initial y zero. Let $N=nk^2$, $c=.00002/k^2$, $h=.0004/k^2$, $V=c+ND\in[2.70,2.71]$. Define the measure $\mu_j$ by $\mu_j(f)=e^{jD/2}E[w_j f(y_j)]$. Put
$$
 S=\sup_{0\le j\le N,\ u\ge h,\ t\in\mathbb R}
 \sqrt{u+jD}\ \mu_j(\phi_u(t+\cdot)).
$$
It is finite since $w_j\le1$ and $h>0$. We prove $S\le.49$. The Gaussian derivatives satisfy
$$
 |\phi_v^{(p)}(y)|\le b_p v^{-p/2}\phi_{2v}(y),
 \qquad b=(1.415,1.214,1.63,2.8,9).
$$
For orders zero through four maximize the absolute Hermite polynomial times $\sqrt2 e^{-t^2/4}$ at $t=y/\sqrt v$. For orders three and four the nonzero critical squared arguments are $(9\pm\sqrt{57})/2$ and $7\pm\sqrt{22}$. For $v\ge h$ one has
$$
 \mu_l\left(\sup_{|s|\le b}\phi_{2v}(t+\cdot+s)\right)
 \le \frac{S}{\sqrt{v+lD}}\left(1+\frac{2b}{\sqrt{2\pi v}}\right).
$$
Split the Gaussian as $\phi_v*\phi_v$ and move the supremum to one factor. Its integral is one plus the width of the resulting plateau times its peak. This allows shifts chosen from the history.

Apply the FGD3 Taylor recursion to $K(v,t+\cdot)$ for $v=u+(j-l-1)D$ at each step $0\le l<j$. The variance mismatch costs $.00101D|K''-K|/2$. In the integral remainder after the quadratic use the FGD3 third derivative formula with shift at most $.03r/k$ at fraction r of the step. The normalized Taylor weight $3(1-r)^2$ has mean fraction $1/4$, so the plateau factor becomes $1+.0061/(k\sqrt v)$ as an upper bound. The variance Taylor remainder is at most the integral remainder with factor $D^2/8$ and derivatives of orders zero, two and four, coefficients 1,2,1, for variances from v to v+D. The plateau is unnecessary for unshifted terms. All derivative bounds integrate against $\mu_l$ with denominator at least $\sqrt{u+(j-1)D}$, including at intermediate variances. The resulting ratio to $\sqrt{u+jD}$ costs at most 1.001, and the exponential normalization costs at most 1.00001.

For p from zero through four use
$$
 D\sum_{l<j}v^{-p/2}\le J_p k^{\max(0,p-2)},\qquad J=(2.71,3.3,14,101,2502).
$$
Bound the first term at h and the rest by the integral from h to $h+2.71$. Put $H_p=J_p+.0061 J_{p+1}$ for p up to three. Summing the three errors just described gives $S\le.399+1.002 S L$ with
$$
 L=\frac{.00101}{2}(J_0+b_2J_2)
 +\frac{1.003a(6.3)}{6(.956)}
 [.09b_2(H_0+H_2)+b_1H_1+b_3H_3]
 +\frac d8(J_0+2b_2J_2+b_4J_4)<.158.
$$
Here $(1-.03^2)^{-5/2}<1.003$ and the k in the $J_3$ or $H_3$ bound is canceled by A. The fourth derivative in the variance term similarly uses $D\le d/k^2$. For order zero without a shift use the defining bound for S directly, so the first and third terms do not need an extra factor $b_0$. For the shifted terms $b_2\ge b_0$ covers order zero with $H_0$. Solving for S proves the stated ceiling.

## FGT3 · PROVED · Using the score deficit where a sign can help

Apply the same recursion to FGD3's F at $v=c+(N-j-1)D$. Use the bound above with
$$
 W(v)=\max(1,\sqrt{h/v}).
$$
For $v<h$ dominate $\phi_v$ by $W(v)\phi_h$ in the first convolution factor. Thus the smoothed density and shifted derivative bounds acquire only this multiplier. Put $C=.49/\sqrt{2.69999}$, using $v+jD=V-D$. As $D\sum v^{-p/2} W(v)\le I_p k^{\max(0,p-2)}$ for $I=(2.8,3.38,24,1109)$, the normalized fourth and variance remainders together, before the common $e^{D/2}$, are at most
$$
 \frac C{k^2}\left[
 \frac{1.005a^2(107)}{12(.956)}
 (3.011b_0 T_0+.24b_1T_1+b_2T_2)
 +\frac d4(b_0 I_0+b_2 I_2)\right]<\frac{.000027}{k^2}.
$$
Here $T_p=I_p+.0049I_{p+1}$ from the fourth derivative integral weight $4(1-r)^3$ with mean $1/5$. The I bounds follow by adding to J the first term plus integral on $[c,h]$ with weight $\sqrt{h/v}$. For $I_0$ use $\sqrt{h/v}\le h/v$ below h. For the unshifted zeroth derivative use the same inequality at variance h whenever necessary. The unshifted variance remainder uses $F_{vv}=(K-K'')/2$.

The quadratic and cubic errors together before normalization are
$$
 A^2 a |m-m_0|K-A^3 m K'/3.
$$
Consequently the possible loss uses the positive part $(|\phi_v'|/3-k\phi_v)_+$ times $A^3|m-m_0|$ and $|\phi'_v|/3$ times $A^3|m_0|$. The first function is bounded by
$$
 \frac{.405}{\sqrt v}\exp(-3k\sqrt{v/2})\phi_{2v}.
$$
Indeed $\max_{x\ge b}(x-b)e^{-x^2/4}$ at $b=0$ equals $\sqrt{2/e}$ and its log derivative in b is $-x_*/2\le-1/\sqrt2$ at the maximizing x. Use $b=3k\sqrt v$. The second function has the same bound without the exponential. The needed variance sums are
$$
 D\sum W(v) v^{-1/2}e^{-3k\sqrt{v/2}}
 \le k^{-1}(.944+d/\sqrt{.00002}+.02(d/.00002+3)),
$$
$$
 D\sum \frac{W(v)}{\sqrt{v(V+v-D)}}\le
 1.765+\frac{.02(d/.00002+3)}{\sqrt{2.69999}} .
$$
In the first inequality extend the integral to the whole positive line, giving $2\sqrt2/(3k)$. In the second use FGD3's integral. Both include the extra first-term and log charges below h. For the second use the density bound directly at variance $2v$ when $2v\ge h$ and the pointwise comparison with $\phi_h$ otherwise.

After multiplying the first sum by $.405 C A(2.443)/.956$ the cost is below $.000122/k^2$. Multiplying the second by $.405(.49)A |m_0|/.956$ costs less than $.0000062/k$ when $m_0\ne0$. It vanishes at zero offset. Since $F(c,y)\le e^{-|y|}$, twice optimal fair error in the enlarged adaptive experiment is at least
$$
 2\Phi(-\sqrt V)-e^{-V/2}1.00001\left[.000149/k^2+
 \mathbf1_{m_0\ne0}.0000062/k\right].
$$

## FGT4 · PROVED · A sharper free bound

FGR2's two affine supports at the original endpoints give a midpoint information lower bound $(.958041687+.958074547)/2-.0000002>.9580579$. Repeat the same fixed assignment for $n=18\,284\,320$ times $k^2$ launches. Write $v=n a^2(.9580579)$. In FGD4 on $|t|\le12$ retain the quartic as a polynomial. The upper bound on $|\psi(t)|^N$ is
$$
 e^{-v(1+t^2)/2}\exp\{v(.0000014 t^2+.00000047t^4)/(2k^2)\}.
$$
The second factor is at most one plus 1.015 times its exponent by the geometric bound. Extend the integrals to the whole line. Keep $1/(1+t^2)$ in the main term and bound it by one in the correction. The correction is below .00000013 by the second and fourth Gaussian moments. The FGD4 tail computation at this n still costs below .0000002, as the checker verifies. Thus twice worst error of one randomized likelihood test is below $2\Phi(-\sqrt v)+.00000033<.1$ by the same separation argument as FGD4.

## FGT5 · CONDITIONAL · Launch budgets at 95 percent accuracy

For E at $U=.95665$, zero offset and k=1, 18,306,500 constrained launches fail while 18,284,320 free launches suffice. The minimum launch difference is at least 22,181. At left and right upper bounds .958019 and .958052, take $U=.958036$ and $am_0=-.0000165$. These dominate the ceilings with half a millionth of slack each. For k=4, 292,549,600 constrained launches fail while 292,549,120 free launches suffice, giving a difference at least 481. [FGW4](WINDOWS.md) supplies the two original endpoint certificates, separately valid for T and X. For every adaptive history the same chosen action can be evaluated at both original endpoints even when the tested physical pair lies strictly inside the segment. It compares devices with x equal to .00029475 and .00049125 and does not imply the same count ordering at k=1. All statements retain the FGD1 independent matched attempts, no side information, and fixed two-device decision. No universal calibration budget changes.

The [receipt](experiments/tighten.txt) reports lower bounds on twice the equal-prior error, and an upper bound on twice the free worst error, in units of $10^{-10}$. At the indicated budgets the bounds are respectively .1000035815 for E and .1000002604 for either T or X, versus .0999998790 free. Thus the comparisons apply both to fair-prior and to minimax error by padding and the argument of FGD5. The last line at .95780 is a **hypothetical** test of the sufficient condition with the same endpoint offsets. No such ceiling has been proved for either Fourier window.

**Earlier limitation, resolved for this comparison by [FGH7](FULL.md).** On the original unshortened segment, the upper comparison in FGW4 alone does not establish a strict budget difference at 95 percent for T or X. The high-information bound in FGW5 has a restricted premise. Substituting it on all histories would discard possible strategies near the last likelihood tie.

## Checks and failed alternatives

From the phase directory run `python3 -I -S -B -W error checks/tighten.py`. The [checker](checks/tighten.py) uses rational arithmetic, Machin bounds for pi, square roots enclosed to eighteen decimals, degree 50 exponential lower bounds and the same signed normal-tail expansion as FGD5. The physical inputs are separate certificates. No sampling of the long blocks is used.

The free search with 30 starts, seed 1 and binary64 regrouping and eigenvector updates, suggested .95805811756. Only the explicit FGR2 witness is used. Attempts at raw local moment bounds near dark cells were inconclusive. The first such pilot incorrectly treated rejection as an ordinary bright cell. Later tests used the independent .2 bound. Several density widths and clipping rules were compared before selecting the single width h and smoothing c. The initial Fourier multiplier bound 1.01 failed and was replaced by 1.015. A trial at .95793 with nonzero offset and k equal to one failed this sufficient bound.

**Correction, 13 December 2026.** The first calculation used $d/8$ in both variance remainders. For F the second derivative in variance is $(K-K'')/2$ and therefore requires $d/4$. The K stage retains $d/8$. The combined fourth-order and variance check rose from 26574 to 26813 billionths, below the reserved 27000. The stated counts are unchanged.
