# How the physical event and the encoder set a calibration cost

## Record check

13 December 2026. Read [the continuation](DESIGN.md), [context](../../01-context/), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-22, [FCB2–5](LOWER.md), [FCP1](MENU.md), [QN1](../phase-032-three-packets/NINE.md), [ALT2](../phase-035-alphabet/ASSIGNMENT.md), [JXA2](../phase-038-common-accuracy/CERTIFICATE.md) and [prior work](bibliography/). Searched for variance-optimal POVM duals, noise operators, Fisher information after quantization and ordered scalar clustering. Reopen 039-9 and 039-10 by allowing the adversarial direction to depend on the entire set of acceptable event rules. The compressed score tests revisit 039-11 and the Fourier tests replace the rotations of 039-12. Directions, mixtures, smoothing and count cutoffs below were selected after inspection. No optimality or priority assertion for those choices.

## FCS1 · PROVED · A minimax identity for a fixed event

Let M be the nominal raw measurement, V its [summand isometry](LOWER.md), S the fixed row-stochastic assignment to nine labels. A learned event rule has probabilities $d=Su$, $0\le u\le1$. D multiplies raw summands by d, $Q=M^*d=V^\dagger DV$. For an ideal event effect A, the prescribed target is $A_0=aA+(1-a)\mathrm{tr}(A)I/3$, $a=.08$. Define
$$
 \mathcal D=\{Su:0\le u\le1,\ \|Q-A_0\|\le\tau\},\quad
 X(d)=(I-VV^\dagger)DV,\quad
 \sigma_S=\min_{d\in\mathcal D}\|X(d)\|_{\rm op}.
$$
Use $\tau=e+s$ as in [FCO2](OVERLAP.md), $e=.00005$. Empty $\mathcal D$ rules out even the nominal event. Otherwise this is a compact convex optimization with a linear matrix inequality for the norm, obtained by placing $zI$ on both diagonal blocks and X and its adjoint off diagonal. The block is positive exactly when $z\ge\|X\|$, by singular value decomposition. In particular
$$
 X^\dagger X=M^*(d^2)-Q^2.
$$
This is the noise of the **conditional probabilities on the raw device**. Further independent reporting coins are excluded.

In finite dimensions the exact identity is
$$
 \sigma_S=\max_{V^\dagger Y=0,\ \|Y\|\le1,\ \rho\ {\rm state}}
 \min_{d\in\mathcal D}\Re\mathrm{tr}(\rho V^\dagger D Y).
$$
For positive $\sigma_S$, separate the compact convex image $X(\mathcal D)$ from the open operator norm ball of radius $\sigma_S$ in the space of matrices into the complement of V. Represent the separating real functional as $\Re\mathrm{tr}(Z^\dagger X)$ with trace norm one. The dual norm is the sum of singular values by taking the polar partial isometry. Thus the functional is at least $\sigma_S$ everywhere on the image. Write $Z=Y|Z|$ and $\rho=|Z|$. Then $\mathrm{tr}\rho=1$, $V^\dagger Y=0$ and the real pairing has the displayed form. Conversely every such $Y\rho$ has trace norm at most one, giving the reverse inequality. At zero choose $Y=0$.

Consequently one fixed Y works against **all** learned rules when
$$
                  2t\sigma_S>e(1+s).
$$
It may depend on the encoder committed before training. A universal version takes all raw choices $d\in[0,1]^{8626}$ instead, producing even an encoder-independent adversary. The identity optimizes the linear response to a transverse perturbation. The finite physical perturbation uses the exact normalization and drift conditions in FCO2. It does not optimize over all possible faulty detectors.

Unitary changes of packet basis and permutations of cells or messages leave this number unchanged by the noise formula. Splitting a raw cell in fixed proportions with the same row of S preserves both moments. Further processing the label via a fixed stochastic matrix shrinks the allowed set and can only increase the minimum, using infinity for the empty set. Changing the actual parent measurement need not preserve it.

## FCS2 · PROVED · A computable lower bound

Take a full-rank test state $\rho_0$ and traceless Hermitian H. They can be chosen independently of the polar state above. Put $p=M(\rho_0)$, $q=M(H)$ and $h_i=q_i/p_i$ on positive cells. Zero cells contribute zero since full rank implies the effect vanishes. Since $\sum q_i=0$ and the constants belong to the range of S,
$$
 |\mathrm{tr}(HQ)|^2\le J_S\,\mathrm{Var}_{p}(d),\qquad
 J_S=\|\mathrm{Proj}^{L^2(p)}_{\mathrm{ran}S} h\|_p^2.
