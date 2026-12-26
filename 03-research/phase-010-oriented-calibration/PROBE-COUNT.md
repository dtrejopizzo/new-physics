# From complete occupation patterns to a minimum probe count

## Record check

Read [the design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [ID14–ID20](../phase-009-information-disturbance/SECTORS.md), [the earlier obstruction](../phase-009-information-disturbance/THIRD-COUNTER.md) and the [source screen](bibliography/). The additional polarized preparations satisfy the triggers in 009-13 and 009-16. The scalar weights below are computed from the retained patterns. No control on the register is added. Distinguish an oriented test at the source from the unobserved unitary inside a candidate receiver.

## OC1 · PROVED · A polynomial identity across preparations

Let m be a positive integer and $L=2^m$. Write j for a bit string, $z^j=\prod_i z_i^{j_i}$ for formal commuting variables, and $E_j=w_jI+d_j\cdot\sigma$ for the qubit effect. Thus $p_j(r)=w_j+d_j^Tr$, $\sum w_j=1$, $\sum d_j=0$ and $\|d_j\|\le w_j$. Use the full signal code, a fixed independent gauge-invariant quasifree background and a passive fermionic network as in ID14. The measured outputs are m orthogonal occupations, retaining every pattern. The base probability polynomials are
$$
 A=\sum_j p_j^0 z^j,\quad W=\sum_j w_j z^j,\quad C=\sum_j p_j^2 z^j,
 \qquad D=\sum_j d_j z^j .
$$
Here superscripts 0 and 2 count added electrons on the input rails. W is the fixed-one maximally mixed law. Its preparation is an incoherent equal mixture of two orthogonal one-particle states with the choice discarded. In particular W is not the polynomial obtained by occupying each rail independently with probability one half. The latter would be $(A+2W+C)/4$.

For a gauge-invariant quasifree output of covariance M the probability generating polynomial is $\det(I+M(Z-I))$, $Z=\operatorname{diag}(z_i)$. Indeed expand $\prod_i[1+(z_i-1)n_i]$ in the commuting projections $n_i$. Each expectation on a subset is the corresponding principal minor by the quasifree rule. Summing all such minors gives the determinant by multilinearity. **CITED OC1a.** The determinantal formula is classical, see [Borcea, Brändén and Liggett, preprint v2, proof of Proposition 3.5, p. 18](../../00-references/counting-polynomials/0707.2340v2.pdf) and [Klich, preprint v1, pp. 3–4](../../00-references/counting-polynomials/cond-mat-0209642v1.pdf). The known parity-block antecedent for each pattern is given in [the previous priority screen](../phase-009-information-disturbance/bibliography/SECTOR-PRIORITY.md).

**Theorem.** In the real polynomial ring,
$$
 \boxed{D^TD=W^2-AC.} \tag{1}
$$
The transpose here is algebraic, with no conjugation of variables. For real $0\le z_i\le1$, independently attenuate output i into a vacuum port with transmission probability $1-z_i$. Given the original pattern j the probability of no transmitted counts is $z^j$. This follows by expanding the passive beam splitter on each occupation. The no-count effect on the incident register is the tensor product of the diagonal effects with entries $1,z_i$, so initial off-diagonal coherences do not change the assertion. Hence the no-count effect on the code is $WI+D\cdot\sigma$. The two sector probabilities are A and C. ID14 applies to this single full word of the enlarged passive network. Taking its determinant proves (1) on a real box, hence identically. This argument gives all mixed coefficients, whereas ID14 at individual words gives only the coefficients of $z^{2j}$. Arbitrary unions of words fail the determinant identity. Product weights preserve it. No actual attenuation, additional calibration shot or postselection is used to calculate (1).

## OC2 · PROVED · Two additional directions suffice

Take two nonparallel known input Bloch vectors $r_1,r_2$ of length at most one. Choose an orthonormal coordinate system whose first two axes span them. From the two probe polynomials subtract W and invert the two-by-two matrix of their in-plane coordinates to get the first two components X and Y of D. The last component H satisfies
$$
 H^2=W^2-AC-X^2-Y^2. \tag{2}
$$
If the right side vanishes then H vanishes. Otherwise it has a real multiaffine square root by the model, unique up to **one global sign** since the polynomial ring is an integral domain. This handles arbitrary patterns of zero gradients or zero masses. The Gram $\mathcal G=(d_j^T d_k)_{jk}$ is unchanged by that sign. For a word with $w_j=0$ the whole effect is zero. On the remaining words form the matrix with entries $\mathcal G_{jk}/\sqrt{w_jw_k}$. Its nonzero eigenvalues are those of
$$
 F=\sum_{j:w_j>0}\frac{d_jd_j^T}{w_j},
$$
by factoring it as the product of a rectangular whitened response matrix and its transpose. Pad the latter spectrum to three axes with zeros. This recovers $\lambda_{\min}(F)$, including all singular cases. It also recovers all decision scores in the probe plane and the full classical channel up to an orthogonal choice of frame. An oriented off-plane score need not be fixed.

**Construction.** Coefficients of $z^{2j}$ in (2) are $h_j^2$, where H has coefficients $h_j$. Choose any nonzero pivot b and flip its occupied bits in all labels. On polynomials this substitutes $1/z_i$ on the flipped variables and multiplies by their product, squared for the right side. The constant coefficient of the relabeled H can now be chosen positive. For a nonempty set S of variables, its square-free coefficient in $H^2$ equals
$$
 2h_\varnothing h_S+
 \sum_{\varnothing\ne B\subsetneq S}h_Bh_{S\setminus B}.
$$
This gives all $h_S$ by increasing cardinality. Reverse the flips and verify every coefficient and positivity. Failure rejects exact admissibility, while passing these necessary identities alone need not imply a passive realization. Exact inversion and stability with inaccurate coefficients are separate issues.

## OC3 · PROVED · Matching deterministic lower bound

Use one fixed receiver per experiment. A deterministic calibration policy may inspect the three unpolarized laws before choosing its first oriented input. Compare the two eight-mode receivers of [ID21](../phase-009-information-disturbance/THIRD-COUNTER.md), with the same two signal ports, three filled and three empty auxiliaries and three counted outputs. Besides their identical three calibration laws, their gradient tables have identical x columns on every word. Their weakest eigenvalues lie on opposite sides of 0.00084518. The first chosen vector is identical under both laws. Rotate both signal embeddings by the same passive two-rail unitary mapping that vector onto the x axis, with its original length, or do nothing for zero. The three invariant laws are unchanged by this operation. The calibrated probe now has exactly equal probabilities as well. The Gram and the two unequal least eigenvalues are invariant under that common input rotation. The added orientation is a choice of networks in the comparison class. It neither changes between probes nor costs the two devices different hardware resources.

For $m>3$ append independent unbiased counters exactly as in ID21. All scalar laws and the additional calibrated law acquire equal independent factors. The extra weights cancel upon summing F. This establishes the matching lower bound for every $m\ge3$ in the worst case, including an adaptively chosen first input. The [higher-contrast construction](SEPARATION.md) is an independent, quantitatively stronger check. For $m=2$ the base laws already give the full Gram by ID15, since two marginal lengths and completeness resolve the angles. For $m=1$ the two gradients are opposite and their lengths are known. The least eigenvalue is always zero there.

## OC4 · PROVED · A physical eigenspace costs more

The reflection ambiguity in OC2 is an actual receiver ambiguity. In a finite passive realization complex conjugate the passive unitary and background in an occupation basis where the two tested input directions lie in the real Bloch plane. Number measurements are real and conjugation preserves normalized probabilities. A unitary change of input basis then transports this reflection to any desired plane. Equivalently use pure filled and empty auxiliary ports realizing the same covariance compression. All reflected networks remain admissible, with the same abstract mode counts. Realizing a *known* calibrated device or a specified phase convention can break this symmetry.

Three independent oriented inputs give every $d_j$ directly by linear inversion with the known W. They suffice for the actual weakest eigenspace in a specified source frame. Two probes cannot guarantee it, even adaptively. Take one signal projector measured perfectly and all additional bits independent of the signal. Then $F=uu^T$ for an unknown unit u and the least eigenspace is $u^\perp$. After the first nonzero query, choose its normalized response to be $1/2$. All compatible u form a circle about that axis. The second input, determined by this answer, spans at most a plane together with the first. Choose a member of the circle outside that plane and reflect it across the plane, extending a line to a plane if needed. These u have the same two projections and are not antipodes because the first projection is nonzero. The kernel planes differ. If the first input has zero length only one query remains, which leaves the same ambiguity. The class uses identical port counts for both networks.

Even a **simple** weakest eigenvalue cannot generally be oriented with two probes when $m\ge2$. With two empty-background capture modes use the real transfer rows $(1/2,0)$ and $(1/2,1/2)$. The operator $I-TT^*$ is positive by its principal minors, allowing completion with vacuum ports. Only 10, 01 and 00 occur. The two click gradients are independent in the real Bloch plane, so the weakest line is the normal. Rotate the source frame so the first queried axis makes a strictly oblique angle with this line. Rotations about the query leave the whole first law and the base laws fixed. Choose a rotation for which the line is outside the plane of the two queries. Reflection through it changes the line because of the nonzero first projection. Append independent bits if needed. This construction also works for any class member with a simple least eigenvalue in the unrestricted passive family, including full-rank examples. Degenerate eigenvalues demand an eigenspace, not a chosen vector.

| Guaranteed output after the three base laws | One counted mode | Two counted modes | At least three |
|---|---:|---:|---:|
| Least central eigenvalue or full gradient Gram | 0 | 0 | 2 |
| Actual least eigenspace in the source coordinates | 3 | 3 | 3 |
| Probability law for a single specified nonzero input direction | 1 | 1 | 1 |

For the last row measure that probe. Zero additional inputs fail already for a perfect signal projector on an unknown axis aligned with or perpendicular to the query. The same one probe also determines its antipode by subtracting from $2W$. The last row concerns directional probabilities and therefore includes the fixed sign decision of the electron comparison. General decision optimality for varying settings is outside the table.

## Scope

Counts refer to distinct oriented sources beyond three given number-sector laws. One law uses repetitions, one input per trial with fixed apparatus, plus a shared reference. Nothing in this count certifies sample efficiency. A full register of m counters has $2^m$ probabilities. Missing words, hidden shot-to-shot mixtures, interacting output backgrounds or a change of receiver can destroy (1). See [the random design](RANDOM-AXIS.md) and [stability](STABILITY.md) for different guarantees.
