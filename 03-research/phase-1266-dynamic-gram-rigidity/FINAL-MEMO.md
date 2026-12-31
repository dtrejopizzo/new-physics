# CLOSED · Exact optimality forces orthogonal storage under adaptive acquisition

## Record check

[Design](DESIGN.md), [screen](bibliography/), [PR1265](../phase-1265-prefix-rank-obstruction/FINAL-MEMO.md), [SR1241](../phase-1241-shared-reference-risk/FINAL-MEMO.md). Consider n fixed surviving equatorial probes, d reference levels with strictly positive amplitudes (in particular the sine input), uniform phase and squared chord loss. Only common-rotation invariant operations, no external asymmetry, no coherent bypass of the memory cut. Arbitrary adaptive classical records, sharp charge shifts and invariant suffix processing are allowed. Measure multiplicity as maximum dimension at a single rotation weight of the entire retained quantum system per classical branch. Use finite-dimensional memories and normal instruments on standard outcome spaces. A protocol matching collective minimax also matches the collective uniform optimum by the uniform lower bound.

## DG1266A · PROVED · A dynamic coherence test

Cut after m probes. Refine the prefix channel into single homogeneous Kraus maps K_h. For finite input and output this follows by taking the trace of the positive instrument Choi measure as dominating measure, diagonalizing its density within charge-difference blocks (equivalently using columns of its positive square root). Covariance makes those blocks independent. Include all accessible classical history in h. Refinements of discarded indices may be ignored downstream. The resulting suffix measurement is still a measurement on the original experiment.

At fixed total T write v_l=|l⟩|D_n(T−l)⟩ for each feasible reference index, with D the normalized symmetric weight vector. Set w_l(h)=(K_h ⊗ I)v_l. Dilate the subsequent phase POVM on each branch to an isometry into an outcome space, denoting the images by f_l(h). Explicitly use the square root of the POVM density against its trace measure. Let U multiply by the reported phase character with sign chosen to align adjacent indices. The uniform chord excess equals

    Σ_{T,l} a_{T,l} ∫ ||f_{l+1}(h)−U f_l(h)||² dh,
    a_{T,l}=r_l r_{l+1} √(P_n(T−l)P_n(T−l−1)),

where P_n is the fair binomial law and the sum uses feasible edges. Indeed the phase integral selects only adjacent harmonics, invariance fixes T, and each vector has integrated squared norm one. The collective Fourier measurement attains the sum of ideal edge rewards. This identity accounts for all discarded records.

At equality the branch Gram matrix G_T(l,j)=⟨w_l,w_j⟩ is Toeplitz almost everywhere, simultaneously for every T. More generally for any two feasible edges at l,j in that sector,

    ∫ |G_T(l+1,j+1)−G_T(l,j)| dh ≤ √e_{T,l}+√e_{T,j},

where e denotes the corresponding integrated squared error, by inserting the common unitary and applying Cauchy-Schwarz. This tests off-diagonal information omitted by a classical response matrix.

## DG1266B · PROVED · Rigidity through the untouched suffix

Assume exact equality, n>5m and d≥m+2. Fix a good branch and put u_{l,k}=K_h |l,D_m(k)⟩. Within each fixed prefix total z=l+k all these vectors for distinct l are mutually orthogonal.

To prove this take a lag 1≤r≤m, l+r<d, and J=T−l between r and n. Expand both symmetric states across the cut. Equal suffix weights are required in the inner product, giving

    G_T(l,l+r)=P_l(J) √[C(n,J)/C(n,J−r)],
    P_l(J)=Σ_{k=r}^m √[C(m,k) C(m,k−r)] ⟨u_{l,k},u_{l+r,k−r}⟩
                       · (J)_k (n−J)_{m−k}/(n)_m.

Here C denotes binomial coefficients and (x)_k falling factorials. The polynomial factor comes from C(n−m,J−k)/C(n,J), including its zeros. Compare l with l+1 whenever l+1+r<d. Toeplitz equality, squared algebraically, gives

    P_l(J)² (n−J+r)_r (J−1)_r
      = P_{l+1}(J−1)² (n−J+1+r)_r (J)_r.

It holds for all J=r+1,...,n, more points than degree 2m+2r. Thus it is a polynomial identity. At zero the left multiplier is nonzero and the right multiplier has a simple zero. Nonzero squares cannot have these mismatched vanishing parities. Both polynomials vanish identically. Each lag has at least two starting positions, so every P_l vanishes. Evaluation at J=r,...,m is triangular with nonzero diagonal, forcing all indicated inner products to vanish. Larger lags cannot share a prefix total.

## DG1266C · PROVED · Linear multiplicity and quadratic total dimension

The diagonal entries have the polynomial form

    p_l(J)=Σ_{k=0}^m ||u_{l,k}||² C(m,k) (J)_k (n−J)_{m−k}/(n)_m.

Diagonal equality gives p_l(J)=p_{l+1}(J−1) on J=1,...,n, hence identically. Thus p_l(J)=p_0(J+l). For a branch of nonzero probability p_0 is nonzero, since a zero polynomial would annihilate every input by triangular evaluation on the promised span.

Fix k. The value ||u_{l,k}||² is a polynomial in l of degree t=deg p_0≤m with the same nonzero leading coefficient as p_0. Indeed the triangular inverse on J=0,...,m is fixed across l and sends the constant vector one to one by the hypergeometric normalization. Hence at least d−m indices l survive for every k. By DG1266B these nonzero vectors are orthogonal within each total and across different totals by homogeneity. Consequently on almost every nonzero branch

    retained dimension ≥ (m+1)(d−m),
    maximum neutral multiplicity ≥ ceil((m+1)(d−m)/(d+m)).

The second bound counts at most d+m distinct totals. With m=floor(d/2) and d of order √n, the first bound is asymptotically d²/4 and the second at least (1/6+o(1))d. These orders match the cut storage of the reference and the symmetric prefix kept separately, which permits exact continuation when later memory is unrestricted. This is a cut comparison. No bound on the classical alphabet is used.

## Scope and next test

The result excludes bounded multiplicity for exact finite collective equality even with dynamic feedback. It coexists with [FS1264](../phase-1264-finite-stream-controls/FINAL-MEMO.md), which achieves only the leading coefficient. Interpolation above uses rare edge layers and a squared polynomial identity. The integrated stability inequality alone supplies no uniform conditioning of that inversion. Whether bounded multiplicity forces a positive leading excess remains OPEN. Next test bulk weighted stability or construct approximate low-rank Gram families. See the [exact checks](checks/rigidity.py) for coefficient and parity controls. Priority pending.
