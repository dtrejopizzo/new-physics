# One shared output, a sharp simulation threshold and a phase record

## Record check

[Design](DESIGN.md), [GQ–GS](REFERENCE-LOSS.md), [GK–GN](MAJORITY.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [screen](bibliography/). The rotation risk test suggested conditioning on the origin of one collected row. The exact mixture below comes from charge selection and one-body isotropy, and holds even without loss. The five-mode readout and nuisance-free ratio estimator were added after finding the obstruction. Priority OPEN.

## AP1827GT · PROVED · Endpoint simulation after recording occupation

Use independent gauge-invariant sources with scalar one-body matrices, including disk sources at every parameter. Collect private orthonormal rows from each site and one shared row s=Σ α_i u_i, with u_i unit local orbitals orthogonal to private rows and Σ|α_i|²=1. Measure occupation of s and preserve both this bit and the residual quantum state. If at most one contributing source has two or more private rows, this instrument's output equals the mixture with probabilities |α_i|² of collecting and counting u_i in that slot. Uniform vacuum loss before counting preserves the identity.

Indeed the two unnormalized conditional states are determined by private monomials multiplied by n_s or 1−n_s. Diagonal terms of n_s give the stated weights. Cross terms contain one creation on one site and one annihilation on another. For local charge balance, at a site with at most one private row the only possible compensating normal-ordered monomial is a single opposite operator on that row. Its contraction vanishes by one-body isotropy. Normal ordering spans the private algebra, proving equality. Thus through four outputs this simulation always holds for that instrument.

### NO-GO for the initial unrestricted interpretation

A draft before the single-occurrence check omitted the occupation measurement. Retracted 2026-12-30. With two private modes r=(a−c)/√2 and b at site one and s mixing u=(a+c)/√2 equally with a fresh independent site, the center expectation of s† r n_b in annihilator notation is η²/(4√2), from the ab branch alone. The equal endpoint mixture gives η²/8. The covariance of n_s with n_b is zero here since ⟨n_u n_b⟩=1/4. The latter covariance therefore does not fix the weight. Instead choose u=√p a+√(1−p)c and r=√(1−p)a−√p c with p=3/4. Then the endpoint covariance difference is η²(p/2−1/4)≠0, forcing weight 1/2, while the nonzero endpoint amplitude η²√(p(1−p))/2 scales by 1/√2. Two or fewer output modes have no such single-occurrence term by isotropy.

## AP1827GU · PROVED · A five-mode phase witness

Take two copies with logical basis ab,ce and density entries ρ₁₀=(x+iy)/2, ρ₀₀=ρ₁₁=1/2. Use

    d=(b₁+e₁)/√2, c=c₁, b=b₂,
    p=(a₂+c₂)/√2, r=(a₂−c₂)/√2, s=(a₁+p)/√2.

Count s,d,b and select a basis on c,r. On the event of three occupied trigger modes and a fourth particle, the unnormalized two-dimensional density in ordered four-particle words (s,d,b,c) and (s,d,b,r) is

    η⁴ [[1/32, −(x+iy)/(16√2)],
        [−(x−iy)/(16√2), 1/16]].

Indeed the c word has only input (ce,ab) with amplitude 1/(2√2) and the r word only (ab,ab) with amplitude −1/2, by expanding the determinant in the displayed order. There are exactly four input particles so all must survive. This is an unconditional submatrix, with no fifth-particle contribution. The [direct check](checks/shared_row.py) uses integer rows, then restores normalization. An exploratory complex check had reversed the off-diagonal convention. The ordered determinants fix the sign.

Replacing s by either endpoint kills one row and hence the coherence. Thus for nonzero phase vector no endpoint mixture reproduces the conditional state, even after counting s. This locates the first possible failure of GT's endpoint description at five total outputs. The conclusion concerns these fixed endpoint channels. It neither excludes general classical simulation nor demonstrates an information advantage over optimized receivers.

### AP1827GV · PROVED · Continuous reconstruction under unknown common loss

Randomize equally and independently between the real and imaginary bases (c±r)/√2 and (c±i r)/√2. Keep the basis label and all outcomes. Count success only on the fourfold event above. Conditional on success, assign sign + to the minus port for the real basis and to the plus port for the imaginary basis. The signed means are a x and a y respectively with a=2√2/3. The success probability P=3η⁴/32 is independent of basis and disk point. Thus the full disk is identifiable for η>0 using compatible counts within each setting. This is repeated-copy reconstruction with a randomized basis.

For n independent pools with K successes, sum the signed coordinate unit vectors of successes multiplied by 2/a, divide by K+1 and project onto the disk. No efficiency estimate is required. Given K each summand has mean θ and squared norm 4/a²=9/2. Squared bias plus trace variance is at most (9/2)/(K+1), including K=0. Projection cannot increase loss. Integrating the binomial generating function gives

    sup E ||θhat−θ||² ≤ (9/2)[1−(1−P)^(n+1)]/[(n+1)P].

At η=4/5 and n=50000 pools (100000 source copies) the bound is below 625/266672. This ideal calculation assumes trusted mode phases and common independent transmission, no dark counts, no interacting bath or bandwidth charge. It does not pass the hardware gate. [Arithmetic](experiments/shared_row.txt).

## AP1827GW · PROVED · Unrestricted decoding near one fractional row

Use the two-site CS coordinates of GS. Round all but one of the missed mixing angles to 0 or π/2. Equivalently the retained plane consists of k−1 private modes and a shared row, including endpoint limits. No measurement of that row is imposed here.

If one site has three private modes, give the receiver the four local modes there and the private and participating modes on the other site before mixing. Discarding the unused splitter output recovers the actual experiment, hence by [1819](../phase-1819-shared-disk/FINAL-MEMO.md) and additivity the bank W is at most 1 at k=4 (3+0 private) and 1+25/72=97/72 at k=5 (3+1 private). A purely local four-mode plane is included by designating one mode as shared with zero opposite weight. Otherwise at most two private modes per site leave at least one entirely omitted local orbital on each site and GR applies.

The following sufficient radii use Euclidean distance in radians from the chosen rounded angle list. For three private modes the strict affine exclusion holds through 2/125 at k=4 and 7/1000 at k=5. The [GQ](REFERENCE-LOSS.md) loss-root displacement squared is at most 12 times squared distance, by the same disjoint exchange calculation as GS for any number of pairs. With target T=5k/18 and nominal upper bound w, the check verifies T−w−e²>0 and (T−w−e²)²>4(2−T)e² for this squared displacement e². For the other private allocations use GR's gaps with the GS radii 3/2000 and 1/250. All apply to arbitrary retained measurements. They do not use GT's restricted simulation.

OPEN. With several shared rows the cross terms need not vanish. Test the conditional coherences of simultaneous shared occupations and the corresponding full quantum output separately.