$$
This is Cauchy–Schwarz applied to $d-\mathbb E_p d$. Also
$$
 \mathrm{tr}(\rho_0X^\dagger X)=\mathrm{Var}_{p}(d)-\mathrm{Var}_{\rho_0}(Q).
$$
Standard deviation in $\rho_0$ is the distance from scalars in the seminorm $\|B\sqrt{\rho_0}\|_2$ with Hilbert–Schmidt norm. It changes by at most the operator norm of a perturbation. Thus, for $J_S>0$,
$$
 \sigma_S^2\ge
 \frac{[a|\mathrm{tr}(HA)|-\tau\|H\|_1]_+^2}{J_S}
 -(a\sqrt{\mathrm{Var}_{\rho_0}(A)}+\tau)^2 . \tag{1}
$$
If $J_S=0$ a strictly positive numerator makes the feasible set empty. The bound can be vacuous. For all S use $J_S\le J_{\rm raw}=\sum q_i^2/p_i$. For a deterministic assignment the projection takes cell means in each fiber, so use the grouped sum with p and q replaced by $S^tp,S^tq$. For general S the Gram formula is
$$
 J_S=(S^t q)^t(S^t\mathrm{diag}(p)S)^+(S^t q)
$$
by orthogonal projection after multiplying by $\mathrm{diag}(\sqrt p)$. The superscript plus denotes inversion on the support.

## FCS3 · NO-GO · Using the output Fisher information in (1)

With stochastic labels the grouped Fisher sum can be strictly smaller than $J_S$. Take two raw cells with $p=(1/2,1/2)$ and $q=(1/2,-1/2)$. Flip each bit with probability $1/4$. S is invertible and $J_S=1$ while the grouped sum is $1/4$. For $u=(1,0)$, $\mathrm{Var}_p(Su)=1/16$ and $|\langle q,Su\rangle|^2=1/16$, contradicting the alleged inequality with $1/4$. In general the classical randomization adds variance to the observed score. Using it as a detector fluctuation would change the admissible perturbations. The counterexample already works with a diagonal qubit measurement.

## FCS4 · PROVED · Charging for eight deterministic bright labels

For any deterministic assignment $J_{\rm raw}-J_S$ is the minimum squared approximation error of h by functions constant on each fiber. Exclude the dedicated rejection, with zero residual there. On bright cells any assignment to at most eight words incurs at least
$$
 D_8=\min_{c_1,\ldots,c_8}\sum_i p_i\min_l(h_i-c_l)^2.
$$
With centers ordered, nearest-center assignments form intervals in sorted h, with ties assigned consistently. Each interval has optimal center its weighted mean by completing the square. Splitting cannot increase the error.

For consecutive positive masses and ordered values let $C(i,j)$ be this optimal cost on $(i,j]$. The minimum for k intervals ending at j satisfies
$$
 R_k(j)=\min_{k-1\le i<j}\{R_{k-1}(i)+C(i,j)\},\quad R_1(j)=C(0,j).
$$
For $a\le b<c\le d$,
$C(a,c)+C(b,d)\le C(a,d)+C(b,c)$. Indeed adding the left group $(a,b]$ contributes its own cost plus $mn(\mu_L-\mu_R)^2/(m+n)$, with m,n the left and right masses. Extending the right group from c to d increases or preserves both n and its mean, already at least the left mean. This proves the inequality including empty left or terminal increments by equality. The smallest minimizing split is nondecreasing in j. If it decreased, both candidate splits would be available at the earlier endpoint and this inequality would force the smaller split to tie there. Hence the program can bound the searches in the two halves by the middle optimal split. This is the weighted version of the ordered clustering method in [the bibliography](bibliography/).

## FCS5 · NUMERICAL · Inputs and directed errors

[price.py](checks/price.py) uses the synthesized [raw response](../phase-035-alphabet/checks/table.py) and the rounded [038 table response](../phase-038-common-accuracy/experiments/common.txt). See the [receipt](experiments/price.txt). Let the mixture weights on $(f,g_T,g_X)$ be $(w,(1-w)/2,(1-w)/2)$. For E and its positive momentum relabeling P use the FCP1 band mask. For the raw and eight-word spectral tests take QN1 slope seven plus $.08$ times slope five minus $.04$ times slope six. For the committed spectral test keep only slope seven. For either conjugate window in FCB5 take $H=|g_T\rangle\langle g_T|-|g_X\rangle\langle g_X|$.

