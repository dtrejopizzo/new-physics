# A shared information price with a separate quadratic bound on rejection

## Record check

13 December 2026. See [design](DESIGN.md), [search](bibliography/), [FDJ1–2](ANGULAR.md), [FEJ3](TRANSPORT.md), [FCZ1–2](LOSS.md), [FGR1–5](REGION.md), [FGL1–4](VOLUME.md) and [FGL5–7](GEOMETRY.md). Reopen 039-198 with a sharper common information radius, keeping the physical devices of FGL5 exactly. Searched the register, context and 039 for skew terms, dual fitting, triangular forms, isometry tangents, joint quantization and posterior concentration. The change to the real scores in the proof is a square completion. There are no complex reported values, extra probes or modified calibration laws. All numerical choices follow inspection. No priority or hardware claim.

## FGL10 · PROVED · An operator bound for two fitted directions

Use the Cartesian amplitudes in FGL3. At one common history define
$$
 c=\frac12\sum_j \frac{\|g_j\|^2}{a_j^2}
$$
with zero quotients at zero amplitude. In this section $c$ is the mean information term of FDJ2, before multiplication by $u^2$. The two components of $g_j$ use the same assignment and the same input. Take a pure input, write $\zeta=W^{-1}\psi=U v$ with U the packet map, and use packet matrices throughout. Let $M_i$ be the nominal effects in that chart, $R$ the separate rejection matrix, $G=\sum M_i$,
$$
 C_a=\sum_i H_{ia}M_i,\quad B_a=\sum_i H_{ia}^2 M_i,\quad
 A_a=G^{-1}C_a,
$$
where $H_i$ is the FCN2 two-vector of raw scores and $a=1,2$. By FCZ2, $2u^2c$ is the quadratic form on v of $\sum_a(B_a-C_a A_a)$ less the minimum of the summed residuals. The residual on raw i assigned to word j with fitted vector $z_j\in\mathbb R^2$ is the quadratic form of
$$
 \sum_a [(H_{ia}-z_{ja})I-A_a]^\dagger M_i [(H_{ia}-z_{ja})I-A_a].
$$
Average these matrices with the assignment probabilities before minimizing the scalar form. All discarded residuals are positive.

**Rejection.** Assume $R\succ0$. For any skew-Hermitian $K_a$ and $U_a\succeq K_a^\dagger R^{-1}K_a$, the negative residual of component a on rejection is bounded above by
$$
 A_a^\dagger K_a + K_a^\dagger A_a + U_a .
$$
In the nonnegative square replace $A_a$ by $A_a+R^{-1}K_a$. The coefficient of $H_{ia}-z_{ja}$ stays unchanged because this number is real. The difference of the two constant coefficients gives the bound.

**Bright cells.** For each retained i choose $0<l_i<1$, two real pairs $d_i,e_i$, and a price $p_i\ge0$. Write $m_i=1/l_i-1$, $P_i=H_i-d_i$. Define
$$
 Q_{ia}(w)=(A_a-wI)^\dagger M_i(A_a-wI),\qquad
 V_i=\sum_a\big[l_i^{-1}Q_{ia}(d_{ia}+\mathrm i e_{ia})-Q_{ia}(d_{ia})\big].
$$
Then the negative residual on i is at most
$$
 V_i-(1-l_i)\|P_i-z_j\|^2 M_i .
$$
Indeed first subtract $d_{ia}$ from both the real scalar and $A_a$. Subtracting $\mathrm i e_{ia}$ from the latter changes only the constant part of that square. Apply $\|x-y\|^2\ge (1-l_i)\|x\|^2-m_i\|y\|^2$ to the new square and restore the constant difference. This allows the real shift to move the locations in the price test and the imaginary shift to change the cost of the residual.

