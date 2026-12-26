# A sufficient budget from three response-specific error estimates

## Record check

13 December 2026. Reviewed the [design](DESIGN.md), [earlier learner](LEARNING.md), [JXA2–5](../phase-038-common-accuracy/CERTIFICATE.md), [ACS1 and ACS3](../phase-035-alphabet/SPECTRA.md), [QM1–3](../phase-032-three-packets/MARGINALS.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-22 and [context](../../01-context/). The [search](bibliography/) included quadratic concentration, covariance bounds and optimization of POVM postprocessing. This reopens 039-15 through 039-18 with separate error norms for the two Fourier axes and with an energy clipping estimate that uses the pointwise oscillation. All budgets and numerical controls here followed inspection of the model. See [tighter.py](checks/tighter.py) and [its output](experiments/tighter.txt).

## FCU1 · PROVED · Three contributions to the error

Use the [FCL1 learner](LEARNING.md) without changing a preparation, the fixed 038 table, or the decoder. There are nine blocks of m independent launches, one per Hesse state. Write A for the nominal response matrix, $U=A^{-1}$, M for the grouped actual measurement and $\widehat M$ for the SIC interpolation of frequencies. Write $r^0,r$ for nominal and interpolated signed kernels, q for the normalized positive part of r. On the FCL2 good events use $d=.000105$ on states and $u=.00097$ on duals. Here d is a TV tolerance.

The rational principal-minor test for the printed coefficient matrices of the nine duals is $\widehat B_j\prec8.92 P$ with $P=\widehat G^{-1}$. By JXA2 this gives physical spectra in $[-6.71,8.93]$. For trace one in dimension three the trace norm is at most $\max\{1+2(6.71),2(8.93)-1\}=16.86$ by the possible signs. The FCL1 expansion squared norm stays below 161. Put $L=(\widehat M U)^t-I$. FCL3 gives each row sum zero and each row half absolute norm at most
$$
 \eta=16.86(.0005)+24(1.1\cdot10^{-9})+u=.0094000264.
$$
Since $2\eta<1$ the empirical response is invertible, and $r^0=(I+L)r$. Since $3(13.21)\eta/(1-2\eta)+10^{-6}<.38$, JXA3–5 and FCL3 give signed diameter below .624 on every axis.

For a signal $\rho$ put $\xi=(M-\widehat M)(\rho)$, with zero total mass and $\|\xi\|_1\le2d$. Exactly,
$$
 q^t M(\rho)-\mathrm{target}(\rho)
 =(q-r)^tM(\rho)+(r-r^0)^t\xi+(r^0)^t\xi.
$$
The first term costs the negative masses weighted by **actual** probabilities, since removing a negative mass and renormalizing the positive part costs that mass. For the second, $-L^t\xi$ has half absolute norm at most $2d\eta$ and sum zero, so application of r costs at most $2d\eta(.624)$. It remains to control the first and third terms on each axis separately.

## FCU2 · NUMERICAL · Negative masses in the energy kernel

Use $y=\sqrt{u_{\rm band}}$, $v=(1,e^{2\pi i y^2},e^{-32iy})$, $W=2y\cos^2(\pi(y^2-1.05)/2)$ and $F_j=v(B_j+11.5 G^{-1}/3)v^\dagger$ with the true packet overlaps. The nominal signed density in y is $.08 W F_j$. Every component of $Lr$ has modulus bounded by $\eta\,\mathrm{osc}(r)$ by zero row sum. Thus $(1-2\eta)\mathrm{osc}(r)\le\mathrm{osc}(r^0)$ pointwise and
$$
 (r_j)_-\le .08 W[.0096\,\mathrm{osc}(F)-F_j]_+
$$
since $\eta/(1-2\eta)<.0096$. No division by a vanishing envelope is involved.

On 16384 equal panels in y interpolate the nine printed forms linearly. The truncated coefficient matrices have Frobenius norm below 20. Since $\|v'\|<37$ and $\|v''\|<1080$ (component bounds $18^2+4\pi$ and 1024), each second derivative is bounded by $40(37^2+1080\sqrt3)<130000$. The interpolation error is below $130000(1.21/16384)^2/8<.00009$. The JXA2 changes in the coefficients and inverse Gram are below $3\cdot10^{-10}$ and $10^{-11}$ respectively. These, ACS3 phasor errors, node shifts and floors at scale $Q=10^{60}$ cost below $10^{-7}$ per form. After the factor $1+2(.0096)$, adding .0001 inside the positive part covers these errors and the final oscillation rounding.

The positive part of the offset affine maximum on each panel is convex, hence below the chord between the two endpoint values. As $|W'|\le2+2\pi(2.05)<15$, either computed endpoint weight plus .004 dominates W across its panel. Weight each of the two chord terms by its own inflated weight and integrate with width upper $(\mathrm{KH}-\mathrm{KL}+2)/(16384Q)$. In units of $10^{-12}$ the resulting upper vector is
$$
 n=(29046506,3519637,7000762,3795696,1,1,30296488,101754,1).
$$
The JXA3 operator order check for $n^t A$ passes at 10460000. Adding the Gram and response guard plus $.0005001\max n$ and rounding up gives 10475153. Use $.00001048$ on E and on its momentum relabeling. Retain the respective JXA5 charges $.000004330310$ and $.000010663247$ for time and position including the tails. The earlier looser bounds still justify the common diameter.

## FCU3 · PROVED · Quadratic majorants for time and position

Use Fourier variable s, $d\nu=ds/(2\pi)$ and the ACS1 row w of three Fourier amplitudes after removing the common midpoint phase. In time the native variable is band energy u with a minus Fourier sign. In position it is $y=\sqrt u$ with a plus sign and the square-root Jacobian from $2y\,dy=du$. Each native component has squared norm one. For native support width D, the centered support is inside $[-1,1]$. By Parseval,
$$
 b=\|w\|^2,\quad \int b\,d\nu=3,\qquad \int\|w^{(j)}\|^2\,d\nu\le3\quad(j=1,2).
$$
For Hermitian packet coefficients B put $h=wBw^\dagger$, $J=h^2/b$ and $K(B)=\int J\,d\nu$, using zero for J when $b=0$. Cauchy–Schwarz gives $.04\int |h|\,d\nu\le .04\sqrt{3K(B)}$. The factor includes both visibility and the TV half factor.

Normalize $\|B\|_F=1$. Each component of w is analytic because its native function is integrable with compact support. At a common zero factor out the lowest vanishing order. The denominator left after division by the common even power is positive, so J extends smoothly on the real line. Away from zeros
$$
 J''=2(h'-hb'/b)^2/b+2hh''/b-h^2 b''/b^2 .
$$
Use $|h|\le b$, $|h'|,|b'|\le2\sqrt b\|w'\|$ and $|h''|,|b''|\le2(\|w'\|^2+\sqrt b\|w''\|)$. By continuity the resulting bound holds everywhere,
$$
 |J''|\le38\|w'\|^2+6\sqrt b\|w''\|,\qquad \int |J''|\,d\nu\le132.
