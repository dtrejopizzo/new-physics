# CLOSED · Local copy interference

## Record check

See [search limitations](bibliography/). HC1282D required coherent exchange. Here change the physical encoding and restrict readout to disjoint copy mixers. All results DERIVED. Priority OPEN.

## LC1283A · PROVED · Local contrast readout

Prepare the two-run label j+bL directly as an internal j factor times L dual-rail electrons all in rail b, L≥2. The generator counts j plus occupied upper rails. This assumes preparation of that encoding. No free conversion from a unary packet is claimed. Take two independent tags with identical density
[(1,z),(conj z,1)]/2 in the logical basis, |z|≤1, independent of internal factors. Use disjoint orthogonal modes, for example normalized indicators of a common positive energy band above the sea in 4L distinct chiral channels. These wave packets extend outside any finite time aperture.

Group corresponding modes across copies into n=2L pairs. Order by pair then copy. In the four-string code P, equal tags 00 and 11 have every pair empty or double. Opposite tags A=01,B=10 have every pair singly occupied and are bitwise complements. From copy order to pair order their relative sign is (−1)^L since exchanging the two disjoint L-element occupied lists takes L² transpositions. Thus the pair-ordered density has entry ρ_AB=(−1)^L v/4 with v=|z|².

In each single sector label the A choice 0 and B choice 1. Measure X(t) mapping 0 to exp(it) times 1 and conversely with conjugate phase. Hopping with axis X(t−π/2) and area π/4 followed by occupation difference implements this since i X(t−π/2) Z=X(t). These even pair operations commute across pairs, conserve each rail total and act as ordinary qubit rotations by adjacent CAR ordering. Add Lπ to one axis to correct the sign. Score invalid pairs zero. The product flips A and B, so at t=0 probabilities for ±1 are (1±v)/4 and zero has mass 1/2. A shared random pure phase reproduces v=1 with individually dephased tags. Independence matters for interpretation.

## LC1283B · PROVED · Leakage witness

Sample t=πk/n uniformly for k=0,...,n−1 and multiply the product by (−1)^k. A single-sector string of weight h flips with phase (−1)^L exp(i(n−2h)t). Summing roots of unity retains only h=0,n. The mean is exactly 2(−1)^L Re ρ_AB for any input. Measure leakage λ outside P separately by direct counting on the same ensemble.

For any mixture of Bogoliubov Fock states the absolute mean is ≤λ. This null includes mixed even quasifree states with pairing. Indeed orthogonal skew normal form of the Majorana covariance splits it into two-dimensional blocks. Independent occupations matching each block reproduce every Majorana monomial by Wick factorization, hence the density since the monomials span.

For a pure component ψ with amplitudes c, the ordinary tensor operator
Λ=Σ_i (a_i ⊗ a_i† + a_i† ⊗ a_i)
annihilates ψ⊗ψ. It kills occupation squares and is invariant under simultaneous Bogoliubov transformations as half the sum of Majorana tensor squares. Take its matrix element against A and B each toggled at bit i. For every j exactly one exchange contributes since these strings are complementary. The j=i term is ±c_A c_B. Each other term is up to sign the product at A and B each toggled at i,j. These strings are outside P by minimum code distance 2L and all distinct since A,B have distance 4L>4. Triangle inequality and twice-product bounded by sum of squares give 2|c_A c_B|≤λ. Average by convexity. Arbitrarily correlated occupation-diagonal sources give zero contrast under these trusted controls.

## LC1283C · PROVED · Local classical control

Give Bob one pair and Alice all others. On opposite tags Alice chooses Z on one pair or the product X on hers with the sign correction. Bob chooses (Z±uX)/√(1+u²), u≥0 fixed in advance, by a rotation about Y of signed half polar angle followed by counting. Assign +1 locally on any invalid local sector. Pair totals are preserved so coherences across patterns never contribute. Equal tags contribute +1 to every correlator. Conditional on opposite tags ZZ has mean one, XX (logical product corrected) has mean v and mixed terms vanish by orthogonality. Thus the unconditional CHSH sum with signs +++− is

S=1+(1+uv)/√(1+u²).

Choosing u=v gives 1+√(1+v²) by Cauchy–Schwarz, optimal within this family. For the pure benchmark fix u=1. Local responses with setting-independent shared randomness obey S≤2 since for fixed binary responses exactly one of Bob's sum and difference is ±2. All trials count. This requires independent settings and isolation of the parties. A single setting always admits a classical joint table. The Gaussian test and locality test have different nulls. Resource entanglement is supplied by the encoding.

## LC1283D · PROVED · Conditional budget

In units of angular frequency use parallel hopping envelopes (2a/τ) sin²(πt/τ) on [0,τ] with axis chosen for sign, 0≤a≤π/2. Integration gives area a, peak 2a/τ and maximum slope 2πa/τ². This prices abstract rotations only. Integrated operator norm errors summed over pairs bound the output TV error by integrating the derivative of ideal inverse times actual evolution and using pure-state trace distance ≤ vector distance on a purification. Add classical readout TV by triangle inequality.

Assume independent trials and TV error ≤.01 per setting from the ideal distributions. For v=1 the observed expected S is at least 1+√2−.08. With uniform independent settings score 4(−1)^(xy) times the outcome product. Test above 2.16 in 8000 trials. Both local false positive and benchmark miss have margin ≥.16 (locality applies to actual outputs). For the Gaussian test subtract a separate leakage indicator from each randomized score. Under trusted error bounds for both hypotheses the null mean is ≤.03 and benchmark ≥.47. Test above .25 in 600 independent two-trial blocks. For ranges 8 and 3 respectively each one-sided error is below 1/400 by Hoeffding as checked in [arithmetic](checks/local.py). Total 9200 copy pairs or 18400 preparations excluding calibration.

## OPEN

Bound aperture, source and calibration errors for actual continuous packets. The assumed TV budget is unverified. Neither test recovers the missing phase angle or demonstrates an interacting-channel advantage.