Set
$$
 F=\sum_a (B_a-C_a A_a+A_a^\dagger K_a+K_a^\dagger A_a+U_a)
   +\sum_{i\ \mathrm{kept}}[V_i-(1-l_i)p_i M_i],\quad
 L(z)=\sum_{i\ \mathrm{kept}}(1-l_i)[p_i-\|P_i-z\|^2]_+M_i.
$$
It suffices for $u^2 c\le r^2$ that
$$
 F+8 L(z)\preceq 2r^2 G                                             \tag{1}
$$
throughout a square containing the $P_i$. Indeed one can project each $z_j$ into the square to reduce distances. At each cell the maximum of the eight positive parts is bounded by their sum as in FDJ2, even under stochastic assignment. Average (1) over the eight projected centers and use $v^\dagger Gv\le1$. The mixed-state inequality follows by stacking and Cauchy–Schwarz. Since $L(z)+\|z\|^2 G$ is convex in matrix order, testing a mesh of spacing $1/g$ requires the additional subtraction $4G/g^2$ on the right, by bilinear interpolation as in FDJ2.

## FGL11 · NUMERICAL · A common radius of .3674

Run `python3 -I -S -B -W error checks/centers.py` from the phase. See the [checker](checks/centers.py), [integer witness](checks/centers.txt) and [receipt](experiments/centers.txt), Python 3.9.6. The witness is in raw bright cell order, one row per cell. Divide the first column by $10^6$ and the remaining five by $10^5$ for $p_i,l_i,d_{i1},d_{i2},e_{i1},e_{i2}$. Keep $\|H_i\|_\infty\le2$. The adjusted pairs lie in $[-2.25,2.25]^2$ and the grid spacing is $1/128$. The checker tests all $577^2$ grid points.

In the packet order f,T,X use $K_1,K_2$ supported on TX and XT, with upper entries $-.048$ and $.048\mathrm i$ respectively and lower entries fixed by skew symmetry. The checker verifies $R\succeq\operatorname{diag}(.000001,.61,.558)$ with $10^{-7}I$ margin on the calculated R, covering the FDJ4 rejection error. Thus use $U_a=\operatorname{diag}(0,.00413,.00378)$ by inverse order and direct multiplication. For each a the nonconstant matrix terms from $V_i$ sum to
$$
 A_a^\dagger (\sum_i m_i M_i) A_a+
  \left[\sum_i(-m_i d_{ia}+\mathrm i e_{ia}/l_i)M_i\right] A_a+
  A_a^\dagger\left[\sum_i(-m_i d_{ia}-\mathrm i e_{ia}/l_i)M_i\right].
$$
The remaining multiple of $M_i$ is $m_i\|d_i\|^2+\|e_i\|^2/l_i$. The program combines this last coefficient with the negative fixed price.

The computation uses FCN2 and FGL6 moments and the same five-term inverse Gram approximation. The arrays of raw packet entries and the coefficient weights for the fixed sums are rounded to $10^{-16}$. For the positive parts it uses the exact witness values and ten-decimal raw scores. In each grid row every active interval is found by integer square roots, then its three polynomial coefficients are accumulated by range addition as in FDJ4. The fixed matrix is rounded at scale $10^{41}$ before the exact Hermitian leading-minor tests.

Here are explicit operator norm allowances for (1). By the ALT2 linear packet conversion, each complex entry has total absolute error below $10^{-8}$ over the cells, as in FGL6. Including rounding, a weighted matrix sum with absolute weight bound $w\ge1$ therefore costs at most $4\cdot10^{-8}w$. It has norm at most $1.006 w$ for real weights by order. In particular the C error is below $2.8\cdot10^{-7}$ plus final moment rounding at $10^{-12}$, the $A_a$ error below $3\cdot10^{-7}$ by the inverse estimate, and $\|A_a\|<.082$ in both computations. Allow $6\cdot10^{-6}$ for each B as in FCN2. With $l_i\ge .022$, $|d_{ia}|,|e_{ia}|\le .25$ and $p_i\le1.24$, use weight bounds 45 on $m_i$, 12 on each linear weight, 13 on the fixed combined scalar and 1.24 on the positive part.

