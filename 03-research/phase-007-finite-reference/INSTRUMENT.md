# Relative phase, sector labels and the temporal decision

12 December 2026. All carrier phases below refer to **two prepared rails**. They do not describe a fluctuating delay of the aperture.

## Record check

The [route register](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md) and [source comparison](bibliography/) separate 005-12 and 006-4 from the calibration test. See [Paper 02, (20)–(23)](../../04-papers/02-optimal-capture-modes/main.tex) for the promised pair and [the response brackets](../phase-005-detector-response/FINAL-MEMO.md) for the fixed downstream controls. The search included U(1) reference communication, finite tokens, invariant effects, self-adjoint number operators, superselection, adjacent coherences and sine states.

**CITED FQ0.** [Bartlett et al., preprint v2, pp. 11–12, (55)–(59)](https://arxiv.org/pdf/0812.5040v2) and [Navascués and Popescu, preprint v3, (24)–(29), (54)–(58)](https://arxiv.org/pdf/1211.2101v3) already give central ingredients of this representation. [Bartlett et al., preprint v2, (21)–(25)](https://arxiv.org/pdf/quant-ph/0602069v2) optimize the corresponding binary phase reference. The block decomposition, adjacent coherence score and sine state are prior art. The reductions below specify the receiver, counting rule and limitations used here.

## FQ1 · PROVED · Reference instrument and resource ledger

The incident qubit has density $\rho=(I+r\cdot\sigma)/2$ with $\rho_{01}=(r_x-ir_y)/2$. In a common preparation frame it is independent of a fresh ancillary state $R$ on d levels. The sender's phase action has bounded generators $N_S=|1\rangle\langle1|$ and $N_R=\sum_{n=0}^{d-1}n|n\rangle\langle n|$, each self-adjoint on the whole finite-dimensional space. Use a uniform unknown rotation $\exp(i\phi(N_S+N_R))$, where tensor identities are implicit. Conditional on the input qubit, average the product state over this rotation. The integral kills precisely the matrix elements between different total sectors. This is a relational model of phase. Its charge is neither electron electric charge nor a general Hamiltonian.

Write $p_n=R_{nn}$, taking out-of-range entries to be zero. Total sector n, $0\le n\le d$, has ordered basis $|0,n\rangle,|1,n-1\rangle$ omitting missing vectors. Route these two basis elements isometrically to local signal rails with a common orthogonal record $|n\rangle$. Correct the known relative phase of $R_{n,n-1}$ in that sector. The unnormalized conditional output is
$$
 {\cal L}_n(\rho)=
 \begin{pmatrix}
 p_n\rho_{00} & |R_{n,n-1}|\rho_{01}\\
 |R_{n,n-1}|\rho_{10} & p_{n-1}\rho_{11}
 \end{pmatrix}.
$$
Each map is completely positive by the positive Schur coefficient matrix, equivalently by diagonal Kraus operators from its Gram factorization. The traces sum to one including end sectors. Recording the label before the receiver and keeping all labels gives a normalized instrument. A sign rephasing of the two rails must also rephase the tested state and effects. Sending arbitrary remixed rails to encode the preparation in an easier population label is outside the design.

The isometry respects the action if the output local rails form a degeneracy of the sender charge and the label system carries charge n. The two input basis states then have the same total charge as their corresponding outputs. Complete orthonormal bases inside each sector after adjoining sufficiently many blank output modes to extend to a conserving unitary. For a path-occupation realization, explicitly supply one extra particle in an uncounted blank path in addition to the electron and the d−1 token particles. Provide d distinguishable orbital slots in each of a counted and an uncounted bank (orthogonal one-particle modes for fermions). A sink of d particles has n counted and d−n uncounted. The remaining particle occupies one of two local uncounted output modes. This suffices to match particle numbers and charges in each branch, including n=d. The extra particle in a fixed orbital adds no phase coherence. It and the banks are additional resources in this illustration, not part of the original two-gate apparatus. This abstract intertwiner establishes no microscopic tunnelling, phase-lock or timing rate. A which-rail meter before coherent conversion destroys the relevant matrix element.

**Resource convention.** One input electron, one fresh d-level phase system, calibrated sector conversion, at most $d+1$ labels plus an erasure flag, local encoding into the two modes, a local clock, the original receiver resources and reset per trial. Label storage must allow at least $\lceil\log_2(d+1)\rceil$ bits for a fixed-width full alphabet, plus any independent erasure indication. No reuse, cross-shot alignment, feedback on the detector gates, postselection or charge-dependent signal amplification. State preparation inside the declared support is an explicitly allowed resource. A laboratory claim would additionally price token preparation, energy gaps, control phases, the sector measurement and local transduction. Erasing a stored label changes available data, not the preceding apparatus. Fix one R per shot across both protocols. There is no record of a correlated choice of R, purifying ancilla, or adaptive reference routing by task. The finite phase-charge register is the resource in the theorem. Particle costs depend on realization.

For any subsequent stochastic recording $P(l|n)$ independent of the signal given n define
$$
 w_l=\sum_n P(l|n)(p_n+p_{n-1})/2,\quad
 w_l x_l=\sum_n P(l|n)(p_n-p_{n-1})/2,\quad
 w_l v_l=\sum_n P(l|n)|R_{n,n-1}|.
$$
Omit zero weights. Then $\sum w=1,\ \sum wx=0,\ v\ge0,\ x^2+v^2\le1$ by positivity. The recorded maps have diagonal factors $w(1\pm x)$ and off-diagonal factor $wv$. The label law is $w(1+x r_z)$. Additional dephasing needs a separate channel. For example an unobserved independent phase with corrected first harmonic of modulus a multiplies each v by a. Stochastic recording alone after alignment cannot implement such attenuation. The **aligned visibility**
$$
 V=\sum_l w_lv_l=\sum_{n=1}^{d-1}|R_{n,n-1}|
$$
does not depend on stochastic deletion of the tag *after* phase correction. Summing all branches preserves populations and multiplies coherences by V. Reading only an uncorrected average could give $|\sum_n R_{n,n-1}|$ instead. These quantities can differ.

## FQ2 · PROVED · Exact transfer to the filled-channel task

In the temporal task the two hypotheses have $r=(0,\pm1,0)$ and equal priors. The two unit vectors for the local encoder are the full-line orbitals with Fourier profiles $\sqrt T\, A_1$ and $\sqrt T\, A_3$ of [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex). Use no independent dephasing of the two detector modes. The transformation occurs **before** gate restriction. Every tag has the same probability $w_l$ under either hypothesis. Conditional on it, the two outputs have Bloch vectors $(0,\pm v_l,x_l)$. Their time and energy densities are still identical within a branch by the common carrier and real envelopes. The product of any two centred spectral envelopes here is even, and the integral of one against the derivative of the other vanishes by parity. Thus the first moments are common across the code and the centred covariance is affine. Their covariance signs are preserved when $v_l>0$, with values $\mp v_l\,3h/(8\pi)$ by the same centered form as in the paper. At zero visibility the bit refers to the upstream choice. The mixed state has no signed covariance then.

For a gate isometry G let $A_g=G^*AG$ be the compressed sea and T here denote the two-by-two overlap matrix of the gates with the restricted basis orbitals (write $T_{\rm win}$ for aperture duration). A positive, possibly unnormalized rail state X with trace t gives $Z=TXT^*$. The two count marginals are $\eta(t(A_g)_{ii}+Z_{ii})$. The coincidence law is
$$
 P_X(11)=\eta^2[t\det A_g+\operatorname{tr}(\mathrm{adj}(A_g) Z)] .
$$
Indeed the incident sea with **one** pure added orbital is quasifree and the determinant expansion has no quadratic excess term for rank one. Decomposing X into pure states gives the displayed linear extension. The other words follow by subtracting the coincidence from the marginals and using total mass t. This proof also realizes a positive linear measurement on the entire input code, including mixtures entangled with a reference via the isometric one-added-electron encoding over the same filled sea.

**NO-GO FQ2a.** Inserting the averaged one-particle covariance of a normalized mixed qubit directly into Wick's rule spuriously adds $\eta^2|\det T|^2\det X$ to the coincidence. With an empty sea, orthogonal fully observed orbitals and $X=I/2$, it predicts a nonzero double capture from one electron. In the true filled model sea coincidences can be nonzero. The erroneous term happens to cancel in opposite-state differences at a fixed tag. Agreement of binary success alone cannot validate that shortcut.

For any allowed downstream gate pair m and any of its four words a,
$$
 P_+(l,a)-P_-(l,a)=w_lv_l[P^0_+(a)-P^0_-(a)] ,
$$
where superscript 0 denotes the original ideal-reference task. This follows also from the difference of the unnormalized rail matrices. Signs are common across tags. Consequently with the same receiver budget b,
$$
 \boxed{p_R(b)=\tfrac12+V[p_0(b)-\tfrac12].}
$$
The conclusion holds for every nonempty admissible receiver set independent of the label, for its optimum or supremum, and after tag deletion. Even a known label-dependent gate choice at the same per-trial price cannot improve this particular binary optimum. For $V>0$ the set of maximizing unconditioned gate pairs is unchanged. $V=0$ gives success one half. Neither erasure of the quantum tag nor calibration makes a new detector. The equality concerns this encoding and decoder. It does not optimize all invariant quantum operations.

## FQ3 · PROVED · Joint ladder and speed thresholds

For fixed d, positivity implies
$$
 V\le\sum_{i=0}^{d-2}\sqrt{p_i p_{i+1}}\le\cos(\pi/(d+1)).
$$
The second inequality is the Rayleigh quotient of the path matrix with off-diagonal $1/2$ on the unit vector of square roots. The sine vectors with zero boundary data diagonalize it. For $d>1$ equality requires the strictly positive top vector
$\sqrt{p_i}=\sqrt{2/(d+1)}\sin((i+1)\pi/(d+1))$
and saturation on every edge. The Gram vectors for R are then all parallel, giving a pure state up to the correctable phases. At d = 1 the only state has zero visibility. For an ideal direct readout $p_0=1$ this reduces to the familiar binary phase-reference result. The deficit in V lies between $y^2/2-y^4/24$ and $y^2/2$ for $y=\pi/(d+1)$ by the alternating cosine series.

At the same finite reference the difference between the unrestricted and the best retained **ideal** score is exactly V times the previous difference. Those matched scores must be distinguished from the original **absolute** tests $a=p_k$ and $a=(p_k+p_*)/2$. For each absolute target define $a_V=1/2+(a-1/2)/V$ for positive V. A finite price exists iff $a_V<p_*$ since [DR5](../phase-005-detector-response/THRESHOLDS.md) excludes the unconstrained optimum at finite price. Otherwise the target is infeasible, including equality with that supremum. For feasible V, $p_s<a_V<p_*$ and the old convergent construction gives the exact pole boundary
$$
 f_R(a)=\frac{\sqrt{L_C(a_V)/(4-2\log5)}}{2\pi T_{\rm win}} .
$$
A strict test requires a strictly faster pole than this boundary. A weak test permits equality. These are joint **conditional** requirements on the upstream phase resource and the downstream pulse line. They do not turn the reference into an electrical bandwidth. See [numerical bounds](experiments/) for the distinction between a necessary dimension, eventual feasibility and a specified finite operating point. For a computable visibility with strict feasibility established, the price cap in DR8 must be selected anew. Enumerate independent rational piecewise-linear zero-trace pairs, Gram-correct and dovetail the strict interval tests for a score above the adjusted target. Density and DR5 guarantee a witness in finite time. Enclose its cost and use a larger integer cap. The original cap 7000 is not uniform as the adjusted target approaches the ideal optimum. Exact comparison of arbitrary computable inputs at equality need not be decidable.
