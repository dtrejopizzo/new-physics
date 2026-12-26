# A reversal of the preferred code at fixed hardware

## Record check

12 December 2026. Read the [design and amendments](DESIGN.md), [MO1–MO2](ORBITALS.md), [two-test formula](SIGNATURE.md), [prior characterization](../phase-015-spatial-scores/ALLOCATION.md), [score proof](../phase-015-spatial-scores/SCORES.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [source review](bibliography/) and [brief](../../01-context/RESEARCH-BRIEF.md). Searches in the record and context for equal marginals, reversals, prices, decisions and binary priors returned the fixed target in 015-5 and its single-score relaxation. Here all three branches are compared between encodings instead. The sign change was identified after inspecting the two variations. The late trial at t equal to 0.55 was then chosen inside the common last regime.

## MC1 · PROVED · One crossing on the common positive interval

Use the [compact code](ORBITALS.md), the fixed BR2 calibration and the [notation of MT2](SIGNATURE.md). Write 0 for the control, 1 for the third harmonic of amplitude $4/5$. Their normalized direction laws are
$$
 d\nu_i=\left[1+\epsilon_i(x^3-3xy^2)(1-15z^2+24z^4)\right]d\omega,\qquad
 (\epsilon_0,\epsilon_1)=(0,4/5)
$$
for uniform probability $\omega$. The matching statements of MT1 apply to every common yield. Using [MC2](experiments/matched.txt) we have
$$
 H_1>H_0,\quad Z_1<Z_0,\quad
 0<1/W_0<1/W_1<1/S_0<1/S_1<t_{*,0}<t_{*,1}.
$$
Here $S_i$ denotes the mean B density of rule S for law i. The endpoint is $(1+b_g)/\Phi_i$ in each case. In particular code 1 allows **more** reports even though its minimum off rate starts **higher**.

To derive the exact reversal, divide (2) of MT2 by positive t and subtract $\ell_0$. The result is the maximum of
$$
 \delta_A H_i+\delta_B W_i,\qquad
 \delta_A(Z_i-S_i/u_c)+(\delta_B+\delta_A/u_c)/t,\qquad
 \delta_A Z_i+\delta_B/t. \tag{1}
$$
This follows either by the three branches or by the [three score pairs](../phase-015-spatial-scores/SCORES.md). With equal calibration the first and second entries increase strictly with H and are independent of Z. The third increases strictly with Z. Thus where code 0 is on branch one or two it is cheaper. Where code 1 is on branch three it is cheaper. In the remaining interval the control uses branch three and code 1 uses branch two. Subtraction gives the sole positive crossing
$$
 t_\times=\frac{1}{S_1-u_c(Z_1-Z_0)} .
$$
The slope of the cost difference there is $\delta_A(Z_1-Z_0-S_1/u_c)<0$. All costs vanish at zero. There is no common comparison beyond the smaller endpoint. The proof uses a whole-law optimizing decoder and a converse over all stochastic decoders, with no postselection. The unique crossing refers to the *values*. It implies no uniqueness of kernels.

**Implication.** At the same positive t, the first test of MT2 favors code 1 and the second favors code 0. If a state-independent classical channel simulated either complete law from the other, composing with the corresponding optimal decision could never improve success. The two opposite strict inequalities exclude both simulation orders. An orthogonal change of coordinates cannot turn the uniform direction distribution into the nonuniform one. The difference persists despite matched information summaries and kinetic forms. It does not impose equal physical preparation requirements beyond those checked in MO2.

## MC2 · NUMERICAL · Verified intervals

All probabilities use the incident denominator. The off cost is per window **without** the extra electron. Values below are rounded from the [outward calculation](experiments/matched.txt). A common t of 0.44 means 55% of the reference yield. The last row compares endpoints separately.

| Quantity | Control | Third harmonic |
|---|---:|---:|
| H | 0.3159278150 | 0.3246850166 |
| Z | 0.0715882289 | 0.0710567685 |
| First break in t | 0.4569065795 | 0.4597820311 |
| Second break in t | 0.5023977048 | 0.5078117628 |
| Minimum off at t = 0.44 | 0.4083197170 | 0.4084545506 |
| Maximum t | 0.6020206672 | 0.6020770515 |
| Minimum off at respective maximum | 0.5641254444 | 0.5641785762 |

The first binary test has axis $(0.67709607,0,0.73589463)$ and prior 0.47990178 on the positive pole. The second has axis $(0.92958473,0,0.36860851)$ and prior 0.44692957. At t equal to 0.44 their success probabilities move from 0.52722134 to 0.52741879 and from 0.55366709 to 0.55366266. Use the exact forms in (1) of [MT2](SIGNATURE.md) for the tests.

The strict numerical comparisons used above are
$$
\begin{aligned}
0.5077006307651&<t_\times<0.5077006307655,\\
0.00013483357760&<C_1(0.44)-C_0(0.44)<0.00013483357761,\\
-0.000001385064&<C_1(0.55)-C_0(0.55)<-0.000001385063,\\
0.0000563842909&<t_{*,1}-t_{*,0}<0.0000563842910 .
\end{aligned}
$$
These are deterministic enclosures, with no experimental errors included. In particular the small late advantage need not survive device imperfections. See the [larger separate example](SECTORS.md) and [electronic test](DIGITAL.md).

### Reproduction of the enclosure

[matched.py](checks/matched.py) uses fixed-point interval operations on integers with a grid of $10^{-120}$, the [BR2 lower endpoints](../phase-014-background-floor/experiments/certificate.txt) in units $10^{-19}$ and the next grid point as upper endpoints for nonzero entries. The three symmetry zeros follow from the parent readout. Decimal printing rounds the exterior bounds outward. Square roots use integer square roots. Machin's formula $\pi=16\arctan(1/5)-4\arctan(1/239)$ follows by two angle doublings and subtraction in the principal interval. All inverse tangent series in this calculation use 60 terms and enclose the first omitted term, with arguments in $[0,1/2]$. The kinetic terms use exact rational polynomial sums from MO2 and give an upper expression below 39.256.

For either direction form $L$ set $\rho=v\|d_L\|$, $d=-L_0/\rho$, $(A,0,B)=d_L/\|d_L\|$. Rotate to $s=e_L\cdot n$ and $u=\sqrt{1-s^2}\cos\theta$ so $x=As-Bu,\ z=Bs+Au$. Uniform probability is $ds\,d\theta/(4\pi)$. Replace $x^3-3xy^2$ by $4x^3+3xz^2-3x$. Expand each monomial in s and u, drop odd powers of u, and replace $u^{2j}$ by $(1-s^2)^j {2j\choose j}/4^j$ after angular integration. The remaining power $s^i$ contributes
$$
 \frac{\rho}{2}\left(\frac{1-d^{i+2}}{i+2}-d\frac{1-d^{i+1}}{i+1}\right).
$$
This finite integral computes both signs without a grid on the cap. Sign tests use strictly separated bounds. Zero identities and the exact branch joins are proved algebraically. The program also verifies nonzero partial cuts for MT3 and the electron thresholds for the sector codes. On its first run the diagnostic requested a positive plus-minus difference of the **cap masses**. The analytic expression gives a negative difference because $\sin(3\gamma)<0$. The test was corrected to require that negative sign. The independent off difference is positive.

## MC3 · NUMERICAL · Independent check

[azimuth.py](checks/azimuth.py) starts from the five rounded [dual vectors](../phase-015-spatial-scores/experiments/spatial.txt) and word data. It takes the larger score in each pair with its actual word penalty, without using the primal coefficients, expected crossing or rotated monomial integral. At fixed z it integrates the original azimuthal density up to the winning angle. It splits latitude panels at the two partial-arc endpoints and uses cosine-spaced midpoint integration. Bisection locates a sign change between 0.44 and 0.55. The [output](experiments/azimuth.txt) moves from 0.50772201 at 64 nodes to 0.507700636 at 4,096 per panel. At the last order the two gaps agree within $1.4\cdot10^{-10}$ absolute error. This is a convergence diagnostic. Uniqueness and the narrower enclosure use MC1–MC2.

For MS4–MS5 this program instead sums the original 18 equal-mass angular sectors with the two phase settings. Integrate in the within-cell angle by composite Simpson quadrature with 128 subintervals between consecutive decision boundaries. Normal rotation leaves the specified p projection identical on each circle. The two prices agree with the enclosures to within $5\cdot10^{-12}$ and the common mask probabilities agree with the analytic predictions to within $3\cdot10^{-10}$. This binary64 check shares the calibration and assumes the proved reduction to projected scores.
