# CLOSED · Spectral criterion for uniform passive resolution

## Record check

[916 PCGX1–4](../phase-916-passive-count-criterion/FINAL-MEMO.md) provides the count tomography and product criterion. Its parity cost grew with order. Here the budget is fixed before order. [Search](bibliography/). [Exact interpolation check](checks/nodes.py) and [receipt](experiments/nodes.txt).

## ECXR1 · PROVED · Dichotomy

Let h≥0 be self-adjoint on a separable infinite one-electron space, with the usual fermionic Fock energy H=dΓ(h) (sector sums on their spectral domains, direct sum with square-summable images). Use gauge invariant normal densities with Tr ρH≤E, fixed E>0, as a quadratic form mean. Data are exact laws of every passive bank of at most k modes on fresh copies. Write T for half trace norm distance.

The supremum T between indistinguishable states tends to zero iff every bounded-energy spectral projection of h has finite rank. This holds even requiring faithful densities. It describes ideal identifiability, not statistical sample complexity.

Indeed in the discrete case order eigenvalues with multiplicity. Reconstruct the first k mode marginal from 916 and extend by vacuum. For λ_(k+1)>0 put p=min(1,E/λ_(k+1)). The probability u of nonempty tail is ≤p by H≥λ_(k+1) times that event projector. The normalized vacuum compression differs from ρ by at most √u in T: purify via the spectral expansion, project and normalize, then the two pure states have overlap √(1−u) giving the bound by diagonalizing their two-dimensional difference and contracting under partial trace. The reconstructed extension is the mixture of this compression with weight 1−u and a remaining state with weight u. Thus error ≤√p+p (trivial for p=1), diameter ≤2(√p+p). If the measured marginal has T error ε add ε to reconstruction error. Every effect probability obeys the same error bound. For a split respecting the cutoff, distance to the product of own marginals changes by at most three times reconstruction error by contraction and telescoping. This does not bound a discontinuous yes/no decision.

## ECXR2 · PROVED · Bounded band counterfamily

Suppose an infinite dimensional spectral band [0,L] exists with L>0. Reserve one mode B as a binary flag and let A be its complement. For each k≥1 choose D=4^k other band modes. The construction does not need eigenvectors.

Take nodes x_0=0 and x_i=4^(i−1), 1≤i≤k+1. Set w_i=1/∏_(j≠i)(x_i−x_j), p_i=|w_i|/Σ|w|, s_i=sign(w_i). Then Σ p_i s_i f(x_i)=0 through degree k by extracting the leading coefficient of Lagrange interpolation. The expected node stays bounded independently of k. Indeed for i≥1

    |w_i/w_0| = ∏_(j<i,j≥1) 1/(4^(i−j)−1) × ∏_(j>i) 1/(1−4^(i−j))
               ≤ (9/4) 4^(−i(i−1)/2).

Each inverse product of (1−4^(−d)) costs ≤3/2 since the product is ≥1−Σ4^(−d)=2/3. Hence the mean is ≤C=(9/4)Σ_(i≥1)4^((i−1)−i(i−1)/2)<∞.

On A use the uniform occupation mixture at count x_i in D modes, rest empty. Mix with weights p_i. Under the product null use an independent fair flag. Under the alternative its conditional occupation is (1+s_i)/2. Marginals coincide. Any specified j distinct bank occupations have conditional all-occupied probability (x_i falling j)/(D falling j). Thus all joint moments through k including the flag agree. In any rotated bank the probabilities are polynomials of field degree ≤2k. Diagonal states retain only balanced monomials reducing to at most k occupations, so arbitrary passive mixing cannot help. Yet T=1/2 by reading total count and flag.

To impose faithfulness and any E, set a=min(1/2,E/(4L(C+1))). Use A marginal a times the above mixture plus (1−a) times a faithful gauge invariant density of energy ≤E/4. Such a density follows by assigning independent strictly positive summable occupations in a form-domain basis with Σ p_j ||√h f_j||²≤E/4 and p_j<1 (choose geometric weights divided by one plus the form energy). Use independent flag probability b=a in the null. In the alternative modify only the a component to flag probability b+(b/2)s_i. The common faithful component remains. Equal one-body densities give equal energy ≤E/4+aLC+bL≤E. The signed difference has T=ab/2 independent of k. This proves necessity and separates a product from a nonproduct for one fixed split. In the Fock representation N is factorial as in 916. Consequently even a positive lower band edge cannot replace confinement. Example: multiplication by energy on L²([1,2]). The arbitrary mode access here does not assume exact localization in both time and frequency.

## ECXR3 · PROVED · Exact test versus approximation

For a confined split with one finite-energy flag of energy e and k orthogonal A eigenmodes, use a tracial mixture on those k modes with the rest empty, and sign (−1)^count. This sign is orthogonal to every occupation monomial of degree <k by an unused fair bit. Thus the same flag modulation hides from every k-counter bank (one factor must read the flag). Use the preceding faithful dilution with a=b=min(1/2,E/(4(1+e+Σ λ_j))) in fixed energy units, sum over those k modes. Both states fit the budget and T=a²/2>0. For e>0 one can instead hold b=min(1/2,E/(4e)) fixed, giving T=ab/2, hence Ω_E(k^(−3)) for one-dimensional Dirichlet levels growing quadratically. ECXR1 gives O_E(1/k) there. No exact finite order suffices under a mean cap.

Under a hard spectral cap H≤E on the support, if the sum of the lowest k+1 energies exceeds E there are at most k particles. All higher normal ordered correlations vanish. The lower ones are reconstructed by 916 on every finite bank via subbanks and wedge polarization, hence all finite marginals and the normal state (finite matrix units are strong limits using empty-tail projections). This alternative does not require faithful states. The quantitative confined gap and finite-time detector implementation remain open.
