# A rational interval for the success increment

2026-12-12 · Route 003-7

## Record check

[003-3](../../05-meta-and-planning/ROUTES-INDEX.md) explicitly permits a precision check. [M17](CAPTURE.md) requires a numerical error allowance. A search for interval arithmetic, rounding, Machin, Taylor, certification and rational checks in the project including context found only finite controls for this task. The [search](bibliography/) includes polynomial principal values and rational approximations. The purpose is a reproducible error certificate. No priority is requested for this arithmetic.

## Inputs and norm bounds

Use [M7–M9](ELECTRON-TEST.md). Let $y=2t/T$, measure $dy/2$, $\gamma=21/20$ and
$$
 f_j(y)=\int_{-1}^1\cos(\pi jq/2)e^{-i\pi y(q+\gamma)}dq,\quad j=1,3,\qquad
 f_0(y)=iy e^{-i\pi y\gamma}.
$$
Here $f_0=w_0/\sqrt3$. All three have norm at most one by line normalization for j positive and direct integration for zero. Use P equal to the 40-place decimal truncation of $\pi$ in the [program](checks/enclose.py). The program proves $P<\pi<P+10^{-40}$ by bounding each arctangent of $1/5$ and $1/239$ between its first 40 and 41 alternating terms. The identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ follows by applying the tangent doubling rule twice, giving $120/119$, then subtracting the second angle to get tangent one in the first quadrant.

Replace $\pi$ by P, use cosine through degree 68 (also degree 69) and the exponential through degree 70. Expand in $(-iy)^m$ using exact q moments. Round coefficients down on the $10^{-36}$ grid. For positive j the uniform error is bounded by
$$
 2\left(4\cdot10^{-40}+\frac{5^{70}}{70!}
                +2\frac{7^{71}}{71!}\right)+71\cdot10^{-36}<E_0=10^{-30}.
$$
The first term bounds the change in the two phases by their Lipschitz constants, with $j/2+1+\gamma<4$. The real-argument Taylor remainders use derivatives of modulus at most one for the exponential on the imaginary axis and for cosine. The cosine polynomial has modulus at most two. The factor two outside is the integration length. The auxiliary exponential through degree 69 incurs at most $2\cdot10^{-40}+4^{70}/70!$ before coefficient rounding. Thus the same norm error works for all three.

## Matrix elements

Compute the raw $2\times2$ Gram matrix G on $(f_1,f_3)$ and the sea elements $u_j=\langle f_0,A_0 f_j\rangle$, $j=1,3,0$. All are real by conjugate reflection. With $m_k=\int_{-1}^1 y^k dy$, the polynomial Gram entry for degrees m,n has weight $i^{m-n}m_{m+n}/2$. The sea adds to half that weight
$$
 \frac{i^{m-n+1}}{8\pi}\iint_{[-1,1]^2}
 \frac{y^m z^n-z^m y^n}{y-z}\,dy\,dz.
$$
For $m>n$ factor to get $\sum_{j=0}^{m-n-1}m_{m-1-j}m_{n+j}$. Swap and negate for $m<n$. Even degree differences give zero for this integral by parity. Each true matrix element differs from that on the approximate profiles by at most $2E_0+E_0^2$ by contraction. Replacing $\pi$ in the kernel denominator by P scales $A_0-I/2$ by $\pi/P$, giving an additional error at most $(1+E_0)^2\,10^{-40}/(2P)$ since $0\le A_0\le I$. The program pads each entry by $5E_0$.

## Result M18 — NUMERICAL with outward bounds

Put $u=(u_1,u_3)^T$. Orthogonal projection onto the raw pair is given by its column map times $G^{-1}$ times the adjoint column map. Thus the sum of squared sea couplings of $w_0$ to the two orthonormal profiles is $3u^T G^{-1}u$. The two couplings are real before combining them with relative phase i. Consequently
$$
 d=\sqrt{\det G},\qquad c=3u_0,\qquad \rho^2=\tfrac32 u^T G^{-1}u,\qquad
 \delta_{\rm success}=\frac4{25}\,d(\sqrt{c^2+4\rho^2}-c).
$$
The last expression is M9 divided by two at efficiency 4/5. Rational interval endpoints, all four endpoint products, inversion of strictly positive intervals and integer square roots rounded outwards at scale $10^{36}$ yield the [saved bounds](experiments/enclosure.txt)
$$
 0.00142023207508\le\delta_{\rm success}\le0.00142023207509 .
$$
This also excludes a zero coupling of the prescribed odd mode. Use the midpoint with a numerical allowance of $5\cdot10^{-15}$ for the ideal primary gap in M17. Physical parameter errors enter separately.

**Rounding record.** Subtracting the eight-place displayed success rates first gave 0.00142024. Rounding the difference after subtraction gives 0.00142023 at eight places. The initial table and raw run are preserved. This refinement changes no decision.
