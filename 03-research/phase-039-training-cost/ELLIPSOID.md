# Direction-dependent calibration uncertainty

## Record check

13 December 2026. Read the [decision](DESIGN.md#full-two-row-constraint-and-a-mixed-output-test), [question](README.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-257, [context](../../01-context/) and [prior comparisons](bibliography/). Reopen 039-241 by changing the raw admissibility bound and Gaussian escape calculation. Use the same [FGU1 scores, angle-zero mask and FGU2 single-row family](COLUMNS.md), [FGU3 volume comparison and FGU4–5 adaptive inequality](RADIAL.md). This calculation is separate from [the two-row obstruction](ALL-ANGLES.md). The probe menu, tolerance, nominal table, rejection, deployment and training history assumptions remain fixed. Coefficients and cutoff chosen after inspection. No novelty claim.

## FHL3 · PROVED · A union of ellipsoids in the admissible domain

Use $X=x^\dagger$ with $x\in L=(if)^\perp$ in the real Hilbert space. For each pure input choose the overall phase of $\psi$ so that $x^\dagger\psi$ is real and nonnegative. This leaves the physical state unchanged. In the linear change of raw probabilities the factor two cancels the one half in TV. Hence the linear TV contribution is at most
$$
 \frac h u |\Re\langle x,\psi\rangle|\left(\sum_i|h_i|\,|\Re\langle\psi,M_i f\rangle|+.000002\right).
$$
Drop the denominator $1+s\ell\ge1$ and use Cauchy–Schwarz over the POVM terms involving $C_1f$ in FGU1. The remaining mixture costs at most s. Importantly the absolute value encloses a **real** overlap. Taking its complex modulus would lose direction information.

Let c denote complex coefficients of $\psi$ in the original packet basis. Set $y=(\Re c_f,\Re c_T,-\Im c_T,\Re c_X,-\Im c_X)$. Let $v_i$ contain the five tabulated entries $(ff,\Re fT,\Im fT,\Re fX,\Im fX)$ of $M_i$ in that order. Then $y^t v_i$ is the computed real overlap. Summed with weights $|h_i|$, the error is at most $3(14)(1.003)10^{-8}$ by the FGU1 entry errors and $\|c\|\le1/\sqrt{.995}<1.003$.

Choose positive $d_i$ and form
$$
 S=\sum_i |h_i|d_i,\qquad A=\frac S{u^2}\sum_i\frac{|h_i|}{d_i}v_i v_i^t.
$$
Weighted Cauchy–Schwarz bounds the computed sum divided by u by $\sqrt{y^t A y}$. Write D for the pullback of this form to the physical real Hilbert space. It annihilates $if$. The singular norm bound on the map $\psi\mapsto y$ and the min-max principle bound the ordered decreasing eigenvalues of D on L by $\lambda_k$ if those of A are at most $.995\lambda_k$. Use an orthonormal eigenbasis of D on L to write the coordinates $x_k$.

Take $\lambda=(.519,.227,.227,.132,.132)$, $B=1.119$, $h=.00042$, $s=.000030$. For any $\eta$ with positive denominators put
$$
 {\cal E}_\eta=\left\{x\in L:\sum_{k=1}^5\frac{\eta^2 x_k^2}{2\eta B-\lambda_k}\le1\right\}.
$$
By weighted Cauchy–Schwarz, membership implies $\eta^2|\Re\langle x,\psi\rangle|^2+\langle\psi,D\psi\rangle_{\mathbb R}\le2\eta B$ for every unit input, also if there is a component along $if$. Arithmetic-geometric mean bounds $|\Re\langle x,\psi\rangle|\sqrt{y^t A y}$ by B. Take the union E of these ellipsoids for $\eta=.30,.34,.38,.42,.46$. All points have norm below 2.6. The two linear errors together after multiplication by $2.6/u$ are below .000020. Thus the FHL4 guards imply raw TV at most $h(B+.000020)+s\le.0005$ on the union, also on mixed inputs by convexity. This is one family of stationary devices, each of which must satisfy the same accuracy promise.

## FHL4 · NUMERICAL · Common real matrix and success volume

Use the first FGU1 score including rejection. Choose $d_i$ by rounding $\sqrt{v_{i1}^2/2+\sum_{k=2}^5 v_{ik}^2/8}$ down to 24 decimal places. The [checker](checks/ellipsoid.py) verifies positivity and computes the matrix before multiplication by $S/u^2$ with summands rounded to 16 decimal places. Since $S<1$, the product before division by $u^2$ has operator norm error below $5(8626)10^{-16}$. Use a $10^{-8}$ guard at that scale. Positive Schur pivots bound the largest eigenvalue of A on all coordinates, coordinates 2 through 5 and coordinates 2 through 3 by .995 times .519, .227 and .132 respectively. Interlacing gives the five bounds in FHL3. Projection and the $196\cdot10^{-8}$ transfer guard yield $\ell=\|Y\|^2\le\sum_i p_i h_i^2/u^2<.9972$.

For FGU3 write H for the first contrast and $r=V^\dagger D_{\rm event} Y$, $a=\Re\langle f,r\rangle$. The first column of the packet coefficient matrix of H has Euclidean norm below .12 with the printed overlaps. The checker leaves enough slack for a $10^{-6}$ change in that ceiling since $1.003(.120001+1.05\cdot .005)<.13$. Indeed $H=U H_{\rm packet}U^\dagger$ for the packet map U, $\|U\|\le1.003$, $\|H_{\rm packet}\|\le1.05$ by the FGU1 pivot test, and $U^\dagger f$ differs from the first coordinate vector by less than .005. Thus $\|Hf\|<.13$. If $\|r\|\le.122$, the FGU2 guard $ua>.04993$ gives $\|r-af\|<.029$. It follows that $\|Hr\|\le .13(.122)+1.05(.029)$. Replace $R\|H\|\|r\|$ by $2.6\|Hr\|$ in the FGU3 trace pairing to obtain $ua>.05087$. For $\|r\|>.122$ use $.04993(u\cdot.122)^4>.05087^5$. FGU3 now gives equivalent radius $\rho=.781$ with the present s. This applies to the union directly, since the same operator inequality holds between any two feasible points irrespective of the ellipsoid used to establish admissibility.

## FHL5 · CONDITIONAL · At least 91,000,001 calibration launches

Apply FGU5 with the improved trace price in FHL4. Take
$$
 N=91{,}000{,}000,\quad M=4Nh^2(.9972),\quad T=3.25,\quad w=.45,
 \quad b=4.2,\quad\delta=1.35,\quad q=3,\quad k=.0072,\quad z=.077,\quad c=s/(4h^2).
$$
The family exists on the full extension ball since $h^2T^2<s$. The entire union lies below $T-w$, so the cutoff equals one there. Count everything outside E as failure instead of everything beyond a fixed radius. The contradiction uses the full Gaussian probability of escaping E in place of $Q_5(bR^2)$. There is no union charge since the same likelihood and the same success test apply throughout.

For a uniform unit direction n in L set $t=|n_1|$ and $v=(n_2^2+n_3^2)/(1-t^2)$ off the null endpoints. The density of t is $3(1-t^2)/2$, independent of v which is uniform on $[0,1]$. This follows from spherical slices and the independent exponential squared lengths of the last two Gaussian pairs before normalization. For each $\eta$ let $a_\eta,c_\eta,d_\eta$ be the inverse squared radii at coordinates 1, 2 and 4. The directional escape is
$$
 Q_5\!\left(\frac{b}{\min_\eta[a_\eta t^2+(1-t^2)(c_\eta v+d_\eta(1-v))]}\right).
$$
Since $a_\eta\ge c_\eta\ge d_\eta$, this is increasing in t and v. Take upper endpoints in 64 equal t bins and eight equal v bins with exact probability weights. Round the argument down to $10^{-5}$ before applying $Q_5$ and each upper bound up in $10^{-12}$ units. Use the degree 120 and 121 Taylor bounds, Machin formula and integer roots of FGU6.

The [receipt](experiments/ellipsoid.txt) gives escape below .009280758, curvature and cutoff charges below .001142449 and .000023683. With the terminal arithmetic rounded only after subtraction, the required lower failure is above .060191562, while the confidence promise gives an upper limit below .058816720. These are incompatible. Shorter policies can be padded. All encoders and adaptive bare probes are covered, even if raw words are available to the learner. The [upper construction](TRIPLET.md) is unchanged. A parametric physical drift family need not include these stationary alternatives.

## FHL6 · NUMERICAL · Near saturation of the raw scalar trace bound

Use the same single row and input f at the center. With $L_h=\operatorname{diag}(h_i)$ put $B_2=\|L_h Vf\|^2$, $t_i=\|Y_i\|^2$ and $b_i=\langle (Vf)_i,Y_i\rangle$. The checker gives $B_2>.17672$ and $\|L_h^2Vf\|<.868$ by transfer allowances $196\cdot10^{-8}$ and $14^4\cdot10^{-8}$ on squared norms. Therefore $\|L_h Y\|\le(.868+14(.000002))/u$, giving $\sum_i h_i^2 t_i<4.3$. Orthogonal projection gives $\sum_i h_i\Re b_i=(B_2-\|C_1 f\|^2)/u$. Only the axial coordinate contributes for this input. The center Fisher trace divided by $4h^2$ is
$$
 \frac{1}{1+s\ell}\sum_i\frac{(\Re b_i)^2}{p_i+s t_i}
 \ge\frac{(B_2-(.000002)^2)^2}{u^2(1+s)(B_2+4.3s)}>.996
$$
by Cauchy–Schwarz and monotonicity in $B_2$. Null words contribute zero. The weighted score sum used in FGU5 can only be larger. Any uniform improvement to .9972 by this route with raw access is therefore small. No simultaneous high information on the other four directions follows. No lower information guarantee is implied for a particular compressed encoder.

Run `python3 -I -S -B -W error checks/ellipsoid.py` from phase 039. The only executable dependency is the pinned phase 035 table. Python 3.9.6, standard library, no sampling.

## Selection and controls

Binary64 screening used the computed FGU1 columns. For the real overlap vectors v_i, try d_i²=t v_{i1}²+(1−t)Σ_{k=2}^5 v_{ik}²/4. At t=1 the leading real drift factors after conversion were about .717 and .703, giving little anisotropy between these two directions. At t=.5 they were about .718 and .475. Smaller t increased the largest factor. This suggested the retained weight. The proof uses packet-coordinate caps and the Gram floor. A first matrix product in binary64 emitted a divide-by-zero warning. Replaced that pilot's dot products with explicit contractions, then used exact rationals for all final matrix entries and tests.

Scanned s from .000015 through .000050, b around 4–5.5, q from .5 to 4.5, and several cutoffs, slacks and ellipsoids. At 88 million the first s=.000015 trial missed the comparison with the original curvature charge. Some pilots used a rounded success radius .783 below their actual .783382 bound. They are diagnostic only. Reducing the radius by the estimate on Hr and relaxing the radial promise to a union of ellipsoids permits the final comparison. A single η=.38 and a common bound .227 on the four remaining eigenvalues missed at 91 million with the preliminary settings. Two pairs of directions, with 16 bins for the pair fraction and 128 for the first coordinate, still missed at 92 million for the three selected values of s with the FGU4 coefficient. A preliminary clipped-charge comparison was also tried, with some positive pilot margins at 92 million, but that extra argument is not used here. The retained 64 by 8 test at 91 million preserves a margin greater than .001. No optimization over all weights or priors is inferred.
