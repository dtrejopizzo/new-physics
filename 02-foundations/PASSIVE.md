# What a passive memory loses

## Record check

13 December 2026. See the [design](../03-research/phase-039-training-cost/DESIGN.md#passive-memory-without-a-recorded-path), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-286](../05-meta-and-planning/ROUTES-INDEX.md) and [GMD setup and lemma](DIMENSION.md). Restrict 039-283 to a common passive transfer. Keep the two simplex scores, hidden request, independent code and all reports including loss. This comparison concerns a trusted code. No priority claim.

## GMP1 · PROVED · Passive ceiling

For $1\le k<n$ store a unit input v as
$$
 |Kv\rangle\langle Kv|\oplus(1-\|Kv\|^2)
$$
with one contraction into k initially empty modes. There is no early measurement, recorded path or accessible environment. Let S sum both scores. Vacuum may receive a different deterministic label r or s per setting by linearity. Even general POVMs need only their diagonal blocks. For first decoder M the pulled-back effect is
$K^\dagger M_l K+\delta_{lr}(I-K^\dagger K)$, and similarly for N.

Write $K\psi=xu$ with u unit, $y=\sqrt{1-x^2}$ and $T_i=Kt_i$. Then $TT^\dagger\le I-x^2uu^\dagger$. Put $A_i=\sum_l b_{li}M_l$ and define $D_i$ similarly from N. Direct substitution gives
$$
 S+2d=2x\Re\operatorname{tr}(Z^\dagger T),\quad
 Z_i=(A_i-b_{ri}I)u-i(D_i-b_{si}I)u .
$$
With $p_l=\langle u,M_lu\rangle$ write $h_M=\sum_l\|M_lu-p_lu\|^2\le1-1/k$ by GMD1. The perpendicular block from M has squared Frobenius norm $nh_M$ by the simplex identity and centering. The axial squared norm is
$n(1+\sum p_l^2-2p_r)\le n(2-h_M)$ since $\sum\|M_lu\|^2\le1$. The two axial parts are real and imaginary. The perpendicular parts obey the triangle inequality. The corresponding T norms are at most y and $\sqrt{k-1}$. Hence for $h=(h_M+h_N)/2$,
$$
 \Re\operatorname{tr}(Z^\dagger T)\le\sqrt n[2\sqrt{(k-1)h}+y\sqrt{4-2h}].
$$
For $k\ge2$ the derivative inside brackets is positive since $\sqrt{(k-1)/h}>y/\sqrt{4-2h}$ in the interior. For k one h vanishes. Set $a=2(k-1)/\sqrt k$, $b=\sqrt{2(1+1/k)}$. Thus
$$
 S\le2\sqrt n\sqrt{1-y^2}(a+by)-2d .
$$
The derivative has sign $b-ay-2by^2$, giving the unique maximizing $y=2b/(\sqrt{a^2+8b^2}+a)$.

## GMP2 · PROVED · Attainment

Choose k labels J and use the same omitted label r for both vacuum responses. Let u be uniform on J, $P=uu^\dagger$, M the coordinate projectors with zeros elsewhere and $N_l=W M_l W^\dagger$ for $W=P+i(I-P)$. Write $\mu$ for the mean row on J, $g=\mu-b_r$ as a column, $C_{li}=(b_{li}-\mu_i)/\sqrt k$ on J. The simplex products give $\|g\|^2=n(1+1/k)$, $Cg=0$ and $CC^\dagger=(n/k)(I-P)$ by subtracting the row mean. Consequently
$$
 Z=2C+(1-i)ug^t,\qquad
 T=\sqrt{k/n}C+\frac{y(1-i)}{\sqrt2\|g\|}ug^t .
$$
With $K\psi=xu$ this gives $KK^\dagger=I$ and attains both block bounds for every y. Stacking K above $\sqrt{I-K^\dagger K}$ gives an isometry extendible to a passive unitary. No implementation time follows. A cap $\|K\|^2\le q$ scales the optimal shifted score $S+2d$ by q exactly by rescaling K in the effect formula. A drive bound alone need not realize this uniform scaling.

For n five, scores for k one through four are approximately −3.527864, 0.844592, 4.160137 and 6.895547. Scores include a fixed penalty and are dimensionless. At four, perfect base capture forces $y=0$ and gives only 5.416408. Mixing a tangent into the base output makes the vacuum informative. A fifth mode permits the full 8 by identity storage.

## GMP3 · PROVED · Fixed quasifree background

Assume a single occupied code orbital v, independent gauge-invariant quasifree environment and fixed number-conserving linear network. The output covariance is $B+Kvv^\dagger K^\dagger$ with $0\le B\le I-KK^\dagger$ by the row isometry and Pauli bound. Factor $K=\sqrt{I-B}\,L$ using the support inverse, which gives $LL^\dagger\le I$. First use empty storage L, then mix with independent filled modes through the row isometry $[\sqrt{I-B},\sqrt B]$. This gives the same covariance also for source off. Wick determinants agree for every normally ordered monomial by multilinearity under the mode maps, and these span the finite output algebra. The last fixed channel therefore pulls back to allowed decoders. GMP1 still bounds S. Attainment at a prescribed B, interacting storage and correlated inputs remain outside this proof.

## GMP4 · CONDITIONAL · A smaller comparison

Apply [GMR8](RECOVERY.md) and [GMD5](DIMENSION.md) with the same calibrated pole, inaccessible loss, matched blank background, independent trials, 16 signed groups, two concealed source-off groups and total TV error at most .0001 per group including thermal and startup discrepancies. Subtract the matched source-off term for the lost arm only. The transmitted channel retains its own vacuum outcome. Against the five-mode $q=.998$ alternative scoring 7.968, choose 7.43 after theoretical inspection and before data. With bias below .00586 both margins exceed .528. The squared ranges sum to at most 202, giving either one-sided error at most
$$
 \exp[-2(3600)(.528)^2/202]<.00005 .
$$
This suffices with 64,800 attempts plus matched references and separate calibration. A crossing rejects the specified passive class. Four dimensions with classical flags can reach 7.748016, so this cut cannot reject them. No device data or change to unknown-receiver calibration costs.

[Verification](../05-meta-and-planning/verify.py) in fault_and_budget brackets $z=y^2$ by rational bisection on $[0,1/2]$ and substitutes $ay=b(1-2z)$ into the squared shifted optimum. The tail uses a positive exponential partial sum.
