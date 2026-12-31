# CLOSED · Local charge costs information even with unlimited memory
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1497-3. Keep its g range and t=.4√g. First impose exactly two electrons on the four transmitted modes of each aperture (support condition, not just mean). Allow entanglement across all uses, noiseless memories, arbitrary adaptive strategies, and even extra reference modes. Baths are fresh. The lower bound uses the product tracial-effective subfamily of 1496 B. This supplies a converse for every block length in the local charge class. The aggregate-charge comparisons below were added after design.

## CS1498A · PROVED · One resource state per aperture
On this subfamily degree-k Majorana products contract by t^(k/2), so the channel commutes with every orbital unitary. Restrict inputs to the six-dimensional two-electron space. The finite group of signed permutations acts irreducibly there: sign averaging removes off-diagonals between distinct subsets and permutations average the diagonal. Thus averaging conjugations maps any matrix to its normalized trace times identity.

Let Φ be the normalized maximally entangled vector in two copies of the six-space in occupation coordinates. Use as resource the state obtained by passing the second register through the channel. On the incoming register and the first resource register measure the orbit of Φ under group action on the incoming side, each projector weighted by 36/group size. Completeness follows from the preceding average. Contracting a vector with the bra of that orbit element leaves the inverse group rotation of the input divided by six on the second register before the channel. Apply the corresponding forward rotation after the channel by covariance. This simulates the channel, including on entangled inputs, with operations independent of t. The input charge is even and fixed, so the six-space uses ordinary matrix tensor products; the resource output is block diagonal in charge. Replacing every use in an adaptive protocol gives a parameter-independent processing of N resource states.

## CS1498B · PROVED · Commuting resource spectrum
Write p=(1+t)/2, q=1−p. In the sign simulation of 1496 B each Majorana sign has mean √t. On the even algebra a given pattern of negative signs acts by conjugation with the product of the corresponding Majoranas (the total parity factor acts trivially). Group signs by orbital. A single negative flips that occupation with probability q; neither or both give no flip with probability p. These choices are independent between orbitals. Conditional on a flip, the two possible Majoranas are equally likely and differ by the local occupation parity up to phase. Their average kills coherence between different input bits there. Conditional on no flip the relative phase mean between different input bits is √t/p by subtracting the two probabilities and dividing by p.

For clarity, the input subset S and output subset S xor D identify the flip set D in the joint computational basis. For fixed D and fixed pattern on D in S the fermion ordering signs of the chosen flips are a fixed diagonal change of basis independent of t: order the products by orbital and take the first Majorana as the standard flip; all other choices differ by local parity and global scalar phases. The surviving words on the remaining m=4−|D| sites have weight k=2−|S intersect D|. In this block the resource matrix, after that basis change, has entries

    p^m q^|D| / 6 times z^(distance/2),     z=t/p²,

where distance is Hamming distance between remaining words. Thus D has independent flip bits, and given D the pattern on D is distributed as the restriction of a uniform two-subset, independently of t.

After removing the prefactor the nontrivial spectra, with multiplicities, are:

* No flip, weight two on four sites: 1+4z+z² (1), 1−z² (3), (1−z)² (2). Indeed the matrix is (1−z)I+z times the all-ones matrix plus (z²−z) times complementation. Split into constants, complement-odd and remaining complement-even vectors.
* One flip: on the three remaining words the off-diagonal is z, giving 1+2z (1), 1−z (2).
* Two flips with one occupied flipped site: 1+z (1), 1−z (1). This case occurs with conditional probability 4/6.
* All other blocks have one word.

All bases are independent of t. Thus the resource is equivalent to the classical eigenlabel experiment on this path. The information in D is 4/(1−t²). For each listed nontrivial spectrum of dimension d, add

    weight · (dz/dt)² Σ_j multiplicity_j (λ'_j(z))² / (d λ_j(z)),

with respective weights p⁴, 4qp³ and 4q²p², by conditioning on the parameter-independent pattern given D. Here dz/dt=(1−t)/(2p³). The [exact evaluation](experiments/) at g=1 gives J_t=2424848500/317208549. Since dt/dg=1/5 there, applying the interior squared-cosine prior bound of 1495 C to these iid classical labels, then approaching the endpoint, yields

    liminf N R_N ≥ 317208549/96993940 > 3.27 > 3.

This is a strict asymptotic separation from the unrestricted protected experiment of 1496. It is not an exact constant for the restricted class or a finite minimax risk comparison. The restriction to local charge matters even when an additional memory is permitted.

## CS1498C · PROVED · Global charge alone permits the fresh price
Instead allow exactly 2N electrons over M=4N transmitted modes in total. Select a uniform balanced occupation mask across the run and use the agreement signs Y_i of 1497 A. Conditional on the bath words and mask signs s_i=±1, these are independent with mean t+s_i h_i for h_i=t(1+2B_i)−1, by the two possible conditional count laws. The signs have mean zero and distinct pair product expectation −1/(M−1) by squaring their zero sum. Hence for their empirical agreement mean T,

    E T=t,    Var T ≤ (1−t²)/M + 1/[M(M−1)].

Indeed the off-diagonal sum conditionally on the bath is [Σ h_i²−(Σ h_i)²]/(M−1) before dividing by M². To justify squaring T, the fourth central moment under independent fair mask bits is O(M^−2) uniformly by expanding the fourth power of independent bounded centered agreements. Conditioning on exact balance costs at most O(√M): the binomial mass within √M of the mean is ≥3/4 by Chebyshev and the central mass is maximal. Thus the fourth moment is O(M^−3/2) under balance, and Cauchy–Schwarz gives absolute third moment O(M^−5/4). Squaring T and dividing by .4² therefore gives limsup N R_N ≤21/4 since t²(1−t²) increases throughout the interval.

For any single Slater determinant on these M modes, even delocalized in time, a global orbital rotation maps it to a word. The product tracial-effective channel is covariant under this rotation, so the rotated output reduces to M independent agreement bits of mean t. A classical mixture with its choice disclosed cannot improve that information. The 1497 prior argument gives the matching lower bound 21/4 for nonadaptive global Slater preparations including mixtures. No protected reference is used.

## Decision
Neither time-delocalized Slater inputs nor arbitrary entanglement at exactly two electrons per aperture can attain the protected asymptotic price. The remaining candidate must evade both restrictions, for instance a non-Slater state with coherent local charge fluctuations and sharp aggregate charge. For general aggregate-charge inputs the bounds are still 3 and 21/4 by 1496 and C. Next analyze the growing charge slice without extrapolating a four-mode gap. Priority and hardware gates remain open.
