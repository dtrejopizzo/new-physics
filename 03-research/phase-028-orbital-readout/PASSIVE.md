# What a passive counter cannot certify about a new internal label

## Record check

12 December 2026. Read [design](DESIGN.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [the route register](../../05-meta-and-planning/ROUTES-INDEX.md) through 027-27 and [the orbital and spin counterexample WM4](../phase-027-memory-witness/MOTION.md). Searches covered partial distinguishability, spin-insensitive ports, HOM, passive scattering, energy-resolved counting, hidden labels, reference overlap and charge tests. [The source comparison](bibliography/) identifies earlier exchange and symmetry formulas. The change from 027-18 and 027-21 is a restriction to the actual one-body network and counter algebra. In particular a stationary measurement of **total** energy followed by an arbitrary instrument within its degeneracies is a larger resource.

## GD1 · PROVED · A symmetry of the complete record

Use one isolated incoming signal port, positive energies u in units $h/T$, orbital space $L^2(du)$ and an internal Hilbert space K of dimension d, possibly countably infinite. Include any port degeneracy in the path space. The excess sector is the antisymmetric Fock space. A filled zero-temperature sea below the edge is invariant under the one-particle scattering, with no holes or interactions. Work in the excess representation, so no determinant over an infinite filled sea is required. A depleted band with the same channel law gives the same argument. The incoming densities of signal and references are independent before antisymmetrization. The port separation gives the canonical isometric tensor embedding with a fixed order of creation.

Allow finite networks with arbitrary measurable elastic one-body scatterers $U(u)\otimes I_K$ on paths and any independent accessory ports with possibly entangled states of finite **mean** excess number n. Count occupations of output paths, optionally in arbitrary energy sets, summed over internal labels. All labels at a given energy see the same scatterers and counters. Joint records, random choices, detector noise depending only on the outputs and guesses for missing records are allowed. A branch of a sequence of such passive maps and spectral number projections shares the symmetry below, as does a destructive count with the discarded subsystem unavailable. Independent references for later steps may be included in the initial space. For feedforward require the same uniform finite resource budget in this representation. Time stamps, coherent operations between different energies, spin-resolved readout and adaptive injection of uncounted references are outside this model.

Every effective decision effect commutes with applying the same measurable $W(u)\in U(K)$ to each port at energy u. Indeed the one-particle transformations commute pointwise, and every output number projection is invariant. Second quantization preserves these facts. So do products of the conditional Kraus projections, pullback, summation and partial trace of discarded ports in the covariant construction. Bounded effects on all number sectors follow by direct sum. A unitary on the signal label **alone** need not be a symmetry in the presence of a reference occupying that label.

## GD2 · PROVED · A coverage budget and an invisible delay

Let $Q(\psi,a)$ be the probability of the designated rejection with a normalized orbital and internal vector a. Write $N_a$ for reference occupation in that internal ray and $c_a=\Pr(N_a\ge1)$. For arbitrary spectral phase $\theta(u)$,
$$
 |Q(e^{i\theta}\psi,a)-Q(\psi,a)|\ \le\ c_a \ \le\ \langle N_a\rangle .
$$
First dephase in **total** occupation of a by a common constant phase. Since the signal has occupation one there, this simply dephases the reference in $N_a$, even if its number started indefinite. In the zero block, the transformation multiplying a by $e^{i\theta(u)}$ leaves the entire reference unchanged. GD1 gives identical probabilities for every event in the two trials. The residual blocks have combined weight $c_a$, proving the claim in total variation. The bound is linear in covered weight, with no square-root penalty from coherent reference preparations. Conditioning on a common random seed and averaging gives the same inequality with averaged coverage.

Take the [WM1 packet](../phase-027-memory-witness/MOTION.md) and $\theta(u)=2\pi u$. This delay by $T=100$ ps produces an orthogonal orbital by integrating the cosine squared. More generally on a nonatomic distribution a phase flip on a set of probability one half works. Define $\alpha$ as worst target rejection and $\beta$ as least rejection on the orthogonal orbital space, allowing correlations with K. For any d orthonormal labels, $\sum_a c_a\le n$. Consequently
$$
 \beta-\alpha\le\min(1,n/d).
$$
Equality at zero advantage is attained by a coin in the limit of arbitrary internal multiplicity. No finite-mean strategy has a positive uniform advantage in that model. At fixed d matching the WM1 effect to norm error $\delta$ needs $n\ge d(1/2-2\delta)$. If even one label is absent from the references, the two input laws on that label coincide exactly. The same proof bounds arbitrary independent random readouts and applies to the alternative empty lattice band below, however complicated its path optics. The unobserved label is a test input, without a claim that nature supplies an extra spin.

## GD3 · PROVED · Below full coverage even a dark target is costly

Now take known finite d and a hard cap $r<d$ on the number of references. Let $E$ be the joint effect before attaching the reference. For any normalized target $\phi$ and any orbital $\psi=e^{i\theta}\phi$,
$$
 \max_j Q(\psi,j)\le \frac{d(r+1)}{d-r}\,\alpha .
$$
Here j can be any member of any fixed orthonormal label basis. A stronger averaged result for a common sequence of long delays is in [the finite alphabet calculation](KNOWN.md).

**Proof.** With a basis input j, dephase the reference in its vector of label occupations using GD1. In each resulting sector at least $d-r$ labels k are absent. For a normalized pure vector $\xi$ there and an absent k, the bounded operator on this total-number sector
$$
 B_{jk}=d\Gamma\big(e^{i\theta(u)}|j\rangle\langle k|\big)
$$
commutes with $E$ and $\sqrt E$ by differentiating the real and imaginary self-adjoint generators of GD1. On a state with total k occupation one, its norm as a map is at most $\sqrt{r+1}$. In first quantization sum the contributions from at most $r+1$ tensor slots and use Cauchy–Schwarz. The sum of squared norms before addition equals the k occupation. This proof also covers $j=k$. On $a^\dagger_{\rm sig}(\phi,k)\xi$ only the signal changes. Moving B through $\sqrt E$, which preserves the k occupation, gives
$$
 Q_\xi(\psi,j)\le(r+1)Q_\xi(\phi,k).
$$
Average over the absent k, enlarge the nonnegative numerator sum to all d labels and use the denominator $d-r$. Now average reference sectors and pure decompositions. Each term on the right averages to its original probability because dephasing is harmless for the corresponding basis input. This proves the inequality. With $\alpha=0$ it annihilates every phase-modulated target times every internal vector. Linear combinations of phases contain all bounded multipliers, dense on the essential support of $\phi$ in the weighted representation. Positivity then makes the effective rejection effect vanish on that whole band, including entangled inputs.

## GD4 · NO-GO · Physical reading

For an internal basis not exhausted by the reference preparations, a stationary single-particle splitter and even ideal counters cannot implement the positive uniform orbital test of 027 on the unmatched label. An external clock enabling coherent one-particle energy mixing would change GD1. So would a number-conserving two-particle collision that redistributes individual energies. The following [finite interaction](COLLISION.md) uses the latter change. A spin label, delay and independent comparison copy suffice for the mathematical counterexamples. No constituent inference follows.
