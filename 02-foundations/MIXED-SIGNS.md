# A single phase tests compatibility of two mixed binary decisions

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#mixed-signals-and-the-four-sign-subspaces), [priority screen](../03-research/phase-039-training-cost/bibliography/), [context](../01-context/), [routes through 039-303](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-302 for mixed signals and test 039-303 under preparation noise. Use [GMS1](SIGN-STORAGE.md) and [GMV1–6](VISIBILITY.md). The equivalence to compatibility of separate optimal measurements is known from [Carmeli, Heinosaari and Toigo, Theorem 1](https://arxiv.org/pdf/1804.09693#page=5). The cone argument is related to [block factor width two](https://arxiv.org/abs/1903.04938). No priority claim.

## GMW1 · PROVED · Phase criterion

Take positive priors on two questions X,Y. Each has two equiprobable signs with density operators on a separable Hilbert space. Late readout means a freely chosen measurement after the question, with the entire input available. Early readout means any single POVM before the question with only classical information retained. Randomized decoders reduce to four joint answers by drawing both conditional replies. A common independent erasure with positive transmission does not change equality.

Let $X_+,X_-$ be the isometric inclusions of the strictly positive and negative spectral subspaces of $D_X=\rho_{X+}-\rho_{X-}$, and similarly for Y. Omit the kernels. The differences are self-adjoint trace class. Write $C_{jk}=X_j^\dagger Y_k$. Define
$$
 W=\max_{|\omega|=1}\left\|
 \begin{pmatrix}C_{++}&C_{+-}\\ C_{-+}&\omega C_{--}\end{pmatrix}
 \right\|_{\rm op}.
$$
The two optima agree **if and only if** $W\le1$. The phase is a mathematical variable. No physical phase scan is required. Basis changes within a sign space preserve W.

**Four cells.** Equality requires every early marginal to be identity on its correct sign space and zero on its wrong one, by the positive-part equality in GMS1. Dilate by stacking the square roots of the four effects. Each X sign space then lands in its designated row and each Y space in its column. Hence the Gram operator G of the four inclusions, with diagonal identities, within-question off-diagonal zeros and cross matrix C, must split as a sum of four positive operators. Each summand lives on one edge $(X_j,Y_k)$, giving the Gram of that cell. Conversely stack square roots of any such decomposition. Equality of Grams defines an isometry from the physical span to the cells even when the input columns are dependent. Extend by continuity, assign the orthogonal complement arbitrarily and pull back the cell projections. This constructs the required POVM.

**Necessity.** Multiplying the cross block of one edge by a phase and its adjoint by the conjugate preserves positivity of that summand by diagonal unitary conjugation. Positivity of G after the twist is equivalent to norm at most one by the identity diagonal blocks on the X and Y sums.

**Sufficiency in finite dimension.** The cone of edge sums is closed since a convergent sum bounds the trace of every positive summand. A separating Hermitian matrix H must have positive compressions to every edge, by testing against arbitrary positive edge matrices. It suffices to prove $\operatorname{tr}(HG)\ge0$ for every such H. Choose maps $V_i$ from the vertex spaces into one common finite auxiliary space with $V_i^\dagger V_i=H_{ii}$. Each edge satisfies
$$
 H_{ij}=V_i^\dagger U_{ij} V_j
$$
for a unitary on that auxiliary space. Indeed factor the positive two-vertex compression as a Gram, padding all maps to a common dimension at least the largest edge dimension. For each endpoint its Gram factor differs from $V_i$ by an ambient unitary since their column Grams agree. Their relative unitary gives the formula.

Change the four maps by left unitaries to absorb the three edge unitaries on a spanning tree, starting at a root and choosing each child in turn. Leave the minus-minus edge off the tree. Diagonalize the sole residual unitary in a common basis. For each auxiliary coordinate the corresponding rows of the four maps give a rank-one Gram contribution to H on all tested entries except that the last cross entry carries one unit phase. Untested within-question entries make zero contribution. Moving this phase to G in the trace pairing gives a quadratic form of a twisted G, nonnegative by hypothesis. Summing proves the dual inequality and hence membership. This step uses one cycle. Multiple independent cycles need not admit simultaneous diagonalization.

**Infinite dimension.** Exhaust the four spaces by increasing finite-dimensional subspaces. Compression preserves every twisted norm bound. Extend each finite edge decomposition by zero. Every summand is uniformly bounded by the norm of G since it lies below the compressed sum. A diagonal subsequence on a countable dense set gives weak operator limits preserving positivity, support and the sum G. The four-cell construction still works. Early optima exist by the same weak compactness for four effects and trace-class continuity on bounded sets.