* Spectral slopes are integrals over the mask of the envelope times twice the real and negative imaginary parts of the three phasors at angles $2\pi u,-32\sqrt u,-2\pi u-32\sqrt u$, each centered by its full-band overlap. Use the same 4096 midpoints as FCP1 and the same second derivative bound 20000 for each component. Thus each error is below $40000/(24\cdot2048^2)+10^{-9}$ including phasors and overlaps. The adjusted contrast exceeds .6337 and the single slope exceeds .63388. The respective trace norms are at most 2.27 and 2.02 by the trace correction in QN1, the triangle inequality for rank-one terms and $|m_X|<.004, |m_{TX}|<.001$.
* Let c be the ideal band probability on f, common to all three packet diagonals. In packet coordinates $A-cI$ has zero diagonal and its absolute off-diagonals are below .011, .011 and .32 by the three complex slope pairs divided by two. Apply the inverse Gram bound of FCB3 to each column, giving variance at most $[(1+w)(.011)^2+(1-w)(.32)^2]/.995$. For either T or X window the absolute diagonal difference exceeds .999 by FCB5 on the **original** packets. Use trace norm at most 2 and standard deviation at most .5 by centering the effect at half the identity. The two conjugate tests require separate events but share these inequalities.
* For a response row R, $p=R_0+(1-w)(R_1+R_4)/2$. The contrast q is the stated slope combination. Each response column has absolute one-norm error below $2.3\cdot10^{-9}$ by ALT2 and JXA2. The column weights have one-norm $2-w$ for p, and $b=1.12,1,2$ for the three contrasts respectively. For the true score use $L=2(1.13)/(1-w)$ on the two spectral choices and $2/(1-w)$ for the diagonal contrast. Indeed twice an absolute cross entry is at most the sum of the corresponding diagonal responses by positivity. For the adjusted spectral test the coefficients on the two small-weight packet diagonals are at most 1 and 1.12, and that on f is below .124 including trace correction. These L cover the listed w.
* For each fixed deterministic partition the grouped sum is the supremum of $\sum_i(2z_iq_i-z_i^2p_i)$ over fiber-constant $|z_i|\le L$ since the optimizing values are weighted mean scores. For the unrestricted sum use singleton fibers. Replacing p,q by the synthetic values costs at most $2.3\cdot10^{-9}[2Lb+L^2(2-w)]$ uniformly. Drop the bound L in the synthetic optimization. The synthetic raw maximum uses ratios rounded to ten decimals with squared rounding loss below $10^{-19}$ since total mass is below two. This transfer works before optimizing a partition, even at tiny probabilities.
* For the deterministic guarantee floor each synthetic bright mass at scale $10^{13}$ and round each score to the nearest multiple of $1/1024$. Flooring decreases each candidate cost. Moving scores costs at most $\sqrt2/2048$ in the square root of the optimal distortion by the triangle inequality for distance to vectors having at most eight distinct entries. On 3349 occupied bins the exact recurrence, after this correction, gives a distortion above .006907003. Subtract this from the synthetic maximum before transferring. The correction is unavailable for arbitrary stochastic S.

## FCS6 · CONDITIONAL · Necessary budgets

Use [FCO1–3](OVERLAP.md) with $c=.02$. In the table, $s,t$ are in millionths, J is an upper bound, $\sigma$ and B are lower bounds. B refers to one adjacent overlap. T or X means either request taken individually.

| Scope | Event | w | J | $\sigma$ | $10^6 s$ | $10^6 t$ | Devices | N excluded | B |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Every encoder | E or P | .88 | .162494199 | .124699715 | 80 | 200.6 | 3 | 18,200,000 | .075771 |
| Eight deterministic bright labels | E or P | .88 | .155587195 | .127393584 | 90 | 196.4 | 3 | 19,100,000 | .075677 |
| Every encoder | T or X | .01 | .951586683 | .070945407 | 140 | 353 | 2 | 5,000,000 | .100150 |
| Fixed table 038 | E or P | .97 | .076573834 | .182098137 | 100 | 137.4 | 3 | 40,000,000 | .075144 |
| Fixed table 038 | T or X | .75 | .158765819 | .195746971 | 100 | 127.8 | 3 | 46,400,000 | .075041 |

Each row passes the slope, drift and overlap tests strictly. For instance on the first row the maximum drift is .0004812. Even an adaptive learner with raw training access cannot meet the full task at 18,200,000 launches. Shorter policies could be padded, giving the general floor **18,200,001**. For the fixed table the strongest displayed floor is **46,400,001**, from a Fourier window. The deterministic family has floor **19,100,001**. These are different certified obstructions. They do not order the actual optimal costs strictly. The counts for different events cannot be added because the same probes inform multiple events.

The raw drift ball allows arbitrary linear POVMs within the radius. A specific physical fault family could be smaller. No general uncertainty law or new particle content follows. The remaining gap concerns how one set of probes and one stochastic encoder serve multiple events at once.