$$
On a width $\Delta$ cell the midpoint Taylor remainder integrates against a kernel bounded by $\Delta^2/8$ since the first derivative integrates to zero. Summing gives error at most $16.5\Delta^2$. Homogeneity restores the factor $\|B\|_F^2$ for arbitrary B.

## FCU4 · NUMERICAL · From integrals to label Gram matrices

Use $s=2\pi(k+t)/D$ on even ACS1 blocks through $|k|=246$ for time or 50 for space. Take 512 midpoints per block at odd multiples of $1/512$ in $(-1,1)$. Hence $\Delta=4\pi/(512D)$ and each weight is $2/(512D)$. The omitted regions lie in $|s|\ge768$ or $|s|\ge250$. There $J\le b\le 3(1.005)\mu$ for normalized mixed density $\mu=wG^{-1}w^\dagger/3$. The mixed tail masses are below $4\cdot10^{-9}$ and $3.4\cdot10^{-6}$ by JXA3.

The matrix for K uses the three real diagonals then real and imaginary lower entries 10, 20 and 21. The corresponding linear coefficients for h are squared magnitudes followed by $2\Re(\bar w_i w_j),-2\Im(\bar w_i w_j)$ for $i<j$. With amplitudes in units $H^{-1}$, $H=10^{21}$, divide their integer quadratic-feature outer product by the integer sum of squares and by H, then floor to obtain matrix entries in units $H^{-1}$. Zero rows contribute zero.

ACS3 gives complex component errors below $1.6\cdot10^{-19}$. Flooring the 33 coefficients and Horner products adds at most $66/H$ per real component since $|t|\le1$. The Euclidean row error is below $10^{-18}$. The first-derivative bound $|dJ(w)[v]|\le6\|w\|\|v\|$ extends through zero by $J\le b$. The exact row norm is at most $\sqrt6$ by Cauchy–Schwarz. Entry floors add at most $9/H$ on unit Frobenius inputs by the coordinate one-norm. The integrated arithmetic allowance $10^{-10}$ covers these errors over measure below 250 and a width error below $2/Q$. Including midpoint and tail bounds, the program checks the total additions .0026 and .0072 times the squared Frobenius norm, doubling the off-diagonal weights. Denote the resulting upper quadratic form by $K_+$.