## GMW2 · PROVED · Reductions and a stability bound

For one-dimensional sign spaces vertex phases make three entries nonnegative and the free twist aligns the last. The triangle inequality bounds every other choice by the entrywise absolute norm, recovering GMV5. On a common support with both differences injective, optimal marginals are their positive spectral projections. A joint POVM then exists precisely when these projections commute. Indeed each joint effect lies beneath its two projections and multiplication by either projection selects its row or column. Conversely use their products.

For equal question priors restrict each sign space to spectral magnitude at least $m>0$, giving finite dimensions. Compute $W_m$ there. For an arbitrary early POVM let E be the sum of wrong marginal probabilities on orthonormal bases of these four restricted spaces. Its success deficit is at least $\eta m E/4$ with independent transmission $\eta$. Project the dilated columns onto their correct rows and columns. The projected twisted cross operator has norm at most one by the edge argument with diagonal blocks bounded above by identity. Write $E_X,E_Y$ for the respective components of E. Subtract wrong X components first and wrong Y components second. The two cross errors have Hilbert–Schmidt norms at most $\sqrt{E_X},\sqrt{E_Y}$ because the opposing column maps are contractions, including after correct projection onto disjoint rows. Twisting preserves these norms. Thus
$$
 P_{\rm late}-P_{\rm early}\ge\frac{\eta m}{8}(W_m-1)_+^2 .
$$
Here the late value is optimal and the early bound holds for every early reader. The cutoffs increase to the full test as m decreases to zero by density and compression. Maximizing over a phase mesh of spacing $2\pi/N$ underestimates $W_m$ by at most $\pi/N$ since the changed block has norm at most one. This supplies finite witnesses even without a uniform spectral gap.

## GMW3 · NO-GO · Four largest overlaps lose information

Replacing each block by its norm gives a sufficient test but fails necessity. On four basis states indexed by two bits, prepare the uniform mixture of the two states with the requested bit fixed. Each sign space has dimension two. All four cross blocks have norm one so the scalar norm is two. Yet the basis measurement answers both perfectly. The actual twisted operator is a permutation with phases, of norm one. Directions inside each block matter.

## GMW4 · PROVED using DT4 · Same test on the temporal output

At fixed C use [DT1 and DT4](../03-research/phase-024-delayed-axis/TEMPORAL.md). Scalar sectors commute. On the single-particle sector $|u_i|<.069<\|\ell_i\|$ so both signs are present for each question. The two positive rays have squared overlap $(1+\xi)/2$ with $\xi=\ell_X\cdot\ell_Y/(\|\ell_X\|\|\ell_Y\|)$ by tracing their Pauli projectors. Their perpendicular rays complete two bases. The full test is the maximum over sectors. Thus
$$
 W=\sqrt{(1+\xi)/2}+\sqrt{(1-\xi)/2}>1
$$
because the DT1 Gram dominates $\delta I$ with $\delta>0$. This predicts a strict early loss without solving the reward optimization. GMV1–2 give its size and visibility dependence. Rescaling differences by adding the same state to both signs with common mixing weight leaves W unchanged for nonzero signal fraction but scales the success gap by that fraction. W alone cannot predict the gap.

## GMW5 · PROVED · A noisy spatial preparation that changes the answer

Use the ideal transverse Gaussian of GMV6 with $h=\sqrt\pi$, so $z=\pi/2$. Keep the intended question i hidden until disclosure. Independently on each launch implement the other axis with probability $p\in[0,1/2]$, preserving the sign. The switch record is inaccessible. The **intended** axis is disclosed. Define $k=1-2p$, $a=1-p$, $b=p$. The pure even vectors are orthogonal and the odd overlap has modulus $c=1/\sinh(\pi/2)$. Rephase both Y components together to make this real positive. Name the overlapping pair $e_X,e_Y$ and the orthogonal pair $o_X,o_Y$, interchanging the parity names of GMV6 for this paragraph. Each original difference equals $d(|e_i\rangle\langle o_i|+\mathrm{adjoint})$, $d=\sqrt{1-e^{-2\pi}}$. The new differences are their two mixtures with weights $(a,b)$ and $(b,a)$.

In normalized sum and difference bases of the e and o pairs, set $s=\sqrt{1+c}, t=\sqrt{1-c}$. The upper off-diagonal blocks divided by d are
$$
 F_X=\tfrac12\begin{pmatrix}s&ks\\kt&t\end{pmatrix},\qquad
 F_Y=\tfrac12\begin{pmatrix}s&-ks\\-kt&t\end{pmatrix}.
