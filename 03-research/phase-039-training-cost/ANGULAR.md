# The information cost of using the same eight bright words

## Record check

13 December 2026. Reviewed the [decision](DESIGN.md), [rules](../../GUIDELINES.md), status, [register through 039-105](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [context](../../01-context/), [FCN1–3](COHERENT.md), [FCH1–5](PACKING.md), [FCZ1–4](LOSS.md) and [precedents](bibliography/). Searches covered common encoders, vector quantization, transmitted likelihood, conditional scores, matrix interval costs, location problems and adaptive testing. Reopen 039-93 to 039-95 by pricing three directions at a common history and transporting the resulting deficit through the likelihood recursion. Use the same seven physical devices, stationary drift, trusted adaptive inputs and disjointness proof of FCN3. All numerical choices followed inspection. No hardware implementation or priority claim.

The first result improves each direction separately. The second exploits the fact that the next probe and encoder at any common history must be the same under all seven hypotheses. Summing bounds for different probe optimizers would lose that restriction. The third result gives a way to use it even when histories under the hypotheses have different probabilities.

## FDJ1 · PROVED · Interpolate the scalar score and keep rejection

Use the notation of [FCZ1–2](LOSS.md). Put $u=.3958$, $s=.000053$, $t=.0001965$, $d=4t^2$. The three unit directions n have angles 0, 60 and 120 degrees. Each represents both outer devices along that line. On a probe at a given history define
$$
 c_n=\sum_j g_{n,j}^2/a_j^2 .
$$
This is the quantity of FCZ1, invariant under sign reversal. The letter j here denotes a transmitted label. Use $\zeta=W^{-1}\psi$ for pure inputs. Write $R=M_{\rm reject}$, $M_b=I-R$, $C=C_n=M^*h_n$ and $B=B_n=M^*(h_n^2)$. Let $U$ be the packet map and $G=U^\dagger U$. In packet coordinates $\zeta=Uv$, put $E=e_1e_1^*$ for the projector on the first **coordinate**. A tilde denotes $\widetilde L=U^\dagger L U$. In particular $\widetilde{L_1L_2}=\widetilde L_1 G^{-1}\widetilde L_2$.

For a real codebook of eight bright centers $\alpha_j$ define $m(x)=\min_j(x-\alpha_j)^2$. Then $m(x)-x^2$ is concave as a minimum of affine functions. With grid spacing $1/g$, $g=64$, replace x by the adjacent grid points with barycentric weights, writing $\mathbb E_x$ for that two-point law. Since its variance is at most $1/(4g^2)$,
$$
 m(x)\ge \mathbb E_x m(X)-1/(4g^2).
$$
Apply this to bright scores of absolute printed value at most two, splitting each packet effect between its adjacent nodes. The FCZ2 nearest-center argument now applies to the nodes themselves. Every block is consecutive and **every node in the block can be kept**, including the first. Let D be the eight-block price computed by the same six-by-six pivot test as FCZ3 on these weighted nodes. The bright squared-distance cost on the original scores is bounded below by
$$
 D|v_1|^2-\|\zeta\|^2/(4g^2)-10^{-6}\|v\|^2 .                 \tag{1}
$$
The final term covers transfer as in FDJ4.

Apply the FCZ2 squared-norm inequality with $0<l<1$ on the bright labels only. The dedicated rejection cell still contributes its own residual $\langle\zeta,(zI-C)R(zI-C)\zeta\rangle$, with z equal to the rejection score minus its fitted coefficient. In seeking a bound for all coefficients one may let z vary over the entire real line. Combining with (1), the estimate $u^2 c_n\le r_n^2\|\zeta\|^2$ follows if, for every z,
$$
 Z-zA+z^2\widetilde R\succeq (1-l)10^{-6}I,
$$
where
$$
 \begin{split}
 A&=\widetilde{CR+RC},\\
 Z&=\left(r_n^2-\frac{1-l}{4g^2}\right)G-\widetilde B
 +2\widetilde{C^2}-l^{-1}\widetilde{C M_b C}+(1-l)D E .
 \end{split}                                                     \tag{2}
$$
Indeed $C^2+CRC-(l^{-1}-1)CM_bC=2C^2-l^{-1}CM_bC$. Thus (2) prices the rejection score without constraining the estimator to choose any particular value there.

## FDJ2 · PROVED · A two-dimensional price for a common assignment

Take a single probe and assignment S. Use $H_i=(h_{1,i},h_{2,i})$ for the two Cartesian scores of FCN2, so $h_{n,i}=n^t H_i$. Let N denote the matrix with the three unit directions as rows in this paragraph. Then $N^tN=(3/2)I_2$. A triple of fitted coefficients for word j is a real vector $a^{(j)}$ in three dimensions. Orthogonal projection on the range of N gives
$$
 \sum_n (h_{n,i}-a^{(j)}_n)^2
 \ge \tfrac32 \|H_i-z_j\|^2,\qquad z_j=\tfrac23 N^t a^{(j)} .
$$
Because the same $S_{ij}$ multiplies all three terms, averaging over words at cell i still costs at least $3/2$ times the squared distance to the nearest of **eight** points in the plane.

Keep only bright i with $H_i\in[-2,2]^2$ and project all centers onto that square. Distances there cannot increase. For those cells define
$$
 p_i=.04+.15\|H_i\|^2,\qquad
 P=\sum_i p_i M_i,\qquad
 K(z)=\sum_i[p_i-\|H_i-z\|^2]_+ M_i .
$$
The operator sum of squared distances to the nearest center, weighted by $M_i$, dominates $P-\sum_{j=1}^8 K(z_j)$. This is the scalar inequality that a maximum of eight positive parts is bounded by their sum. It is a direct dual bound on the cost of placing eight centers. No triangle inequality for squared distance is required.

Use $l=.4$ for all three bright inequalities, dropping the nonnegative rejection residual for this joint test. Write an overbar for the mean over n. Put
$$
 J=\overline{C_n^2}-(1/l-1)\overline{C_n M_b C_n}.
$$
Since $N^tN=(3/2)I_2$, each averaged quadratic expression is the half-sum of its two Cartesian values. The joint bound $u^2\overline c\le r_*^2\|\zeta\|^2$ follows if
$$
 r_*^2 I-\overline B+J+\tfrac{1-l}2\,[P-8 K(z)]\succeq0         \tag{3}
$$
at every z in the square. Indeed average (3) over the eight centers. Each scalar function $[p_i-\|H_i-z\|^2]_++\|z\|^2$ is convex, being a maximum of a quadratic and an affine function. Bilinear interpolation on the square grid with spacing $1/g$ therefore bounds $K(z)$ above by the interpolated K plus $I/(2g^2)$, using $\sum_i M_i\preceq I$. It suffices to test (3) on the grid after subtracting $2(1-l)I/g^2$.

Mixed probes obey both bounds by stacking the components with square roots of their mixing weights and Cauchy–Schwarz. At every history, $\|\zeta\|\le1$ for each pure component. Write
$$
 \kappa_n=(r_n/u)^2,\qquad b=\tfrac13\sum_n\kappa_n,\qquad a=(r_*/u)^2 .
$$
The two conclusions used below are $c_n\le\kappa_n$ and $\overline c\le a<b$. Both are conditional on a common history, without a restriction on how the probe there was chosen.

## FDJ3 · PROVED · Transport the deficit under the center law

Let $P_0$ denote the transcript law of the central device and $P_{n,\pm}$ those of the positive and negative tilts along n. Include independent learner coins and pad up to the budget. At each common history write the one-step outer laws relative to the center as $1\pm Z_n$ on each possible next outcome. From FCH2, the center probability $p_j$ dominates $a_j^2+s b_{n,j}^2$ and $p_j Z_{n,j}=4t g_{n,j}$. Hence
$$
 |Z_n|\le 2t/\sqrt{s}<\epsilon=.055,\qquad
 \mathbb E_0[Z_n^2\mid\text{history}]\le4d c_n.             \tag{4}
$$
The three increments are the projections of one real two-vector because the tilt is linear and the denominator is common. Thus $\max_n Z_n^2\le(2/3)\sum_n Z_n^2$ pointwise. Zero center probabilities can be ignored.

Start with the [FCH1](PACKING.md) overlap for each edge using $s'=\kappa_n s$, $d'=\kappa_n d$ as in FCZ1, and put $y=.753$ on the central side. The physical devices are unchanged. In the one-step proof of FCH1 the actual mean of its auxiliary variable z is at most $d c_n$ by FCZ1. The conditional expected Taylor loss there is bounded by $A_n d c_n(K+C'_n v^{-3/2})$, with $A_n\ge1$ and $C'_n\ge0$ the constants of FCH1 and K now the Gaussian kernel of [FCO1](OVERLAP.md). Thus at least $d(\kappa_n-c_n)K$ can be credited back at every step, using the original deterministic comparison variance and retaining the full original error terms.

To see what this contributes to each overlap, after j observations put
$$
 Y_{n,\pm}=\tfrac12\log\frac{dP_0^{(j)}}{dP_{n,\pm}^{(j)}},\qquad
 D_n=\tfrac12(Y_{n,+}+Y_{n,-}),\qquad
 X_n=\tfrac12(Y_{n,+}-Y_{n,-}) .
$$
All these laws have the same support by (4). In FCO1 the product of the midpoint path measure and its weight $w_j$ is the geometric mean of the two transcript laws. This is exactly $e^{-Y_{n,\pm}} dP_0^{(j)}$. Consequently the step credit to the lower bound on the weighted overlap is at least
$$
 d\,\mathbb E_0[(\kappa_n-c_n)e^{-Y_{n,\pm}}K(v_n,y+Y_{n,\pm})],  \tag{5}
$$
where $v_n=.0185+(N-j-1)A_n\kappa_n d$ for budget N. This change of measure allows comparison at the same histories, even for feedback. Also
$$
 D_n=-\tfrac14\sum_{k\le j}\log(1-Z_{n,k}^2)\ge0,\qquad
 \mathbb E_0 D_*\le \frac{2adj}{1-\epsilon^2},
 \qquad D_*=\max_n D_n .                                         \tag{6}
$$
For (6) use $-\log(1-z)\le z/(1-z)$, then bound the maximum of sums by the sum of maxima and use (4) and $\overline c\le a$.

For any block of tested steps take $3\le L\le v_n\le H$ and $M\ge\mathbb E_0 D_*$. Define
$$
 K_0=\frac{\exp(-H/2-y^2/(2L))}{\sqrt{2\pi H}},\qquad
 F(D)=\exp[-(1+y/L)D-D^2/(2L)] .
$$
Averaging the kernel factor in (5) over the two signs and dividing by $K(v_n,y)$ gives exactly
$$
 \exp[-(1+y/v_n)D_n-D_n^2/(2v_n)]
 \exp[-X_n^2/(2v_n)]
 \cosh\big((1+(y+D_n)/v_n)X_n\big).
$$
When $|X_n|\le1.5v_n$ the last two factors have product at least one. Indeed $\log\cosh x/x^2$ decreases on $x>0$ by differentiation, since $2\log\cosh x-x\tanh x$ is nonnegative by differentiating once more. At $x=1.5v_n$, use $\log\cosh x\ge x-\log 2\ge x^2/(2v_n)$. On the indicated range the sign average before division is therefore at least $K_0 F(D_*)$.

The function F is decreasing and convex on the nonnegative line. Its tangent at M is nonpositive beyond $M+1$ and is at most one everywhere on that line. If $D_*\le M+1$ but $|X_n|>1.5v_n$ for some n, then at least one log ratio Y is below $M+1-1.5L$. Since $\mathbb E_0 e^{-2Y}=1$, the probability of the latter event, unioned over the six edges, is at most $6\exp(2M+2-3L)$. Hence the three sign averages are bounded below simultaneously by $K_0$ times the positive part of the tangent at $D_*$ minus that exceptional event indicator, with the subtraction **inside** the positive part. The average of the three nonnegative coefficients $\kappa_n-c_n$ is at least $b-a$. Take expectations and use (6) and the negative slope of the tangent. Each step in this block adds at least
$$
 d(b-a)K_0\,[F(M)-6\exp(2M+2-3L)]_+                         \tag{7}
$$
to the six-edge mean lower bound. Credits outside the chosen blocks may be dropped.

## FDJ4 · NUMERICAL · Three interval prices and one common matrix test

Run `python3 -I -S -B -W error checks/angular.py` from this phase. The [checker](checks/angular.py) verifies the digest of the reviewed FCZ calculation and uses the same synthesis and the same rounded scores. The [receipt](experiments/angular.txt) was obtained with standard-library Python 3.9.6 in about 19 seconds. Computations below are integer or rational, with integer square-root brackets. The three values D are rounded down.

| Angle in degrees | l | D at least | $r_n$ | Lower overlap before (7) |
|---:|---:|---:|---:|---:|
| 0 | .34 | .005386867 | .3915 | .040951238238 |
| 60 | .36 | .005332605 | .39195 | .040726575461 |
| 120 | .28 | .005438318 | .3914 | .041001300255 |

Use $r_*=.382$ in (3). The square grid has 257 points per side. Here are details of the enclosures.

* For (1), use the nominal rows of FCZ3 rounded to units of $10^{-18}$ in packet coordinates. Round again after interpolation and multiplication by the node and its square. Apply the integer pivot and partition recurrence of FCZ3, starting every block at its first node and retaining all 257 nodes. The interpolation weights on the true and printed packet effects use the same printed score. They sum to one for each retained cell. Thus the absolute transfer estimate in FCZ3 still applies, including its clipping argument for the angle error. Even counting two nodes per cell, the combined rounding charge in the quadratic form is below $10^{-11}$, since each moment entry costs less than $6\cdot10^{-18}$ per node and centers have magnitude at most two. The full $10^{-6}$ in (1) covers these costs in addition to the displayed interpolation loss.
* In packet coordinates use $J_G=I+Q+Q^2+Q^3$ for the inverse Gram, with Q equal to identity minus the printed Gram. The Gram entry error below $10^{-10}$, spectral bounds $.995,1.005$ and geometric remainder give $\|J_G-G^{-1}\|<2\cdot10^{-9}$. Compute packet products by inserting $J_G$ between packet factors. Rejection is computed from the last raw row and $\widetilde M_b$ by subtraction from the printed Gram.
* The norms of the errors in $\widetilde B,\widetilde C,\widetilde R$ are below $6\cdot10^{-6},10^{-6},2\cdot10^{-8}$ respectively. For B use FCN2. For C each linear moment coordinate costs at most $7(2.3\cdot10^{-9})+3(7\cdot10^{-12})$ before packet conversion. The conversion adds at most two such errors plus the small overlap correction, well inside the stated norm guard. For R use the $5\cdot10^{-9}$ entry estimate of FCZ3. Rounding each row and moment at $10^{-18}$ contributes below $10^{-11}$ per entry. Both true and computed packet C have norms below .081 by FCN2. Packet effects and inverse Gram have norms below 1.006. By telescoping, $\widetilde{C^2}$ has error below $2\cdot10^{-7}$, $\widetilde{CM_b C}$ below $2\cdot10^{-7}$, and A below $2.2\cdot10^{-6}$. For example the two C replacements in the middle product cost at most $2(.081)(1.006)^3 10^{-6}$, leaving room for the two inverse and the bright-effect replacements. Thus (2) on $|z|\le1$ has matrix error below $11\cdot10^{-6}$ including the transfer term of (1).
* For $z=k/256$ with $-256\le k\le256$ check (2) with margin $.00002I$. The three matrices are rounded to units of $10^{-12}$ before these mesh tests, with total norm cost below $10^{-11}$. Between adjacent nodes the true quadratic lies below its chord by at most $1.006/(4\cdot256^2)$ in norm. The derivative tests $2\widetilde R\pm A\succ .00002I$ on the calculated matrices imply outward monotonicity for $|z|\ge1$ after transfer. This covers all real rejection coefficients.
* For (3) use the actual ten-decimal Cartesian scores defining the devices. At a fixed first grid coordinate the positive part in K is a quadratic on the integer interval where it is positive and zero elsewhere. Find that interval by integer square roots. Add its three coefficient vectors at the left end and subtract immediately after its right end, then take prefix sums along the second coordinate. This evaluates the full sum at every grid point exactly on the rounded packet rows. The factors in P and K are bounded by 1.24, so the FCZ3 entry estimates give norm costs below $2\cdot10^{-8}$ each. The code tests positive leading minors of the resulting three-by-three Hermitian matrix after subtracting both the grid correction of FDJ2 and $.00002 I$. Rounding its fixed part contributes less than $10^{-20}$ in norm. The total transfer, including the averaged B and C products, costs below $10^{-5}$, leaving a positive margin everywhere.

## FDJ5 · CONDITIONAL · The common word count

Take $N=26,700,000$. Use (7) for the first five million launches only, in 50 blocks of 100,000. For block indices $j_0\le j<j_1$ set
$$
 L=.0185+(N-j_1)(.96)d,\quad
 H=.0185+(N-j_0)(1.01)d,\quad
 M=2ad j_1/(1-.055^2).
$$
Indeed $.96\le A_n\kappa_n\le1.01$ by the table and FCH1, and $L\ge3$ on these blocks. Evaluate negative exponentials by the degree-41 lower Taylor polynomial. All arguments in absolute value are at most 11, so adding .001 is more than the $11^{42}/42!$ remainder required for the upper tail. Use $\pi<3.142$ in $K_0$.

The mean of the separate [FCH1](PACKING.md) bounds is above .040893037984. The simultaneous contribution (7) adds more than .000405437489, giving a mean above .04129847547. By [FCZ1](LOSS.md) the same mean under success with confidence .95 must be below .04124225011. The contradiction excludes **26,700,000** launches. Shorter policies can be padded, so at least **26,700,001** are necessary under the phase assumptions, even for the spectral law alone.

The separate comparisons at this count fall short before the common credit. No information deficit has been applied twice. The separate costs fix deterministic variance steps in FCH1. Equation (5) uses only the unused part of those steps. The joint inequality needs the same encoder across directions at each history. It would not apply to raw training access or transmission of the setting in addition to the word. The physical displacement and disjointness are exactly those in FCN3, with no assumption that the actual faults arise from a particular laboratory actuator.

## Controls and limits

* Earlier scalar nearest-center prices discarded one bin per consecutive block. The new interpolation prices increase all three cost guarantees. A control using (2) without a common price excluded 26,600,000 with mean overlap above .04126125, but fails the displayed test at 26,700,000. The latter failure concerns that lower estimate alone.
* An exploratory binary64 trial charged the two-dimensional error only against the first packet amplitude. A bounded penalty $\eta x^2/(\eta+x^2)$ for scalar error x followed by a separate matrix penalty for the transverse state components produced a positive scalar bound but lost much of it on those components. Another trial added a common regularizing multiple of each block mass before taking the last-coordinate pivot, then subtracted the same charge globally. Values from .0002 to .005 increased the exploratory cost radii. Neither relaxation enters the certificate.
* The selected two-dimensional price came from a deterministic scan of constants .0225, .03, .04 and squared-radius weights .10 through .35 by .05, followed by direct matrix checks. A scalar test on the first packet did not control arbitrary adaptive probes. Retaining the operator inequality and the common-center law addresses both restrictions. No optimal price, quantizer, input or minimum launch count is claimed.
