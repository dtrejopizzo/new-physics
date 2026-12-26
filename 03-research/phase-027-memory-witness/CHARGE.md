# Exact message recovery with a finite charged reference

## Record check

12 December 2026. Read [design](DESIGN.md), previous routes 023–026, the [charged receiver](../phase-025-coherent-record/CHARGED.md), [shared standard](../phase-026-shared-standard/PREPARATION.md), [context](../../01-context/RESEARCH-BRIEF.md) and [unrestricted benchmark](CUT.md). Searched records and literature for charge, reference, phase discrimination, geometrically uniform codes, robustness of coherence, correlation matrices, mixed reference, superselection and spin. [Piani et al., Theorem 1, (14), (15), (18)](../../00-references/memory-witness/1601.03782v2.pdf) give the robustness dual. [Napoli et al., (11)](../../00-references/memory-witness/1601.03781v2.pdf) relate coherence to phase discrimination. See also [the optical and communication precedents](bibliography/). This is a different hypothesis class from YD2. It prices readout for a stipulated preparation, without the autonomous generation requirement of 026.

## Fixed populations and resources

Take N equiprobable labels x from 0 through $N-1$. The carrier lives in a direct sum of charge spaces $H_j$ of finite dimensions $d_j$ at distinct nonnegative integer charges j. The charge unit could be an orbital excitation with gap $\hbar\omega$ at fixed electric charge. Treat spin as degenerate in this example. The generator on a countable direct sum has domain $\sum j^2\|\psi_j\|^2<\infty$. Use only its spectral projections. The active preparation probabilities are **fixed** at $\mathrm{tr}(\Pi_j\rho_x)=p_j>0$ for every x and each allowed shared seed, with $\sum p_j=1$. Zero-mass spaces may be removed. For finite mean excitation require $\sum jp_j<\infty$. Preparation may use arbitrary coherence with these populations. Choose the measurement after choosing the code.

Supply an independent, phase-aligned reference R on one state at each charge from 0 to D. Its density matrix may be mixed. No preparation label, purification or extra phase reference is available. The N receiver effects commute with total charge, equivalently are block diagonal in the sums $s=j+n$. Fresh symmetric ancillary resources and arbitrary charge-invariant classical feedback are included through these effects. The model is an upper limit on control with a finite supply of readout coherence. It does not price the preparation drive, the gates to realize an arbitrary effect, or a reference already correlated with the sender.

## YQ1 · PROVED · A sharp block formula

For each s keep the indices $J_s=\{j:0\le s-j\le D\}$ among the active charges. Put $b_j=\sqrt{p_jd_j}$, $A_s=(b_j R_{s-j,s-k}b_k)_{j,k\in J_s}$ and define
$$
 h(A)=\max\{\mathrm{tr}(AZ): Z\succeq0,\ Z_{jj}=1\}.
$$
The success of **every** admissible encoding and readout obeys
$$
 S\le \frac1N\sum_s h(A_s).
$$
It is the optimum whenever
$$
 \sum_{j\in J_s}d_j\le N\quad\text{for every }s.                 \tag{1}
$$
The total dimension can be infinite. If a finite trial discards a set of total charges, the uncounted success is bounded by the sum of their probabilities $\sum_{s\ {\rm discarded},j}p_j R_{s-j,s-j}$. No unmeasured sector is postselected in the theorem. Without (1) the untruncated upper sum may diverge. A finite version always takes the smaller of each sector bound and its actual total probability before summation.

**Proof of upper bound.** Identify the s block with the direct sum of $H_j$ in that window. Let $E_{x,s}$ denote the compressed decision effect. For each j and x form the Hilbert–Schmidt vector
$$
 B_{x,j}=E_{x,s}^{1/2}\iota_j\Pi_j\sqrt{\rho_x},
$$
where $\iota_j$ places the j component in this block. With inner products linear in the second argument the matrix $G_{jk}=\sum_x\mathrm{tr}(B_{x,j}^\dagger B_{x,k})$ is positive. The unaveraged correct mass in this sector is $\sum_{jk}R_{s-j,s-k}G_{kj}$ by expanding the input tensor product. The j diagonal of G is at most $p_jd_j$, since the j compression of each state is bounded by $p_j I$ and $\sum_x E_{x,s}=I$. Scaling by $1/b_j$ on both sides gives a positive matrix with diagonal at most one. Adding nonnegative diagonal slack to reach one cannot decrease the objective. This proves the bound. Equality requires saturation of each diagonal carrying positive reference population and a maximizing correlation matrix after completion, in each occupied sector. These conditions also suffice.

**Common attaining code.** Give each basis vector in $H_j$ a distinct Fourier row number $m_{j,a}$ modulo N within every window. Proceed by increasing j, avoiding the rows used at charges in $[j-D,j-1]$. Condition (1) at $s=j$ guarantees enough unused rows. Write
$$
 f_{x,j}=\sum_{a=1}^{d_j} e^{2\pi i x m_{j,a}/N}|j,a\rangle,\quad
 |\psi_x\rangle=\bigoplus_j\sqrt{p_j/d_j}\, f_{x,j}.
$$
For a maximizer $Z_s$ let the jk part of the x effect be
$$
 (E_{x,s})_{jk}=N^{-1}(Z_s)_{jk}|f_{x,j}\rangle\langle f_{x,k}|.