$$
For $0<k<1$ both are invertible with positive determinant. Their orthogonal polar factors are rotations by opposite angles with $\tan\theta=k(t-s)/(s+t)$ for X, obtained by making the rotated block symmetric with positive trace. The signs of the Hermitian differences have these polar factors as upper off-diagonal blocks by singular value decomposition. They do not commute since rotations by $2\theta$ and $-2\theta$ differ. By GMW2 early equality fails. Moreover each sign space is a graph of the corresponding signed rotation, and any choice of one graph per question intersects trivially since the relative rotation has no eigenvalue ±1. Thus [GMS1](SIGN-STORAGE.md) requires four empty passive modes for the full late optimum. At $p=0$ GMV6 gives equality and at $p=1/2$ the questions coincide. This is a discontinuity of exact compatibility under arbitrarily weak mixing, with continuous success probabilities.

## GMW6 · PROVED · Exact gap at every switch probability

A late reader retains all four input modes. Since $\|F_X\|_1^2=\operatorname{tr} F_X^\dagger F_X+2\det F_X$ and similarly for Y, the separate binary optimum is
$$
 P_L=\tfrac12+\tfrac{\eta d}{2}\sqrt{[1+k^2+(1-k^2)st]/2}.
$$
For the early game the gain is $\eta d/8$ times the least trace of a matrix majorizing the four signed sums of differences divided by d. This is finite POVM duality with strict feasibility from a large identity and the uniform POVM. Those sums are Hermitian off-diagonal with upper blocks $\pm\operatorname{diag}(s,t)$ and $\pm k\begin{pmatrix}0&s\\t&0\end{pmatrix}$. Average the dual over parity and simultaneous exchange of X and Y. Both permute the payoffs. Their distinct joint characters leave a diagonal majorant with entries $e_1,e_2,o_1,o_2$. Positivity requires positive entries and
$$
 e_1\ge s^2\max(1/o_1,k^2/o_2),\quad
 e_2\ge t^2\max(1/o_2,k^2/o_1).
$$
At fixed $o_2$, increasing $o_1$ beyond $o_2/k^2$ wastes trace and the reverse argument bounds the other ratio. At $k=0$ there is no restriction. On the remaining interval put $r=o_1/o_2$, minimize $(r+1)o_2+(s^2/r+t^2)/o_2$ first in scale and then in r. This gives
$$
 r_*=\min(s/t,1/k^2),\qquad P_E=\tfrac12+\tfrac{\eta d}{4}\sqrt{(r_*+1)(s^2/r_*+t^2)} .
$$
Use infinity for $1/k^2$ at zero. Attainment follows from compactness and duality. When $k^2\le t/s$ simply measure the sign of the summed differences and report the same answer for both questions. This realizes the constant branch by its trace norm. There is no discontinuity in the gain at the endpoints.

## GMW7 · CONDITIONAL · A discriminating electronic control

With independent erasure $\eta=.8$, $L=100$ nm and switch probability $1/8$, the spatial alternatives are shifts of $100\sqrt\pi$ nm or impulses $\sqrt\pi\hbar/(100\,{\rm nm})$. The early optimum is between .88957458 and .88957460. The late optimum is between .89526014 and .89526016. At zero switching both give .89962634 rounded. A stronger relative reason to retain coherence can coexist with **less** total information.

Use identical preparations and a trusted external phase. Independently randomize signs, axes and switching. Prevent leakage of the switch and intended axis, verify the four-dimensional span by calibration, and include all erasures. In the early arm use the summed sign. In the late arm use an orthonormalized four-mode capture and diagonalize the requested difference after disclosure. Assume independent launches and total absolute probability errors at most .0005 per arm including preparation, leakage, switching, loss and retention. With predeclared cut .8924 and 1,100,000 launches per arm plus calibration, both margins exceed .0023. Hoeffding gives each specified wrong-side probability below $\exp(-2200000\cdot .0023^2)<.00001$. Compare the zero-switch control separately. An early excess challenges the prepared ensemble or isolation. Late failure challenges calibrated implementation. The pulse shaping, storage and tolerance are assumptions. No fabricated device or experimental result.

## Reproduction

The GMW block in [verify.py](../05-meta-and-planning/verify.py) uses the earlier Machin and exponential enclosures, rational interval operations, integer square roots, and a positive Taylor bound on the tail comparison. It checks the mixed plateau branch, both success intervals and trial margin. The choice of the step and switch probability followed theoretical inspection. The dual and phase arguments are analytic.

The first clean comparator incorrectly used .89962651. The interval check rejected it on 13 December 2026. The corrected value uses the same h as the mixed arm.