By telescoping, per a the quadratic term with the weight 45 costs at most
$$
 2(.082)(45)(1.006)(3\cdot10^{-7})+(.082)^2(45)(4\cdot10^{-8}) < 2.3\cdot10^{-6}.
$$
The two linear terms together with the skew terms cost at most
$$
 2[(24(1.006)+.048)(3\cdot10^{-7})+.082(24)(4\cdot10^{-8})]<1.5\cdot10^{-5}.
$$
Each $C_a A_a$ costs below $10^{-7}$. The fixed scalar and eight positive parts cost below $10^{-6}$ together, and the Gram and final rounding costs are below $10^{-8}$. These costs fit in the $.0001I$ guard after the mesh correction. The test passes at $r=.3674$, improving on the [FEJ3](TRANSPORT.md) .377 radius without additional signal assumptions.

## FGL12 · PROVED · A smaller curvature excess coefficient

In [FGL1](VOLUME.md) suppose the log density has Hessian at most $-bI$, $b>0$. Keep the disk radius T, area A and $\lambda=D/(4\pi)$ explicit. The coefficient multiplying $\int f(C-D)_+$ in the missed-mass inequality can be taken to be
$$
 \frac{2\pi}{D A b}.
$$
Keep the boundary coefficient $1/\lambda+A\exp(-\lambda A)$, or any upper bound on it. This uses the rearrangement and weight w of FGL1. The function called F below is the decreasing rearrangement there, independent of the matrix in FGL10.

If there are no levels above the maximum on the boundary, the boundary charge alone suffices as in FGL1. Otherwise the density has a unique interior mode. At all levels strictly above the boundary maximum the superlevel set is star-shaped about that mode. On each ray, the radial derivative of $-\log f$ at distance r from the mode is at least $br$ by the Hessian bound. Therefore between two levels having areas $t\le s<s_0$, the difference of squared radii is at most $2\log(F(t)/F(s))/b$. Integrate over directions with the polar area factor $1/2$ to obtain
$$
 F(s)/F(t)\le \exp[-b(s-t)/(2\pi)].
$$
In the coarea step of FGL1 keep $F(s)\int_{U_s}(C-D)_+$ on the right after isolating the constant D, with $U_s=\{f>F(s)\}$. For a fixed point y of rearranged area rank $t=|\{f>f(y)\}|<s_0$, the charge on $(C(y)-D)_+$ is thus bounded by
$$
 \int_t^{s_0}\frac{w(s)}{4\pi s}F(s)\,ds
 \le \frac{f(y)}{4\pi\lambda A}\int_0^\infty
       \exp[-bv/(2\pi)]\,dv .
$$
Here $w(s)/s\le1/(\lambda A)$ since that ratio increases up to A and decreases afterwards. Tonelli gives the stated coefficient. The hypothesis holds with b equal to the Gaussian precision for the affine likelihood family here, even after feedback, since at a fixed history the log of each positive affine factor is concave.

## FGL13 · CONDITIONAL · At least 35,700,001 launches

Keep $h,u,s,R,T,b$ from FGL5–7, the 24 spectral masks and the same raw drift certificate. Use $A=.784821$, allowed by FGL6. Take
$$
 N=35{,}700{,}000,\quad M=8N h^2(.3674/u)^2,
 \quad d=.19,\quad D=2b+M+d .
$$
Then $46<D<47$ and the coefficients in FGL12 are below .044 and .5 respectively. No strategy is told the radius of the unknown device.

For any exponent q and k accepted by the two FGL7 denominator tests with $z=.056$, the sum S of observed likelihood curvatures at $t=\|x\|^2$ obeys
$$
 \mathbb E_x e^{q S}\le e^{q(1+kt)M}.
