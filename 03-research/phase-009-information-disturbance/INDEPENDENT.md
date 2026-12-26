# Direct time-domain check of the four-word laws

12 December 2026. This receiver uses two counters with four possible joint words. Read [the opening protocol](DESIGN.md) first.

## Record check

Read [the register](../../05-meta-and-planning/ROUTES-INDEX.md), [active decision](../../05-meta-and-planning/02-STATUS.md), [goal](../../05-meta-and-planning/05-GOAL.md), [opening literature screen](bibliography/), [phase 005 time calculation](../phase-005-detector-response/INDEPENDENT.md) and [phase 007 mixed-state law](../phase-007-finite-reference/INSTRUMENT.md). Searched the project and [brief](../../01-context/RESEARCH-BRIEF.md) for information from coincidences, tomography, antipodes, disturbance, fidelity, the C pair and the 160-sine controls. Route 005-6 already checked the binary subproblem. Here the input promise includes every density matrix on the two full-line rails. The blank counter state and electronic background are calibrated separately. No priority claim is attached to these controls.

## Protocol before the first run

Use the C pair of [phase 005](../phase-005-detector-response/PULSES.md) unchanged. Copy its two 160-term integer lists and the reviewed sample and principal-value routines from [the local code](../phase-005-detector-response/checks/independent5.py). No other gates in this first test. Work in deterministic standard-library Python binary64, unit aperture, carrier $21/20$ in cycles per aperture above the edge and transmission $\eta=4/5$. Repeat at Gauss–Legendre orders 320 and 384. Synthesize both normalized aperture gates and derivatives from the time samples. Check their Gram matrix, the derivative price, the constant/linear sea orientation and the full gate projections of rails $A_1,A_3$ without normalizing after restriction.

Compute all four unconditional words on the six Pauli antipodes and the mixed centre. Check the latter by averaging pure-state laws along each axis. Compare with explicit effect matrices, check positivity, the independent sea-free control, known sign decisions, rank and conditioning. Use the word order $11,10,01,00$ and $\rho_{01}=(r_x-ir_y)/2$. Report the central Fisher matrix and its spectrum, the signed derivative determinant and a separate compressed-coherence expression, the optimal equal-prior y decision and the maximum entanglement fidelity for unrestricted qubit instruments with these effects. Do not assign this fidelity to a destructive implementation. Test $10^{-8}$ absolute agreement on well-conditioned entries, $2\times10^{-6}$ on B, and $10^{-11}$ on gate Gram, normalization and principal-value sign. No rank conclusion may rest on a rounded near-zero eigenvalue or an unstable inverse. Record any failure or change after inspection.

## Added checks after inspecting C

The first run at both orders passed. The observed filled-sea spectrum was separated from zero and no change of gates was necessary. The structurally zero empty-sea eigenvalue printed as a squared roundoff residual of order $10^{-33}$. The empty-sea fidelity estimates on the two grids differed at order $10^{-9}$ due to the square root of nearly vanishing determinants. In the replay, check the null eigenvalue and the zero determinants for empty-sea words 10 and 01 before imposing their exact zeros for reporting. The first run had given 0.77991650780 and 0.77991650648 for that fidelity ceiling. The bound for the filled case is unchanged.

Add a direct linear inversion of the antipodes and the state $r=(0.13,0.27,-0.39)$, the latter prepared by averaging the two pure spectral components with the appropriate weights. Check the six-state average overlap of the positive square-root implementation against the entanglement fidelity expression. Finally prepare the antipodes along the normal to the two single-counter response vectors. Require both counter marginals to agree for either background, the empty-sea words to agree and the filled-sea total variation to match the prediction from the measured volume. Use the same tolerances and preserve the original controls. These are controls selected after the first rank inspection.

### Orientation check before the reflected run

The [DR12 price comparison](../phase-005-detector-response/PRICE.md) uses conjugate-reflected gates in its stated sufficient frequency column. The runs above used the direct orientation. Also evaluate the reflected gates by reversing and conjugating the sampled values and reversing the sign on the conjugated reversed derivatives. Check the sea, projections and the reflection of every effect coordinate by the direct quadrature at both orders. Use the original tolerances. No additional search or rephasing.

## PROVED · Identities tested by the replay

### The orientation and matrix data