$$
Each effect is positive by congruence. Equal row numbers within a window occur only on the same coordinate. Summing over x gives the identity by Fourier orthogonality. Substitution yields $G_{jk}=b_j b_k(Z_s)_{jk}$ and attains the bound in all sectors at once. Normalized inputs and bounded direct sums give well-defined probabilities even for countably many charges. If (1) fails the formula can exceed one, for example with a single charge of dimension greater than N. We make no equality assertion then.

**Interpretation.** For nonzero $A_s$ divide it by its trace. By the coherence dual in the record check, $h(A_s)$ is its trace times one plus its robustness of coherence, with parentheses around the latter sum. Indeed put $Z=I-W$ in the witness dual with diagonal W zero. This identifies the prior mathematical functional. The proof above addresses the further optimization over possible encodings with prescribed sector weights and a single code working for every s.

## YQ2 · PROVED · Pure standards, charge costs and spin

For a pure standard with amplitudes $v_n$, each $A_s$ is rank at most one. The correlation matrix aligned with the amplitudes attains the entrywise absolute sum since $|Z_{jk}|\le1$. Under (1),
$$
 S_{\rm opt}=\frac1N\sum_s\left(\sum_{j\in J_s} b_j |v_{s-j}|\right)^2.
$$
For a diagonal standard the optimum reduces to $\sum_j p_jd_j/N$. Among **all** independent standards on the prescribed ladder, the maximum is the largest eigenvalue of the real symmetric matrix
$$
 K_{nm}=\frac1N\sum_{s\ge0} b_{s-n} b_{s-m},\qquad 0\le n,m\le D
$$
with zero extension of b. Mixtures cannot improve the best pure standard by linearity for fixed code and effects. Replacing the top vector by its absolute entries cannot lower its Rayleigh quotient. A pure standard is optimal precisely when its vector of magnitudes is in the top eigenspace. A mixture can tie only when its components can all attain the maximum for a common strategy, which also suffices. Convergence follows from $d_j\le N$ and Cauchy–Schwarz.

In particular take $N=3$, spin dimension two at charge zero and one additional state at charge one, with prescribed weight p on that state. For **any** R,
$$
 S_{\rm fixed}=\frac{2-p+2\sqrt{2p(1-p)}\,C_R}{3},
 \qquad C_R=\sum_{n=1}^D |R_{n,n-1}|.
$$
Each window contains at most two charges, so each off-diagonal phase can be aligned independently. At endpoints the cross term vanishes. Positivity gives $C_R\le\sum_n\sqrt{R_{nn}R_{n-1,n-1}}$. With normalized square-root populations the latter is the Rayleigh quotient of the path matrix with adjacent entries $1/2$. Its D+1 eigenvectors have entries $\sin((n+1)k\pi/(D+2))$ for $1\le k\le D+1$ by the sine addition formula and zero boundary values. The distinct eigenvalues are the corresponding cosines. Equality at the maximum $\cos(\pi/(D+2))$ requires the normalized positive first sine profile and saturation of each adjacent modulus. This is achieved by a pure reference, and proportionality of adjacent Gram vectors forces purity for nontrivial D. In the large ladder limit the deficit in the **maximum** of $C_R$ is at most $\pi^2/[2(D+2)^2]$. With fixed p the coherent limit agrees with the Fourier code of YD2 at exact leakage p.

For $p=0.1$, no coherence gives $0.63333\ldots$, an optimal two-state standard gives $0.77475\ldots$, and the coherent limit gives $0.91617\ldots$. A balanced two-state standard spends half a quantum in mean and one in maximum. [Unequal leakage](ASYMMETRY.md) invalidates applying this fixed-p ceiling to a mean calibration. A fresh independent reference cannot itself carry the secret message.

## YQ3 · PROVED · Equal moduli do not fix the price

**Extension after inspection, 12 December 2026.** The two-charge result suggests a tempting generalization using just the moduli of all matrix elements. Test it on three charges. Use $N=3$, $d_j=1$ and $p_j=1/3$ at $j=0,1,2$. Choose two standards on $0,1,2$ with diagonal $1/3$ and all off-diagonal entries respectively $+1/6$ and $-1/6$. The spectra are $(2/3,1/6,1/6)$ and $(0,1/2,1/2)$. Both are physical with the same excitation law and all the same coherence magnitudes. The product of three entries around the triangle has opposite signs and is invariant under diagonal rephasings. The negative standard itself and both central coherence values have direct precedents in Piani et al., (49) and (53). See [WP2](bibliography/PRIORITY.md).

For either sign the two two-charge sectors attain the same absolute-entry bound. In the central three-charge sector the positive choice aligns all three pairs with Z all ones. The negative choice needs the minimum of $\sum_{j<k}\mathrm{Re}\,Z_{jk}$, namely $-3/2$, from $\mathbf{1}^\dagger Z\mathbf{1}\ge0$. A trine Gram matrix with off-diagonal $-1/2$ attains it. The common diagonal contribution to total success is $1/3$. Each pair in each sector adds $1/27$ when fully aligned. There are five such occurrences. The minus case loses half the three central terms. The two exact optima are
$$
 S_+=14/27,\qquad S_-=25/54,\qquad S_+-S_-=1/18 .
$$
This rejects a prediction from the charge distribution and pairwise visibility magnitudes alone for these calibrated channels. It does not require an intrinsic third level in an electron. All three signal charges could be ordinary orbitals.