$$
Indeed FGL3 only needs the bound on c supplied by FGL10–11 at each common history. The FGL7 bound on directional transcript information remains below 49, since the checker verifies $M(1+kT^2)<49$ for every pair used. Now $y_+\le e^{qy}/(q\exp(1))$ by maximizing $y\exp(-qy)$ on $y\ge0$. On $l\le t\le r$ the integrated curvature cost before the FGL12 coefficient is therefore bounded by
$$
 \int_l^r\frac b2 e^{-bt/2}\mathbb E_x(S-M-d)_+\,dt
 \le \frac{b(r-l)}2 \frac{.368}q
     \exp(q(Mkr-d)-bl/2).
$$
The expectation on the left includes uniform angular averaging. Use 200 equal intervals in $[0,T^2]$. In the checker the successive triples in `rates` give the last interval number starting at one, q and $10^6 k$ for the current group. These are bounds on the same expectation, so choosing the exponent by integration interval requires no change to the experiment or prior. Each positive factor after $b(r-l)/2$ on the right is rounded up to units of $10^{-15}$. All negative exponentials use the FGL7 degree 75 and 74 rational bounds on $[0,16]$.

The integrated cost after .044 is below .000261285. The argument of FGL4 with the same boundary charge gives
$$
 P\ge e^{-DA/(4\pi)}-.000261285
     -(1+7\pi T)e^{-bT^2/2}.
$$
Using the full rational costs, the [receipt](experiments/centers.txt) certifies $P>.054892790$, whereas success requires $P\le.05+.95\exp(-bR^2/2)<.054831766$. This excludes N and shorter horizons by padding, even on the spectral marginal alone. The frozen stationary LF4 ball, one common assignment to eight bright words plus dedicated rejection and adaptive bare probes are essential assumptions. No matching budget follows.

## Discovery and controls

13 December 2026, binary64. The checker reads the selected witnesses only. For discovery start with the FEJ3 prices, $l_i=.15$, $d_i=e_i=0$ and the stated rejection skew. Use the square grid at spacing $1/32$. Approximate the largest required radius in (1) and the corresponding unit vector v in the physical metric by scanning the grid, screening by minors, and repeated matrix squaring on the remaining generalized eigenproblems. At the active point use the following simultaneous updates, with $\alpha=.005/(1+j/650)$ at iteration j from zero. Normalize all scalar cell forms below by dividing by the trace of the packet cell matrix. Write $a$ for the normalized form of $M_i$, $b$ for the sum of the forms of $Q_{ik}(d_{ik}+\mathrm i e_{ik})$, and $w_k+\mathrm i u_k$ for the forms of $M_i A_k$. Put $v_i=H_i-d_i-z$, $E_i=\|v_i\|^2$, $J_i=\mathbf1_{p_i>E_i}$. Use
$$
 \Delta d_{ik}=1.8\alpha[m_i(w_k-a d_{ik})-8(1-l_i)J_i v_{ik} a],\qquad
 \Delta e_{ik}=2\alpha(u_k-a e_{ik})/l_i,
$$
$$
 \Delta l_i=7\alpha[b/l_i^2-(p_i-8[p_i-E_i]_+)a],
 \quad \Delta p_i=\alpha(1-8J_i)a(1-l_i^{\rm new}).
$$
Clip the shifts to $[-.22,.22]$, fractions to $[.022,.92]$ and prices to $[10^{-6},1.24]$. Keep the best candidate through 13,500 iterations and round as specified. A second run with starting fraction .12, step numerator .007 and update factors .6,4,11 for the two shifts and fraction gave a slightly larger pilot radius. At 5000 iterations on a preliminary grid of the same spacing and without the shifts, the approximate best radii with and without a rejection correction were .3689 and .3721 respectively. The preliminary correction used the TX entry of $-RG^{-1}C_a$ and the inverse of R directly. No global optimization is inferred. At the final witness the grid check with the same guards failed at .367. An initial .3677 check and an integrated comparison at a larger excess coefficient excluded 35.6 million. The stronger curvature estimate and .3674 check permit the final count. The controls concern only these particular estimates.