For the nominal Fourier contribution in FCU1, the signed input with coordinates $U\xi$ has zero trace. Use $C_j=\widehat B_j-P/3$ since the common P term cancels. The coefficient transfer contributes at most $.04\cdot3\cdot2d\cdot3\cdot10^{-10}<10^{-11}$ by Parseval. Take the Gram
$$
 H_{ij}=.04^2\cdot3\cdot1.005\,K_+(C_i,C_j)
$$
by polarization, including extra slack 1.005. For E use the [FCL4](LEARNING.md) Gram $.04^2(2.15)z_i\cdot z_j$ with the six off-diagonal coordinates. Round each entry to ten decimals and add $10^{-9}I$ to cover the operator error by absolute row sums. Positive pivots and diagonal entries below .25 give a real factor $H=FF^t$ with row vectors $f_j$ of norm below .5. The third term costs at most $\|\sum_j\xi_j f_j\|+10^{-11}$.

## FCU5 · PROVED · A finite probability bound for each Gram

Stack the nine vectors of probe errors $\sum_j(\hat p_{ij}-p_{ij})f_j$ into $Z\in\mathbb R^{81}$. FCL1 bounds the corresponding norm for every state by $\|Z\|$. For each probe use the rounded vector $\bar p$ of FCL5 and put $V=I-\mathbf1\bar p^t$, $D_p=\mathrm{diag}(\bar p+.00051)$. The componentwise majorant of FCL5 holds uniformly. Centering at $F^t\bar p$ instead of the true mean adds a positive matrix to covariance. Thus $F^tV^tD_pVF$ dominates the true covariance of one draw. Positivity of $D_p^{-1}-kVHV^t$ and its determinant times $\det D_p$ give the positivity and determinant of $I-kF^tV^t D_p V F$ by congruence and equality of squared singular values of a square matrix and its transpose.

Integrate $\exp(\sqrt{\alpha m}G\cdot Z)$ on the ball $\|G\|\le30$ against standard Gaussian measure in dimension 81. Every centered draw has norm below one. Since $30\sqrt{\alpha/m}<.004$, the scalar bound $e^v\le1+v+v^2/[2(1-.004)]$ there allows the quadratic Gaussian coefficient $k/2$ with $k=\alpha+.1$ by independence of the m draws per block and $\alpha/(1-.004)<k$. Integrating over the whole Gaussian space after this bound costs at most L, an upper bound on the inverse square root of the product of the nine determinants. In the other order reflection makes the truncated integral nondecreasing in $\|Z\|$. At radius R the shifted Gaussian has expected squared norm $81+\alpha mR^2<.15(30)^2$. Markov's inequality retains at least .85 of the shifted mass. Thus
$$
 \Pr(\|Z\|\ge R)\le L\exp(-\alpha mR^2/2)/.85.
$$

## FCU6 · NUMERICAL · Uniform margins

Use $m=1,100,000,000$. The receipt floors each determinant product at scale $10^{18}$. Positive exponential denominators use the first 101 Taylor terms. Add $2d\eta(.624)+10^{-11}$ and the respective clipping charge to each R.

| Axis | $\alpha$ | L | $10^6R$ | $10^9$ failure ceiling | $10^{12}$ TV ceiling |
|---|---:|---:|---:|---:|---:|
| E or P | 17 | 15910 | 38.2 | 22222013 | 49911790 |
| T | 13 | 228 | 44.3 | 216064 | 49862100 |
| X | 13 | 248 | 38 | 9574497 | 49895037 |

FCL2 adds failure ceilings .001320577 and .011969623. A union bound gives failure below .045302774. No independence between tests is required.

**CONDITIONAL FCU7.** With **9,900,000,000** known incident probes the learned rule achieves all marginal errors strictly below .00005 with probability above .954697 for every allowed stationary device. Under the [trial assumptions](TRIAL.md) this costs the same number of reference attempts and fits the existing 81 counters. At an assumed ten million independent pairs per second it takes 990 seconds or 16.5 minutes before validation and overhead. No timing, preparation or detector performance was measured. This improves a sufficient budget. It leaves the optimal count and the best encoder open.
