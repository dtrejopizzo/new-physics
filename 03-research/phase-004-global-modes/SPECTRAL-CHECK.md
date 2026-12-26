# A certificate on the continuous spectrum

2026-12-12 · [G4 and G5](GLOBAL-BOUNDS.md) · Routes 004-6 to 004-8

## Record check

Checked the [register](../../05-meta-and-planning/ROUTES-INDEX.md), project and context for finite Hilbert transform, spectral resolution, Taylor bounds, interval arithmetic, logit coordinates and moments. [M18](../phase-003-fermionic-readout/ENCLOSURE.md) treats one particular gate. Here the calculation requires the full interval resolvent. The [search](bibliography/) located the known interval diagonalization in C09. Its use here carries no priority claim. The global inequalities were derived before these numerical tests. The two rejected calculations and subsequent threshold choice are [recorded separately](experiments/).

## Spectral convention — CITED G6a

[Casini and Huerta, preprint v3](../../00-references/electron-coherence/0903.5284v3.pdf), pp. 5–6, (30)–(36), give the kernel, resolvent and eigenfunctions. Specialize to one interval and conjugate the kernel sign. Here is a normalization check. Start in $L^2((-1,1),dy/2)$ with $y=2t/T$. The sea acts as half the identity plus $i/(2\pi)$ times the principal value integral with kernel $1/(y-y')$ against $dy'$. Set
$$
 x=\log\frac{1+y}{1-y},\quad y=\tanh(x/2),\quad
 (Uf)(x)=\tfrac12\operatorname{sech}(x/2)f(y).
$$
This is unitary to $L^2(dx)$. Under U the principal part becomes convolution with $i\,\operatorname{csch}(x/2)/(4\pi)$ in principal value. Substitution is valid first on interior smooth test functions, as the two cutoff radii have ratio tending to one. With unitary Fourier kernel $e^{-isx}/\sqrt{2\pi}$, (34)–(36) use the opposite sign for the incoming plane wave. Thus the multiplier of the unscaled principal value is $-i\pi\tanh(\pi s)$ here. The bounded operator extends by density. The multiplier of A and the Fourier transform of $U1$ are
$$
 \lambda=\frac{1+\tanh(\pi s)}2,\qquad
 \widehat{U1}(s)=\sqrt{\pi/2}\operatorname{sech}(\pi s)=\sqrt{d\lambda/ds}.
$$
The second identity follows by setting $u=e^x$ in the integral and using the Euler beta integral with arguments $1/2\pm is$. Divide all transformed functions by $\sqrt{d\lambda/ds}$ to use Lebesgue measure on $(0,1)$. The constant aperture function becomes 1. Its sea mean must be $1/2$.

## Lemma G6b — PROVED. Signal moments and tails

Write $z=2\pi s=\log(\lambda/(1-\lambda))$. Under the normalized transform $(-iy)^n$ has real polynomial image $P_n(s)$, with
$$
 P_{-1}=0,\quad P_0=1,\qquad
 (n+1)P_{n+1}=-2sP_n-nP_{n-1}.
$$
Indeed differentiate $U((-iy)^n)$ in x using $dy/dx=(1-y^2)/2$ and integrate by parts. The differentiated profiles and derivatives decay exponentially at both ends, so the Fourier derivative rule applies. The code represents these polynomials in $z^k/k!$, where multiplication by z shifts a coefficient up and multiplies by the destination index.

For complex t near zero put
$$
 M(t)=\int_0^1 e^{tz}d\lambda
 =\Gamma(1+t)\Gamma(1-t)=\frac{\pi t}{\sin(\pi t)} .
$$
Throughout this section M with scalar argument is the moment generating function. The matrix M without argument is the graph Gram matrix. Beta integration gives
$$
 \int_0^1 \lambda^j e^{tz}d\lambda
 =\frac{M(t)}{j+1}\prod_{k=1}^{j}(1+t/k).
$$
In particular the multiplier for $j=1$ is $(1+t)/2$. Let $c,c+b>0$, $b=\pm1$ and $D_c=\log((c+b)/c)$. Then
$$
 \int_0^1 \frac{e^{tz}}{c+b\lambda}d\lambda
 = M(t)\frac{1-e^{-D_c t}}{bt},\qquad
 \int_0^1 \frac{e^{tz}}{(c+b\lambda)^2}d\lambda
 = M(t)\frac{e^{-D_c t}}{c(c+b)} .
 \tag{9}
$$
For the first identity substitute $u=\lambda/(1-\lambda)$ and split $1/[(1+u)(c+(c+b)u)]$ into partial fractions. Integrating separately for $-1<t<0$ and using $\int_0^\infty u^t/(1+u)\,du=-\pi/\sin(\pi t)$ gives (9). The difference extends analytically through zero by domination on every smaller strip $|\operatorname{Re}t|\le r<1$. Negative differentiation in c gives the second identity.

For a product $\sum_j v_j z^j/j!$ and multiplier $M(t)D(t)$, the integral is $\sum_k D_k\sum_{j\ge k}v_j M_{j-k}$ with ordinary power-series coefficients on the right. The inner sum is tabulated once. All three raw products come from the two restricted profiles $b_1,b_3$ in the [paper](../../04-papers/01-two-mode-discrimination/main.tex). Use the [phase 003 rational construction](../phase-003-fermionic-readout/ENCLOSURE.md) through degree 70 with $L^2$ errors at most $10^{-30}$, verified again in the code. For weight W, pad each raw entry by $3\cdot10^{-30}\|W\|_\infty$ using unitarity, raw norms at most one and the product error $2\epsilon+\epsilon^2$. This bounds the entire omitted tail even near $\lambda=0,1$. Orthonormalize after padding. The same algorithm at arbitrary accuracy uses higher Taylor degrees with factorial tails, a finer coefficient grid, Machin intervals for $\pi$ and finer arithmetic. Every polynomial calculation then has finitely many operations and denominators bounded away from zero for fixed resolvent parameters. This establishes the computability needed in G4.

## Lemma G6c — PROVED. Resolvent construction of the gates

Write $S_0=[\alpha,\zeta]$ for the Gram–Schmidt frame from (16) of the paper, and $E=2^{-1/2}\begin{pmatrix}1&1\\ i&-i\end{pmatrix}$, so $S_0 E=[e,v]$. Given $a>1$ and $N_0=\begin{pmatrix}n&z_0\\\bar z_0&m\end{pmatrix}\ge0$, seek $Y=S_0E+X$ with $X=\mathcal L_{a,N_0}^{-1}R_0$ from G3. In the spectral representation define
$$
 D(\lambda)=\operatorname{diag}(a-\eta\lambda,a-1+\eta\lambda)+N_0,\quad
 Y(\lambda)=S_0(\lambda) W D(\lambda)^{-1},\qquad S_0^*Y=E .
 \tag{10}
$$
In fact the constraint fixes the signal part. Projecting $YD=S_0 W$ onto the complement gives precisely the required coupled column equation, including the signs in $R_0$. Conversely the projected equation forces $YD$ to lie in the signal space. The map $W\mapsto S_0^*(S_0 W D^{-1})$ with pointwise multiplication inside the parentheses is positive definite on the four-dimensional complex matrix space. Its quadratic form is at least $\|W\|_{\rm HS}^2/\sup_\lambda\|D(\lambda)\|$ by isometry of $S_0$. This justifies the linear solve.

Set $A_1=a+n$, $A_2=a-1+m$ and
$$
 \delta=\sqrt{(A_1+A_2)^2-4|z_0|^2},\quad
 p=\frac{\delta-A_1+A_2}{2\eta},\quad
 q=\frac{\delta+A_1-A_2}{2\eta}.
$$
The determinant is $\eta^2(\lambda+p)(q-\lambda)$. Positivity on $[0,1]$ and the negative leading coefficient imply $p>0,q>1$. Put $T_L=\operatorname{adj}D(-p)/(\eta\delta)$ and $T_R=\operatorname{adj}D(q)/(\eta\delta)$. Then
$$
 D^{-1}=d_L T_L+d_R T_R,\qquad d_L=(\lambda+p)^{-1},\quad d_R=(q-\lambda)^{-1}.
$$
With $H_i=S_0^*d_i S_0$ and $H_{ij}=S_0^*d_i d_j S_0$, solve $\sum_i H_i W T_i=E$. Equation (9) supplies the matrices using $H_{LR}=(H_L+H_R)/(p+q)$. Then
$$
 G=Y^*Y=\sum_{i,j}(W T_i)^*H_{ij} W T_j,\qquad M=G-I.
$$
For $Y^*AY$ replace $H_{LL},H_{RR},H_{LR}$ by $H_L-pH_{LL},qH_{RR}-H_R,H_R-pH_{LR}$ respectively. For the retained test at $N_0=0$ keep only one optimized column. The other stays at its original signal vector. Use $S_0^* A Y=(I-pH_L)WT_L+(qH_R-I)WT_R$ for the mixed element. All formulas use bounded multiplication operators on the full spectral interval.

## G7 — NUMERICAL. Reproducible bounds

[The certificate](checks/certificate.py) uses no floating point. Real endpoints are integer multiples of $10^{-105}$. Products, reciprocals of positive intervals, integer quotients and integer square roots round outwards. Complex numbers are enclosed in rectangles. The code checks positive pivots and uses full complex interval division. For Machin's identity, 85 alternating terms at $1/5$ and $1/239$ have next terms below one unit. For logarithms, scale by a power of two, apply $2\operatorname{atanh} z$ with $z=(x-1)/(x+1)$ and check $|z|<1/2$. The tail after powers through 373 is at most $2(1/2)^{375}/[375(1-1/4)]<10^{-105}$. This also computes $\log 2$.

The search uses 25 midpoint steps from $a=11/10,N_0=0$ rounded to $10^{-19}$, with the next a given by the trial score F and next matrix by (5). No convergence hypothesis enters the proof. Take the following exact decimals from the [output](experiments/certificate.txt) as independent trial parameters for (10).

| Case | a | n | m | Real part of $z_0$ | Imaginary part |
|---|---:|---:|---:|---:|---:|
| Free | 1.1159803384326351418 | 0.2507723971306807285 | 0.0428920904025266083 | −0.0534703497362226624 | −0.0106206059459595701 |
| Retain e | 1.0904155444972205084 | 0 | 0 | 0 | 0 |

For the retained search keep $N_0=0$, update only a using the larger of the two single-column trial scores. Evaluate the optimized threshold objective of each branch at a, namely $(1+\|x_a\|^2)(F_i-a)$ for the corresponding column $x_a$. Adding its positive part to a bounds that branch's optimum from above by the slope estimate. The maximum of the two feasible scores bounds from below. Separately the h-only threshold at 1.07 is below $-0.02569$ while the k-only score exceeds 1.09. Thus the latter wins for the chosen orientation. Its feasible gate prescription replaces the first column of Y by e. Conjugation covers the other retained sign.

For the free trial the determinant of $N_0$ is positive. G5 uses $\mu>0.07992$, with residual norm $<7.36\cdot10^{-14}$. Thus the score shortfall in normalized units is below $6.8\cdot10^{-26}$. The raw signal factor $d$ lies between 0.3779954864742815199 and 0.3779954864742815200, inside the independent [earlier bounds](../phase-003-fermionic-readout/experiments/enclosure.txt).

| Global quantity | Lower endpoint | Upper endpoint |
|---|---:|---:|
| $V_{\rm keep}$ | 0.3297377233610763468 | 0.3297377233610763469 |
| $V_2$ | 0.3374684247372617998 | 0.3374684247372617999 |
| Retained success | 0.6648688616805381734 | 0.6648688616805381735 |
| Free success | 0.6687342123686308999 | 0.6687342123686309000 |
| Success increment | 0.0038653506880927265 | 0.0038653506880927266 |

These are enclosures in a mathematical model, with no experimental precision implied.

**Corollary G8 — PROVED using the interval inequalities.** In the $t-j$ orientation the maximizing graph is unique. For any exact maximizer $X_*$ of that branch and trial X, $\Phi_f(X_*)\ge0$. The G5 inequality forces
$$
 \|X_*-X\|_{\rm HS}\le r=2\|E_{\rm res}\|_{\rm HS}/\mu<1.8410\cdot10^{-12}
$$
where $E_{\rm res}$ denotes G5's residual. Therefore every entry of $M_*-M$ and the change in $|w|$ are bounded in modulus by $(2\sqrt{\mathrm{tr}M}+r)r$. The code inflates the three real inputs $H,K,|w|$ by this bound, uses the interval for $f_*$ and obtains $\mu_*>0.07992$. At that stationary point the linear term vanishes. G5 now excludes every different graph with equal score. Conjugation gives uniqueness for $u+j$. The planes are distinct because simultaneous equality of both branches above one would require $t+u>2$. The gates are unique on each plane up to individual phases and permutation since all word differences at the maximum have strict signs with opposite signs in the one-particle sector. Indeed $F=t-j>1$ implies $j=t-F<0$ and $j-t+u=u-F<0$. For the remaining word, $u>0$ and $j\ge-\eta u>-u$ at $\eta=4/5$, giving $-u-j<0$. Mixing these two one-particle eigenvectors strictly contracts variation. One can compute the exact maximizing graph to any desired norm tolerance by refining G4 at the root. Equivalently enumerate rational trial parameters with tighter moment bounds until G5 gives the requested radius. Density, continuity of the resolvent at (6) and strict positivity of $\mu_*$ guarantee termination.

**Proof clarification, 2026-12-12.** The first version compressed the strict-sign argument into an assertion that a zero would force the score to t, u or a nonpositive value. For 01 the correct exclusion uses the efficiency bound explicitly, as shown above. The interval computation, conclusion and reference paper are unchanged.

## Count law and independent tests

To implement the prescription directly, use the coefficient vectors in the raw frame Y
$$
 (1,-t\bar w/[1+t(1+K)])^T,\qquad
 (-uw/[1+u(1+H)],1)^T .
$$
They solve the generalized eigenproblem for $\operatorname{diag}(1,-1)$ against G, with eigenvalues $t,-u$. Normalize each in G. In the frame before normalization add $\xi_\pm\xi_\pm^*$ to $Y^*AY$, with $\xi_\pm=E^*(r_1\pm i t_1,\pm i r_3)^T/\sqrt2$ from the paper. Transform to the gates and multiply by $\eta$. The code checks positivity and contraction before loss, Gram orthogonality, probabilities, sign pattern, sum and equality of the 10 difference with the trial score. [Predictions](ELECTRONIC-TEST.md) use the exact feasible decimals above.

**NUMERICAL G9.** An [independent program](checks/independent.py) uses sinc profiles, midpoint Fourier sums in x and a trapezoidal s grid, inverting each two-by-two matrix directly, then solving by modified Gram–Schmidt and rotating by the actual covariance difference. No Taylor moments, pole formulas, graph objective or residual are used for its decision. Both meshes reproduce all entries and scores at the specified tolerance. They share the spectral identity, input parameters and target comparison. The [finite tests](experiments/independent.txt) include 80 complex noncommuting five-mode examples, 960 rotations, label reversal, the flat control and a discrete passive transfer. They do not replace the continuum estimates or constitute external review.