All printed word tables use **direct C**, with the unreflected $10^{-6}$ search-penalty pair. For dimensionless time $s\in(0,1)$ use $g_1,g_2$ obtained by Gram–Schmidt in that order. The normalized sine coefficients have integer real and imaginary coordinates in units of $10^{-9}$ before orthogonalization. Let $A$ denote the two-by-two compression of the occupied sea, $T_{ij}=\langle g_i,b_j\rangle$ the projections of the two [restricted profiles](../phase-005-detector-response/INDEPENDENT.md) in order $j=1,3$, and $U=TT^*$. The letter T here is a matrix. The input logical basis consists of the two orthonormal orbitals **on the full line**. Their restrictions need not stay orthonormal. The [principal-value test](../phase-005-detector-response/INDEPENDENT.md) uses the continuous diagonal of the antisymmetrized sea kernel and gives $1/4-i/(4\pi)$ on the constant/linear control.

For reflected gates $\overline{g_i(1-s)}$ the profile relation $b_j(1-s)=\overline{b_j(s)}$ gives $T'=\bar T$. Changing both variables in the sea integral reverses the denominator and conjugates the numerator. Thus $A'=\bar A$. The reflected probability at r equals the direct probability at $Hr$, where $H=\operatorname{diag}(1,-1,1)$ in Bloch coordinates. The binary y labels exchange signs, the x and z labels stay fixed and the word order stays fixed. The reflected half-gain decision therefore guesses **minus on 10** and plus otherwise. The response vectors below transform by H and the Fisher matrix by orthogonal conjugation. This preserves its eigenvalues, the success and the fidelity ceiling. Recompute the physical command in the [reflected orientation](../phase-005-detector-response/PRICE.md) for its stated drive price.

### Word derivatives, volume and inversion

Write the four effects as $E_i=w_i I+d_i\cdot\sigma$, so $p_i(r)=w_i+d_i\cdot r$. The [one-added-electron law](../phase-007-finite-reference/INSTRUMENT.md) gives
$$
 E_{11}=\eta^2\big[(\det A)I+T^*\operatorname{adj}(A)T\big],
 \qquad E_{11}+E_{10}=\eta(A_{11}I+T^*P_1T),
 \qquad E_{11}+E_{01}=\eta(A_{22}I+T^*P_2T)
$$
with $P_j$ the jth coordinate projector. Complete the sum to I. For a pure input the coincidence follows by an ordinary two-by-two determinant. For mixtures average these laws with the input weights. Applying a single determinant to the averaged covariance would insert a false quadratic contribution.

Put $D$ equal to the real matrix with rows $d_{11},d_{10},d_{01}$, in that order. For this convention the signed determinant is
$$
 \det D=\frac{\eta^4}2\det U\ \operatorname{Im}(A_{12}\overline{U_{12}}).
$$
For invertible T use input coordinates in the basis $I/2,\sigma_x/2,\sigma_y/2,\sigma_z/2$ for a general Hermitian X. Mapping X to the two diagonal entries and then the real and imaginary upper off-diagonal entries of $Z=TXT^*$ has real determinant $(\det U)^2/8$. The input coordinate conversion contributes $1/8$. By singular value decomposition, unitary congruences give determinant one by orthogonality and connectedness, and diagonal scaling gives $|\det T|^4$. Now take the four functionals total mass, 11, 10, 01. In input coordinates their determinant is $\det D$ by expansion along the mass row. In Z coordinates the first row is $\operatorname{tr}(U^{-1}Z)$. Subtract constant multiples of total mass from the probability rows and add the coincidence to the single words to make the final two rows $\eta Z_{11},\eta Z_{22}$. The second row uses $\eta^2\operatorname{tr}(\operatorname{adj}(A)Z)$. The two off-diagonal coefficient rows are $-2(\Re U_{12},\Im U_{12})/\det U$ and $-2\eta^2(\Re A_{12},\Im A_{12})$. These give the displayed sign and factor. Continuity extends the formula to singular T.

If all four masses are positive, the central Fisher matrix is $J=\sum_i d_id_i^\top/w_i$. Here each $d_i$ in a matrix product is a column. Its determinant is $(\det D)^2/\prod_i w_i$ by Cauchy–Binet applied to the rows $d_i^\top/\sqrt{w_i}$. Indeed the four minors have the same absolute numerator since $\sum_i d_i=0$, and $\sum_i w_i=1$. The code applies one-sided Jacobi rotations to these weighted columns for the singular values. It separately inverts D by cross products on the first three word probabilities minus their central values. The worst linear inverse factor is $1/\sqrt{\lambda_{\min}(J)}$ in the central metric $\sum_i(\Delta p_i)^2/w_i$ under a square root, by the Rayleigh quotient.

### A comparison using only coincidences

The marginal response vectors $m_1=d_{11}+d_{10}$ and $m_2=d_{11}+d_{01}$ do not depend on the sea. When they are independent prepare antipodes along
$$
 n=\frac{m_1\times m_2}{\|m_1\times m_2\|}.
