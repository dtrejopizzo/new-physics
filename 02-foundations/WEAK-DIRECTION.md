# Two optimal displacement analyzers can miss a lost mode

## Record check

13 December 2026. [Design and adaptive choices](../03-research/phase-039-training-cost/DESIGN.md#physical-analyzers-at-finite-capture), [priority screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-398](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-396 with a different statistic. Use the [GDT4 pulse and GDT6 signed preparations](CROSS-TANGENTS.md), [GMR1–4](RECOVERY.md) and [GNR3](THIRD-ANALYZER.md). Preserve both original analyzer settings. New inputs are priced separately.

**Decision.** Does matching the two *aggregate* sensitivities of the .998 scalar capture example certify recovery of the transmitted five-dimensional code? If it fails, can the same physical analyzers certify entanglement fidelity above .95 with additional known inputs? The output may carry any finite internal record. For scoring we decode to the five specified ports of each setting. No extra memory correlated with the input may bypass the common channel. All channel statements are conditional on transmission through the original pole. Incident procedures below count every launch. Scalar capture is the comparison model's response, not an independently imposed second erasure on every rival.

## GNS1 · PROVED · What deleting a tangent costs

Work in the common real gauge of GDT4. Let R and S be the respective sums of the first and last pairs of dephased unit tangent projectors. For $(a,b)=(10,1),(1,10)$ put
$$
 D=aR-bS,\quad P=1_{(0,\infty)}(D),\quad
 B=aR+bS+|D|=2PD+2bS,\qquad X_*=\mathrm{tr}(B)/2.
$$
Use any real orthonormal analyzer in the optimal full frame with uniform base amplitudes $1/\sqrt5$. Fix its ideal GMR1 scores. Here real refers to the frame with tangent space $P\mathbb R^4+i(I-P)\mathbb R^4$. Each signed direction has mean score zero over uniform words by orthogonality to the base, and score magnitude at most two. On ideal inputs the quadratic term equals $X_*$ and the linear term equals $2X_*$. If capture succeeds with probability q followed by ideal measurement and otherwise returns a uniform label, the score is $(2q-1)X_*$. The same holds if failure is replaced by the base state.

Let w be a real unit tangent in the common dephased gauge, and put $L=I-|w\rangle\langle w|$. Use the two Kraus maps $L,|\psi\rangle\langle w|$, where $\psi$ is the original base. Discard the Kraus label. The range is contained in the same four-dimensional space on every trial. The base is unchanged, and the tangent cross terms relative to the base are multiplied by L on the tangent side. The fixed score loss is exactly
$$
 \ell(w)=\langle w,Bw\rangle.
$$
Indeed each original real amplitude direction x contributes $2a\langle w,x\rangle\langle w,Px\rangle$ by summing the real analyzer rows. For a phase direction $iy$ it contributes $2b\langle w,y\rangle\langle w,(I-P)y\rangle$. Summing gives $2w^t(PRa+(I-P)Sb)w$. No assumption that L and P commute is needed.

**Recovery ceiling.** Entanglement fidelity means the probability of passing a maximally entangled input and reference test after arbitrary recovery. For recovery Kraus maps $T_j$ on the surviving space put $x=\sum_j|\langle w,T_j\psi\rangle|^2\le1$. Its fidelity times 25 is
$$
 \sum_j|\mathrm{tr}(T_j L)|^2+x\le (3+\sqrt{1-x})^2+x\le16.
$$
In the first term sum the four vectors of diagonal amplitudes over the surviving basis starting with $\psi$. Their norms are at most $\sqrt{1-x},1,1,1$ by trace preservation. Identity embedding attains 16 before any further attenuation. Subsequent processing cannot increase the optimum. Thus recovery fidelity is at most .64 even though all five ports remain accessible to the decoder.

## GNS2 · NUMERICAL · Simultaneous mimicry at the physical pulse

Take raw coordinates in the unnormalized, dephased GDT4 basis with Gram A, as used in [recovery.py](recovery.py). Define
$$
 x=(-2.712907,1.884942,-161.831840,223.613169)^t,\quad
 y=(-1.173037,.517494,13.246531,-3.941949)^t,\quad z=x+y/5.
$$
Use unit normalization in A. The [rational check](weak.py) gives these open enclosures.

| Direction before normalization | First score loss | Second score loss |
|---|---|---|
| x | .003 to .004 | .024 to .025 |
| z | .042 to .044 | .019 to .020 |

In the nonorthogonal basis D has matrix $\mathrm{diag}(a/A_{11},a/A_{22},-b/A_{33},-b/A_{44})A$. The spectral projector error below $10^{-6}$ in the physical metric from GMR4 contributes at most $2(22)10^{-6}$ to either normalized price. The denominator along the segment from x to z exceeds .998 by the checked norm and cross term. Endpoint squared norms are below 1.041 (the upper bound for x also follows from the direct norm check). Each positive quadratic numerator is convex, so each normalized price is below .046 throughout. Both ideal scores are between 20 and 21.

**GNS3 · PROVED given the GNS2 enclosures.** The relative losses reverse order along this segment. By continuity there is a common w with $\ell_1/X_{1*}=\ell_2/X_{2*}=r<.004$. Before disclosure, dephase the surviving base against its orthogonal complement with coherence factor
$$
 s=\frac{1-.002}{1-r/2}\in(0,1).
$$
Implement by randomizing the sign of the base with probability $(1-s)/2$. Both quadratic penalties are unchanged. Both linear terms become $s(2-r)X_*=1.996 X_*$. This four-dimensional channel reproduces both .998 aggregate predictions **exactly**, without a flag, per-setting tuning or changing either analyzer. This is an existence result, with bisection of the continuous difference giving approximate witnesses. It does not establish equality of all individual word probabilities, equality of survival monitors or feasibility under a prescribed microscopic loss mechanism.

## GNS4 · PROVED · A certificate from the same analyzers

Send the five ideal analyzer rays for each setting as equiprobable calibration inputs. Let $C$ be mean correct identification across the ten cases, on the transmitted code. The same channel must precede both choices. Neither label nor preparation instructions reach the reader. Let $c$ be the second singular value of $M_{ij}=|\langle a_i,b_j\rangle|^2$ for the two bases. Then a common recovery exists with
$$
 F_e\ge1-\frac{4(1-C)}{1-c},\qquad c<1.
$$
This is the two-basis reasoning of GMR2 and GMR6. The same transpose recovery incurs summed basis errors at most twice those of the actual readers. For each corrected Kraus matrix remove the scalar part. The sum of squared distances to the two diagonal spaces is at least $1-c$ times the squared traceless norm since their two traceless orthogonal projections have sum norm at most $1+c$ by the cross Gram matrix. Summing gives $(1-c)5(1-F_e)\le 2(10)(1-C)$. Any fixed decoding of a larger internal alphabet into the five guesses is a POVM. Perfect-basis tests and approximate correction from complementary information have precedents in the [screen](../03-research/phase-039-training-cost/bibliography/).

**Choose among equally optimal analyzers.** In each GNR3 principal plane let the first projection have real positive and negative rays p,r and the second have rays $u p+g r,-g p+u r$ with $u=\sqrt h,g=\sqrt{1-h}$. In optimal frames the negative rays receive a factor i. The overlap on the pair is therefore a symmetric matrix with diagonal u and off-diagonal $-ig$. Real sums and differences diagonalize it to $u\pm ig$. Use decreasing h order and flip both second-frame vectors in the second plane. Include the original base with overlap one. Apply the same real orthogonal five-row matrix to both frames, with rows
$$
 (1,\sqrt2\cos\theta_l,\sqrt2\sin\theta_l,\sqrt2\cos2\theta_l,\sqrt2\sin2\theta_l)/\sqrt5,\qquad \theta_l=2\pi l/5 .
$$
Order the pairs so the first entry of each has positive imaginary part before the sign flip. The uniform base amplitudes preserve GMR4 optimality.

Write $u,v=\sqrt{h_1},-\sqrt{h_2}$ and $g,j=\sqrt{1-h_1},-\sqrt{1-h_2}$. The overlap amplitude is
$$
 [1+2u\cos d+2v\cos2d+2i(g\cos t+j\cos2t)]/5
$$
for $d=\theta_l-\theta_k,t=\theta_l+\theta_k$. Its squared modulus is the sum of a circulant and a reflected circulant. On frequencies one and two the respective coefficients are
$$
 A_1=(2u+v^2+2uv)/5,\quad A_2=(2v+u^2+2uv)/5,\quad
 B_1=(j^2+2gj)/5,\quad B_2=(g^2+2gj)/5 .
$$
These follow by expanding the cosines modulo five. The reflected part changes sign between cosine and sine so $c=\max_m(|A_m|+|B_m|)$.

**GNS5 · NUMERICAL.** The GNR3 enclosures and [exact checks](weak.py) give $c<.32$. Consequently $C>.9915$ certifies fidelity above .95. At .998 scalar capture with uniform failure, $C=.9984$ gives a population guarantee above .9905. For the lost-direction rival, $F_e\le.64$ requires $C\le.9388$. This separation comes from the extra preparations. Neither the two aggregate scores nor an unconstrained change of decoder between probes and signals suffices to infer it.

## GNS6 · CONDITIONAL · Incident trial count

For each calibrated analyzer ray z send $K^{-1}z/\|K^{-1}z\|$ using GDT4's pole. Its known $p_z=1/\|K^{-1}z\|^2$ lies in $[.8,1]$. Retain all incidents including failed counts. Require a uniform guess on pole failure independent of the source label. Score
$$
 1/5+(\mathbf1_{\rm correct}-1/5)/p_z .
$$
This has expected value equal to the conditional accuracy and range length at most 1.25. Assume independent launches, fixed predeclared decoding, calibrated normalization, matched vacuum controls, stationarity and per-group incident-law total variation error at most .0001. The bias is at most .000125. Hide the preparation and interleave groups randomly with the same storage map. Reveal the requested analyzer only after storage. Any access to source-dependent side channels invalidates the comparison.

Use **50,000 attempts per ray**, ten rays total, and accept above .995. The null $F_e^{\rm opt}\le.95$ implies $C\le.9915$. Against the .998 scalar reference both margins are at least .00325 including bias. Hoeffding bounds either one-sided error by $\exp[-2(500000)(.00325)^2/1.25^2]<.0012$. The guarantee concerns the existence of correction and the idealized channel subject to the stated errors. It is not a posterior probability of a device model. The count excludes references, calibration of source and pole, and the signed displacement runs. Physical pulse access, rotation and isolation are as in [GMR7](RECOVERY.md). The ten inputs are coherent five-mode superpositions, not translations of an unknown electron.

Reproduce with `python3 -I -S -B 02-foundations/weak.py` and compare [receipt](weak.txt). No experimental run or independent priority finding.

**OPEN.** How much of this distinction survives if only the original signed probes are available and all their individual probabilities are kept?

## GNS7 · PROVED · What survives in the original signed laws

**Record check.** [Design](../03-research/phase-039-training-cost/DESIGN.md#original-signed-laws-under-a-fixed-pure-reference) following 039-401 and 039-404. This theorem changes the trust assumptions. The common channel maps the code back to itself and fixes the pure base projector. Both analyzers after the channel are calibrated ideal projections as in GNS1. No correlated reader memory or unmodeled output modes are present. A reset to the base on failure then gives the uniform law needed for comparison. Seeing uniform base statistics alone does not certify these assumptions.

Rotate Kraus indices so $K_0\psi=\psi$ and $K_j\psi=0$ for the others. This is possible since all base images must be collinear by purity. Trace preservation gives $\langle\psi,K_0 e\rangle=0$ for every tangent e. Thus $K_0=1\oplus L$ with L a complex contraction on the tangent space. The channel sends $|e\rangle\langle\psi|$ to $|Le\rangle\langle\psi|$.

For an original unit tangent $e_i$ and each setting t, let $p_{ti}^{\pm}$ be the five transmitted output probabilities on $(\psi\pm e_i)/\sqrt2$. Then
$$
 (p_{ti}^{+}-p_{ti}^{-})/2=T_t L e_i,\qquad
 (T_t x)_l=\Re\langle a_{tl},x\rangle/\sqrt5
$$
in the positive-base phase convention. The real adjoint satisfies $5T_t^*T_t=\Pi_t$, projection onto the real optimal tangent space. On amplitudes $\Pi_1+\Pi_2$ acts as $P+Q$ and on imaginary parts as $2I-P-Q$, where P,Q are GNR3's positive projectors. Both are bounded below by $.30I$ since the eigenvalues in each principal plane are $1\pm\sqrt h$ and $h<.489$. Thus the differences determine each $Le_i$ by real inversion. The four physical columns form a complex basis by GDT4, so **they determine all of L**. In particular the scalar comparison laws force $L=.998I$. The GNS3 channel has singular L and cannot match those laws. The two scalar sensitivities had thrown away this distinction.

**Sharp guarantee from the differences alone.** For any inferred contraction L, the minimum over compatible channels of optimal corrected entanglement fidelity equals
$$
 \boxed{(1+\|L\|_1)^2/25}
$$
where the norm is the sum of singular values. A polar correction extended unitarily on null spaces makes the first Kraus trace equal to $1+\|L\|_1$. Other terms contribute nonnegative squares. Conversely use $1\oplus L$ and reset the remaining tangent defect $I-L^\dagger L$ to the pure base, by Kraus maps $|\psi\rangle\langle j|\sqrt{I-L^\dagger L}$ in any tangent basis. This channel has the prescribed differences. For any recovery let x be the probability it takes the base into the tangent space. The vector of corrected first Kraus traces has norm at most $\sqrt{1-x}+\|L\|_1$ by singular-value decomposition and trace preservation. The sum of other trace squares is at most x because the defect is an effect. Adding gives at most $(1+\|L\|_1)^2$. This converse concerns the differences, with no extra constraints from the population sums. At the scalar comparison the guaranteed fidelity is .99680256.

## GNS8 · NUMERICAL · Conditioning of a directly measured trace

To avoid nonlinear estimates use $H=\Re\mathrm{tr} L$. With dual columns $d_i$ satisfying $\langle d_i,e_j\rangle=\delta_{ij}$, put $y_i=(\Pi_1+\Pi_2)^{-1}d_i$ as a real inverse. Then
$$
 H=\sum_{ti}\frac52(T_t y_i)^t(p_{ti}^+-p_{ti}^-).
$$
For incident group $(t,i,\pm)$ score the port by $\pm5(T_ty_i)_l/(2p_z)$ using the known original pole transmission as in GNS6. The word vector sums to zero, so uniform vacuum contributes zero. Each range is bounded by $\sqrt{10}\|\Pi_t y_i\|/(2\cdot.8)$ by the Euclidean norm of a difference of two coordinate vectors. The statistic sums the sixteen group means.

[Exact checks](weak.py) enclose the following strict upper bounds on the projected norms.

| Original tangent | First setting | Second setting |
|---|---:|---:|
| Energy | 4.3 | 12.5 |
| Momentum | 5.1 | 12.5 |
| Delay | 24.7 | .1 |
| Negative position shift | 25.5 | .5 |

In dephased coordinates the dual is $\sqrt{A_{ii}}A^{-1}e_i^{\rm coord}$ with the factor i restored on the last two. Solve in the physical metric with GMR4 projector approximants. The computed solution has norm below 100. Its equation residual has norm at most $2(10^{-6})100$. The inverse norm bound $1/.30$ and the final projector error together cost below .001 per entry. Hence the sum of sixteen range bounds is below 337. The large coefficients reflect the near parallelism of the original physical directions.

## GNS9 · CONDITIONAL · A comparison without added probe shapes

The null of best corrected fidelity at most .95 implies $H\le5\sqrt{.95}-1<3.874$ by GNS7. The pure-base reset benchmark has $H=3.992$. Assume independent stationary attempts and the GNS6 incident error budget relative to the specified channel, including normalization and vacuum handling. A TV allowance .0001 per group gives bias below .0337. Use the range bounds above, with 3.163 replacing $\sqrt{10}$, and allocate 500,000,000 attempts proportionally to them, rounding each count up. This uses at most 500,000,016 incident attempts. The weighted Hoeffding denominator is at most $337^2/500000000$. A cut at 3.933 leaves margins above .025, so either one-sided error is below .0041. The [receipt](weak.txt) gives the arithmetic check.

The two protocols use different resources. GNS6 tolerates an unknown reader with predeclared decoding but adds ten known input rays. GNS9 uses the earlier sixteen signed groups, with independently trusted analyzers and pure reference preservation. Neither count is a minimum. The physical uncertainty principle and its interpretation outside this code remain open.

**OPEN.** Can the original word laws certify a comparable guarantee with measured base leakage instead of an exact pure fixed point?
