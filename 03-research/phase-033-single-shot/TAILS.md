# Directions in the far tails of the two Fourier laws

## Record check

13 December 2026. This is the tail test of the [design](DESIGN.md) for [032-27](../../05-meta-and-planning/ROUTES-INDEX.md). It uses [US1](../phase-031-code-union/SEVEN.md), [QM1](../phase-032-three-packets/MARGINALS.md) and [QN1](../phase-032-three-packets/NINE.md). Searches through the route register, project and [context](../../01-context/) included common and shared zeros, nonvanishing, compactification, Fourier tails and endpoint expansion. The Fourier truncation in [phase 003](../phase-003-fermionic-readout/CAPTURE.md) concerns small mass. Here the sign of a normalized coefficient matters even on intervals of arbitrarily small positive mass. The [phase 020](../phase-020-fixed-marginals/OPTIMIZATION.md) compactification concerns integer labels. The two infinite ends here each retain a phase.

**ST0 · CITED.** The analytic methods are standard. Web search on the same date used “DLMF 2.3 asymptotic Fourier integrals endpoint contributions”, “arxiv oscillatory integral Fourier finite interval numerical steepest descent contour vertical Iserles Huybrechs endpoint quadrature”, and “arxiv quantum measurement postprocessing Fourier aperture common zeros normalized ray limits compressed POVM”. Checked [DLMF §2.3(i), (2.3.4)](https://dlmf.nist.gov/2.3.E4) for the two endpoint series and [Huybrechs and Vandewalle, SIAM J. Numer. Anal. 44 (2006), 1026–1048, §2, Fig. 2.1(a)](https://lirias.kuleuven.be/retrieve/4c9fd865-61b2-4431-90f7-5b604f2f402b) for vertical contour deformation. The [later preprint](https://arxiv.org/abs/2307.07261) was a search lead only. These are applications of known analysis. No dedicated priority search of citation networks or equivalent measurement theorems is inferred from these queries. The [phase comparison](bibliography/) covers measurement precedents. No hardware change is proposed.

## Conventions

Use the ordered row $w=(a,b,c)$ of Fourier amplitudes of $f,g_T,g_X$ and **omit** the common $1/\sqrt{2\pi}$ throughout. In the dimensionless variables of QM1 write
$$
 w(s)=\int_l^h A(y)p(y)e^{i\epsilon sy}\,dy,\qquad
 p(y)=(1,e^{2\pi i u},e^{-32i\sqrt u}),\qquad
 f(u)=\cos(\pi(u-1.05)/2).
$$
For incident time use $\epsilon=-1$, $u=y$, $A=f$, $[l,h]=[.05,2.05]$. For position use $\epsilon=1$, $u=y^2$, $A=\sqrt{2y}\,f(y^2)$ and the square roots of those endpoints. Define $d_l=A'(l)$ and $d_h=-A'(h)$ using interior derivatives. Both are positive. Put $S=|s|$, $\delta=\operatorname{sign}(\epsilon s)$ for $s\ne0$. The contour at each endpoint $y$ runs along $y+i\delta t$, $t\ge0$, with outward orientation at $l$ and inward at $h$. The principal roots are analytic in the right half-plane. Analytic continuation applies to the formula inside the integration interval. The zero extension is used only on the real axis.

## ST1 · PROVED · Position has no common zero

For position,
$$
 S^2|a|>3.7\quad(S\ge16),\qquad
 |a|>.4|b|\quad(S\ge64).
$$
Since $c(s)=a(s-32)$, at least one of $a,c$ is nonzero everywhere.

**Proof.** Put $d_y=\pi y\sqrt{2y}$ at either endpoint. The rectangular deformation for $a$ is valid for $S>\pi h$ because the horizontal integrand is bounded by a polynomial times $e^{-(S-\pi h)t}$. For $b$ use $S>5\pi h$ because its extra phase grows at most as $e^{4\pi h t}$. The two contributions to $-S^2a$ have the form
$$
 d_y e^{isy}\int_0^\infty S^2t e^{-St} P_y(t) C_y(t)\,dt,
 \qquad
 P_y(t)=\sqrt{1+i\delta t/y}\,(1+i\delta t/(2y)),\qquad
 C_y(t)=\int_0^1\cos\big(v\pi(i\delta yt-t^2/2)\big)\,dv .
$$
Indeed the envelope is the sine of the change of its argument at $l$ and minus that sine at $h$. Orientation cancels the sign change. For $b$ multiply the integrand by $e^{2\pi i(y+i\delta t)^2}$.

Write $C_y^0=\int_0^1\cosh(v\pi yt)\,dv$. Then
$$
 |P_y-1|\le t/y+t^2/(4y^2),\qquad
 |C_y|\le C_y^0\le e^{\pi yt},\qquad
 |C_y-C_y^0|\le(\pi t^2/2)e^{\pi yt}.
$$
For the first use $|\sqrt{1+ix}-1|\le |x|/2$ for real $x$ by integration of the derivative. For the last vary the real part of the cosine argument. Define
$$
 H_y(q)=\frac{S^2}{q^2}\left(\frac{2}{yq}+\frac{6}{4y^2q^2}\right),\qquad q_j=S-j\pi y .
$$
The integral of $C_y^0$ against $S^2t e^{-Rt}dt$ equals $S^2/(R^2-\pi^2y^2)$ for $R>\pi y$. Using $\int_0^\infty t^k e^{-qt}dt=k!/q^{k+1}$ therefore gives these bounds on each endpoint modulus after scaling by $S^2$.
$$
\begin{aligned}
 L_y&=d_y(1-H_y(q_1)-3\pi S^2/q_1^4)\ \le\ |a\text{ contribution}|\ \le
 U_y=d_y\big((S/q_1)^2+H_y(q_1)\big),\\
 |b\text{ contribution}|&\le V_y=d_y\left(
 \frac{S^2}{(S-4\pi y)^2-\pi^2y^2}+H_y(q_5)\right).
\end{aligned}
$$
For $L_y$ use $S^2/(S^2-\pi^2y^2)\ge1$. Each lower bound increases and each upper bound decreases on its domain. Substitution with $3.14159<\pi<3.14160$, $.223606<l<.223607$ and $1.431782<h<1.431783$ gives

| $S$ | $L_h$ above | $U_l$ below | $V_l$ below | $V_h$ below |
|---:|---:|---:|---:|---:|
| 16 | 4.69 | .89 | unused | outside domain |
| 64 | 7.37 | .56 | .60 | 15.50 |

Subtract the smaller endpoint bound for $a$ and add the two bounds for $b$. At $S\ge64$ this gives $S^2|a|>6.81$ and $S^2|b|<16.10$. The refinement in $V_y$ matters. Replacing $C_y^0$ by its exponential majorant in the leading term gives a ratio bound of only about .353 at 64. The choice of 64 and refinement followed inspection of these scalar bounds.

## ST2 · NUMERICAL · Incident time has no common zero

For time,
$$
 a(s)=e^{-1.05is}\frac{\pi\cos s}{(\pi/2)^2-s^2},\qquad b(s)=a(s-2\pi).
$$
At $\pm\pi/2$ the quotient has removable value 1. Thus there are infinitely many shared zeros of $a,b$. At every odd half-multiple of $\pi$ the third entry $c$ is nonzero.

**Analytic tail.** Here $d_l=d_h=\pi/2$. At $S\ge320$ the contour for $c$ gives, after scaling by $-S^2$, the sum of $d_y e^{-isy-32i\sqrt y}$ at the two endpoints with an error per endpoint at most
$$
 d_y\left[\left(\frac{S}{S-B_y}\right)^2-1\right],
 \qquad B_l=74,\quad B_h=13 .
$$
Indeed the factor multiplying the leading integrand $S^2te^{-St}$ is the product of $\sinh(\pi t/2)/(\pi t/2)$ and the exponential of $-32i(\sqrt{y+i\delta t}-\sqrt y)$. The exponent has magnitude at most $16t/\sqrt y$ by integration. The product differs from one by at most $e^{B_y t}-1$ by absolute series bounds. The horizontal side vanishes by the same growth estimate with $B_l$. At the test points $e^{-2is}=-1$. The leading modulus divided by $\pi/2$ is $2|\sin(16(\sqrt h-\sqrt l))|>.92$ by the preceding root brackets and the cubic sine lower bound after reduction by $6\pi$. The sum of the relative error bounds is below .78.

**Finite check.** For $S<320$ take all 204 odd $m$ from $-203$ to $203$, $s=m\pi/2$, including the removable cases. The [program](checks/tails.py) and [receipt](experiments/tails.txt) give a least computed modulus above $.0000118735$ at $m=203$. Reproduce from this folder with Python 3.9.6 using `python3 -I -S -B checks/tails.py`. Deterministic, standard library only.

The degree 20 equally spaced interpolant on each of 500 equal panels is integrated exactly in the rule weights. On disks of radius .02 centered on the band the integrand modulus is at most $\cosh(.02\pi/2)\exp(.02(320+16/\sqrt{.03}))<10^4$. The real and imaginary interpolation remainders each have derivative factor bounded by Cauchy's estimate and nodal product at most $.004^{21}$. The integrated complex error is at most $4\cdot10^4(.004/.02)^{21}<8.4\cdot10^{-11}$.

One arithmetic unit is $10^{-35}$. The Machin identity follows by the tangent addition rule with the angles in the first quadrant. The alternating arctangent remainder and integer floor cost below two units for $\pi$. All nodes are exact. Integer square root and argument reduction by at most eight full turns leave angle errors below 100 units. In degree 64 Horner evaluation the two-coordinate rounding per step has norm below two units and the propagation sum is at most $\exp(3.142)$. The Taylor remainder is below $3.142^{65}/65!<10^{-58}$. Each unit exponential thus errs by below 200 units. The exact absolute weight sum is below 2000 as tested before scaling by the full width. Even using 2000 as a bound on a single weight, rounding that weight and multiplying by the amplitude and phase costs below $2\cdot10^6$ units per node. Each further complex product adds below two units of rounding, and the step exponential errs by below 410 units. For up to 103 products the running norm stays below 2001 and the total node error stays below $10^9$ units by induction. The sums are exact integers. Combined error is below $10^{-10}$ per integral.

## ST3 · PROVED · Closure and a convergent extremum test

For the above two apertures suppose $w$ has no real common zero as checked in ST1 and ST2. Fix any positive definite Gram matrix $G$ of the three independent templates and a Hermitian operator with coefficient matrix $D$ in the representation $S_{\rm col}D S_{\rm col}^\dagger$ of QN1. Here $S_{\rm col}$ is the column map. For the numerical algorithm assume entries of $D,G$ available to arbitrary certified precision. The normalized Rayleigh quotient on the Fourier effects is
$$
 R(w)=\frac{wD w^\dagger}{wG^{-1}w^\dagger}.
$$
The denominator is the trace density up to $1/(2\pi)$ because $S_{\rm col}G^{-1}S_{\rm col}^\dagger$ is the span projection. The closure of the directions $[w(s)]$ in complex projective space is their union with the single circle
$$
 [W(z)],\qquad W(z)=d_l p(l)+z d_h p(h),\qquad |z|=1 .
$$
The two rows are independent since their third entries differ and first entries agree. The same statement in an orthonormal basis uses the adjoint of $wG^{-1/2}$ as the ket. Continuous extrema on this compact union are exactly the essential extrema on the line with trace measure.

**Proof and error control.** Let $F=A p$. Two integrations by parts leave the endpoint sum and an integral of $F''$. One further integration gives
$$
 \left\|-s^2e^{-i\epsilon sl} w(s)-W(e^{i\epsilon s(h-l)})\right\|_2
 \le C/|s|,\qquad C=\|F''(l)\|_2+\|F''(h)\|_2+\int_l^h\|F'''(y)\|_2\,dy .
$$
Any certified upper bound on $C$ suffices. For instance use componentwise Cauchy estimates $k!10^4/.02^k$ for $k=2,3$ on the band. The time estimate follows from ST2 without the Fourier kernel and with an optional $2\pi$ phase slope. For position $|\Im(y^2)|<.06$, $|\sqrt{2y}|<2$, and each phase factor has modulus below 2 on those disks. A uniform lower bound on $\|W\|_2$ is
$$
 m=d_l\,|p_3(l)-p_3(h)|/\sqrt2 ,
$$
where $p_3$ is the third entry. Subtract $p_3(h)$ times the first entry from the third. Every phase recurs arbitrarily far on either half-line. Every bounded sequence of arguments has a convergent subsequence after passage to its closure and every unbounded sequence has a subsequence escaping with convergent phase. Continuity and positive trace density on each real open interval give the essential-extremum assertion, including limiting directions.

**Algorithm.** To tolerance $\eta>0$, choose a cutoff $L$ with $C/L<m/2$ and
$$
 \frac{4 \|G^{1/2}DG^{1/2}\|_{\rm op}
 \sqrt{\|G\|_{\rm op}\|G^{-1}\|_{\rm op}}\, C}{mL}<\eta/2.
$$
Indeed normalization of two nonzero vectors changes their distance by at most a factor of two divided by the length of either original vector. Apply this after right multiplication by $G^{-1/2}$, then use twice the operator norm for the quotient on unit vectors. This bounds the difference of any tail value from its circle value. Rational upper bounds suffice, for example by Frobenius norms and interval inversion.

Enclose the range on $[-L,L]$ and on the circle separately. Use successively halved cells with interval evaluation at centers and a radius times a derivative bound for the row. For $w$ use $\int_l^h y\|F(y)\|_2\,dy$ and for the circle angle use $\sqrt3 d_h$. On a fixed compact interval center integrals can be enclosed to vanishing error by ordinary interval Riemann sums, since all real formulas are smooth away from zero spectral argument. Equivalently use midpoint sums with the derivative in the integration variable bounded by $\sup\|F'\|_2+L\sup\|F\|_2$. Use vanishing arithmetic and input tolerances. Refine if a denominator interval includes zero. Uniform continuity and a strictly positive minimum denominator on each compact set ensure termination once each quotient enclosure has width below $\eta/2$. Take the least lower and least upper endpoints for the minimum, and the greatest of each for the maximum. Widen only the outward side by $\eta/2$ to include the tails. All circle values already belong to the closure. This yields certified brackets of width below $\eta$, even for a limit extremum. It does not supply extra accuracy for a detector specified only to a fixed finite error or identify a feasible observation window.
