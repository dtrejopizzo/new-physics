# CLOSED · Local interactions, phase transmission and readout stability

## Record check

[606-1](../phase-606-joint-hole-law/FINAL-MEMO.md) reopens with no shared band flags. [Search limits](bibliography/README.md). The three-site score and choice of matrix norm were added after deriving the occupation response. [Rational enumeration](checks/chain.py) checks the [five-cell and boundary identities](experiments/chain.txt). No priority claim.

## LGC1 · PROVED · Short-range continuum embedding

Use the CAR over L²(R,dt) in a chiral envelope coordinate. Translate a smooth unit pulse supported strictly inside (0,τ) by jτ, j integer, obtaining e_j. The orthogonal complement is vacuum. On the pulse train prepare the zero-field Gibbs chain for

    Σ_j U (n_j−1/2)(n_{j+1}−1/2),    n_j = a†(e_j)a(e_j).

Each term is a bounded quartic density interaction with lower-order offsets supported in two adjacent cells. Use finite free boundaries and inverse temperature β. With x_j the occupation and s_j=2x_j−1, each edge weight exp(−βU s_j s_{j+1}/4) has constant row sum. Hence the first bit is fair and the transition probabilities are (1+r s_j s_{j+1})/2 with r=−tanh(βU/4). These finite laws are consistent under endpoint deletion and define a state on the full train by occupation mixtures on local algebras and norm extension. The pulse complement factors by cell. Fresh draws on each attempt.

Powers of the transition matrix replace r by r^d at distance d by diagonalization on constants and signs. Thus correlations of disjoint local even observables separated by d edges are bounded by |r|^d times the product of their norms, by taking diagonal expectations in each block and conditioning on the facing endpoints. For finite βU this clusters, with fixed one-body covariance half the train projection. Joint vacancy is q_d=(1+r^d)/4 for distinct sites. Nonzero r violates Wick already for neighbors. This is a commuting interacting preparation and free transport of envelopes, with discrete translation symmetry. No claim of strict positive-frequency support, thermalization of the whole field, point contact interaction or chiral Coulomb dynamics.

## LGC2 · PROVED · Exact phase information per attempted injection

Use [LSM1](../phase-605-live-sea-minimax/FINAL-MEMO.md) including only a failure symbol on blocking. In any bounded aperture containing the two pulses inject (e_i+exp(iθ)e_j)/√2. Conditional on both cells empty, success produces the pure phase qubit, tensor a phase-independent exterior in the mode ordering with these two modes first. With exactly one empty, successful addition fills both and loses the phase. With neither empty it fails. These successful sectors are separated by total pair count. Hence the full output distance between θ and φ is

    q_d |sin((θ−φ)/2)|,    d=|i−j|.

This follows from the two pure-state eigenvalues of the difference and identical remaining branches. The optimal test acts on the pair alone. Even if all outside modes are retained the two alternatives have identical conditional exterior in the phase-carrying branch.

The sharp local classical Fisher supremum per attempt is q_d. For any POVM grant branch labels for an upper bound. On the pure branch remove the parallel phase from the derivative, giving squared norm 1/4. For each effect E, Cauchy–Schwarz bounds (p′)²/p by four times its expectation in this perpendicular derivative. Summation gives one (for general outcomes take finite partitions, whose scores are conditional means and approximate the score in L², or use the two-dimensional trace density). Discarding labels cannot increase it by Cauchy–Schwarz. Two compatible counts after a balanced pair rotation at quadrature give probabilities q_d(1±sin(θ−θ₀))/2 for the single-count outcomes and constant remaining probabilities, attaining the bound at θ₀. This is local, with a fixed nominal phase. At quadrature the q score is orthogonal to the θ score since the two derivatives in θ cancel.

For neighbors the ratio to the independent background is 1+r. Repulsion suppresses, attraction enhances and repulsion enhances at distance two. Exact erasure for neighbors requires the nonclustering limit r=−1 in this family. This conclusion compares backgrounds at equal one-body data, without charging their preparation cost.