$$
The two preparations have identical count marginals in each background. For direct gates the vector of word differences is
$$
 p(n)-p(-n)=2(d_{11}\cdot n)(1,-1,-1,1).
$$
Its total variation distance is $4|\det D|/\|m_1\times m_2\|$ since adding the first determinant row to either other row preserves the determinant. For the same labels at the reflected gates use $Hn$. Recomputing the cross product after reflection instead gives $-Hn$ and exchanges the two labels. For an empty sea $E_{11}=0$, hence this contrast vanishes and the entire measurement has rank at most two in the three-dimensional tangent space. The remaining effects 10 and 01 there have rank at most one as they are $\eta T^*P_jT$. A matched nonzero coincidence contrast at fixed marginal laws would disfavor independent counts. It would not by itself establish the microscopic origin of correlations.

### The fidelity control

For any qubit implementation, including a trace-preserving recovery after the word has been recorded, the operators $K_{ij}$ for word i obey $\sum_j K_{ij}^*K_{ij}=E_i$. Entanglement fidelity for the maximally mixed input is $\sum_{ij}|\operatorname{tr}K_{ij}|^2/4$ by taking the overlap with a normalized maximally entangled vector. In the eigenbasis of $E_i$ the two vectors over j of the corresponding diagonal entries have norms bounded by the respective square roots of its eigenvalues, using the column norms. Their sum has norm at most the sum of these roots. The choice $K_i=\sqrt{E_i}$ attains equality for every word, giving
$$
 F_e^{\max}=\frac{1+\sum_i\sqrt{w_i^2-\|d_i\|^2}}2.
$$
For positive $w_i$ the square root is $(E_i+\sqrt{\det E_i}I)/\sqrt{2(w_i+\sqrt{\det E_i})}$ by the characteristic equation. Average its squared diagonal overlap over the six cardinal preparations, whose mean is zero and whose second moment is $I_3/3$. The contribution per word is $(2w_i+\sqrt{\det E_i})/3$ and the sum is $(1+2F_e^{\max})/3$. This tests a permissible mathematical qubit instrument for the same effects. Neither the original counter protocol nor this calculation demonstrates that a physical detector returns that qubit.

## NUMERICAL · Runs and limits

Run `python3 -I -S -B -W error checks/temporal.py` from the phase directory. The [program](checks/temporal.py) uses only the standard math module. No input files, stochastic samples or chosen random seeds enter the calculation. Compare with [the complete output](experiments/temporal.txt) from CPython 3.9.6, including all six antipodes, the central state, effect coordinates, Fisher matrices and projection phases.

The first direct run, the expanded inversion and coincidence tests, and the reflected check passed. The two orders reproduced the original y words and success within $2\times10^{-10}$ and the derivative price $B=1642.0816094$ within its stated tolerance. Only 10 favors plus in the direct filled-sea run. The reported decisions use the more likely preparation independently for each word. All losses remain in the recorded words. In particular the transmission here is not an independent flagged loss of the entire trial.

| Background | Best sign success on y | Central Fisher eigenvalues, ascending | Maximum entanglement fidelity | Six-state mean at that ceiling |
|---|---:|---|---:|---:|
| Filled | 0.66762300186 | 0.00016571375, 0.16065521, 0.20181214 | 0.88980206809 | 0.92653471206 |
| Empty | 0.64500733091 | 0, 0.18387872, 0.31163939 | 0.77991650648 | 0.85327767099 |

The direct filled-sea determinant is about $-8.9315230\times10^{-5}$. The central inverse factor is about 77.68206. On the direct marginal null axis $n\simeq(0.99459908130,0.00000000043,0.10379146148)$ the filled coincidence probabilities are 0.06589762158 and 0.07091522480. The joint total variation is 0.01003520643, giving equal-prior success 0.50501760322. With the sea removed, there is no such directional information. The tiny y component above belongs to the fixed rounded pair and carries no separate physical interpretation.

The displayed decimals distinguish the two-grid outputs for replay. They do not certify error at their last place. The direct calculations use a common principal-value representation and common integer controls. They supply no interval proof, robustness to detector miscalibration, hardware recovery implementation or optimization over gates. No failed runs occurred.

## Secondary check of the price-preserving bases

**NUMERICAL.** After [the C-plane optimization](COINCIDENCES.md), the time-domain program was extended to rotate the complex gate samples and derivatives before conjugate reflection. The two quadratures also re-evaluate the sea, both rail overlaps, Gram orthogonality, derivative sum, sign decoder and least eigenvalue for Reserve and Edge. At both resolutions the reflected wins are 0.667197459162888 and 0.666801537024719, with weakest eigenvalues 0.000587528046124 and 0.000819342659951. Both give B about 1642.081609378. The original interval program alone certifies the very small Edge margin.
