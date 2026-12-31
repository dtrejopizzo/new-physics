# CLOSED · Three Fourier coefficients and one discarded label

## Record check

[Relative input](../phase-134-relative-disk/FINAL-MEMO.md), [thermal twirl](../phase-133-paired-rail-invariants/FINAL-MEMO.md), [shared pilot](../phase-158-common-phase-tags/FINAL-MEMO.md), [GS precedent](bibliography/). Route 159-1 reopens with differential phases. Priority OPEN.

## DCH1 · PROVED · Exact experiment before storage

Use the two captured four-rail packets with independent private permutation averaging of UCRL1, fixed channel parameters and the common rail twirl. Before storage add rail phases δ_j on the second packet relative to the first, independent of the parameters and common for pilot and data assignments. Write g=G_A G_B>0 and w_A,w_B for charge-two probabilities. Assume the differential law is known here. Label an opposite-flip pair by the second-packet weight-two string x containing rail one. There are three labels. Write x' for its complement and define

    χ_x(δ)=exp(i[Σ_{j in x}δ_j−Σ_{j in x'}δ_j]),    m_x=E χ_x.

In the order |x',x〉, |x,x'〉 the upper matrix element is g h m_x/36, with h=conj(z(t))z(u) in the CD1 creation-phase convention. Indeed the second matrix unit contributes z(u) times its X sign and the first the conjugate coefficient for t. Their X phases cancel. Each diagonal is w_A w_B/36. These are the only changing entries by the paired twirl. Thus each label has probability P=w_A w_B/18 and carries a normalized equatorial qubit with complex coordinate k h m_x, k=g/(w_A w_B). All other records after block refinement are parameter free. Positivity gives k≤1 before the extra dephasing.

Hence the entire complex overlap is identifiable exactly when at least one m_x is nonzero. For an unknown law the equivalence classes at fixed capture are equality of all three products h m_x. In particular shifting rail one alone and inversely rotating h is an exact gauge ambiguity on data alone. Independently uniform phase on that rail erases all three products.

## DCH2 · PROVED · Sharp information with the label

Set b_x=k|m_x| and regard h as a real column. At interior points the exact one-pair Fisher region for label-resolving joint POVMs is the set of sums P Σ_x F_x with positive semidefinite F_x satisfying

    tr[(I−b_x² h hᵀ) F_x] ≤ b_x².

Resolve the orthogonal labels and undo the known phase within each block. CD1 gives the displayed individual regions by rescaling including the zero case. Refining a measurement adds a positive semidefinite information matrix by conditional score averaging. We do not assume downward closure of a sum of differently weighted trace regions.

At the center all three costs coincide. Thus the exact region there is the positive trace ball of radius P k² Σ |m_x|². At nonzero h the displayed sum gives precisely the flag-preserving region and the sharp support value for every positive semidefinite linear objective, since every POVM admits the refinement. In particular scalar directional optima follow by adding the individual maxima.

## DCH3 · PROVED · Cancellation is not erasure

Forgetting the label inside the three blocks without a phase correction yields a qubit with factor k times the arithmetic mean of m_x. The central trace loss equals P k² Σ |m_x−mean(m)|² by expansion. The destructive exchange quadratures likewise see only the uncorrected mean, by summing the six opposite entries. Shared-axis pilots with a uniform partition measure its real part times g C after the real storage wrapper, since each label appears in two partitions.

Take δ=(0,0,π/3,−π/3). The three phases are 0, 2π/3, −2π/3. Exchange quadratures vanish although label-resolved central information is unchanged from zero drift. Thus a vanishing averaged response is insufficient to infer fundamental loss. Next remove the unknown quadrature rotation at the receiver without revealing the labels.