## LGC3 · PROVED · A stability threshold for arbitrary mixed packets

Let ρ be any trace-one matrix on a finite string of pulses, extended by zero. Include guard cells in the aperture. For each normalized gate w in the train define R by the raw success-click probability minus 1/4 equal to ⟨w,Rw⟩. This is determined by one reconfigurable occupation per attempt via polarization. Conditional on occupation x the added amplitude is projected onto vacant sites and the original occupied projection is weighted by success. Averaging gives

    R_ij=q_|i−j| ρ_ij  (i≠j),     diag R=(2I−K)p/4,
    K_ij=r^|i−j|,   p_i=ρ_ii.

Indeed addition at i clicks i with probability 1/2 and clicks j≠i with probability (1−r^|i−j|)/4. Off-diagonal terms survive only on joint vacancy. Gates extending into vacuum add no signal there.

For the full matrix response in trace norm, a dimension-independent inverse on input differences exists precisely for |r|<1/3. Sufficiency already holds using the input string alone. The diagonal map has inverse norm at most 4/(1−2|r|/(1−|r|)) in ℓ¹ by the geometric series. Diagonal extraction contracts trace norm by phase averaging. Off-diagonal inversion multiplies by four plus a correction on each nonzero diagonal d bounded by 4|r|^|d|/(1−|r|). Each such diagonal extraction contracts trace norm by Fourier averaging conjugations by diag(exp(ijt)), so the corrections sum absolutely for all |r|<1.

For necessity the infinite convolution K has symbol (1−r²)/(1−2r cos t+r²) by geometric summation. Its maximum (1+|r|)/(1−|r|) reaches two at the stated threshold and its minimum is below two. Choose a frequency where it equals two. Restrict cos(jt) to n sites. Applying 2I−K has ℓ¹ residual O_r(1) even including all exterior rows, because each shift by d costs at most 2|d| boundary terms. For t≠0 modulo 2π the sum is bounded by geometric summation and the ℓ¹ mass is order n by summing squares. Subtract its signed sum at one site to enforce zero total at bounded extra cost. For t=0 take two consecutive equal blocks of opposite sign instead. Normalize positive and negative parts separately. The resulting orthogonal diagonal states have response difference O_r(1/n) in trace norm. This rules out uniform stability even with arbitrary single-mode rotations. It does not imply exact finite-string ambiguity or a dimension-free sample bound in the stable regime.

## LGC4 · PROVED · Three compatible counts repair the diagonal

Set a=(1+r)/2, b=1−a. Score only heralded success with both neighbors of j empty. Assign +1 if j clicks and −(b/a)² otherwise, zero elsewhere. Mean score is exactly a² p_j/2. Diagonal events eliminate all input coherences because distinct successful additions to a fixed configuration produce orthogonal number strings. Injection at a neighbor never scores. Injection elsewhere outside the triple leaves the conditional central odds b²/a² given empty neighbors unchanged by Markov factorization, so cancels. Injection at j contributes exactly on the initially empty triple, probability a²/2. This supplies an ℓ¹-stable diagonal response at every finite coupling when combined across sites, and LGC3 supplies the off-diagonals.

Calibration is local. On m independent source-off attempts the adjacent equality frequency estimates a with variance ab/m. For a promised a,b≥δ>0 clip to [δ,1−δ]. If all three-site outcome frequencies and a are accurate within ε then the plug-in population error per site is bounded by (4δ^−2+16δ^−5)ε by differentiating 2P(010)/a²−2b²P(000)/a⁴ with probabilities including success. For n sites, m attempts each plus m calibration, the simultaneous failure probability is at most 2(2n+1)exp(−2mε²) by Hoeffding and union. This prices populations only. No minimality claim for three counters.

## OPEN

Does the stability threshold survive coherent hopping or a positive-energy band constraint? Separate local Gibbs preparation from interactions during propagation. The diagonal Gibbs mixture is classically simulable and supplies no strict contextuality witness.
