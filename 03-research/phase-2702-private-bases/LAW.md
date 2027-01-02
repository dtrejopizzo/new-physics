# Hidden-axis protection at arbitrary half filling
## Record check
[Sources](bibliography/), [known direction](../phase-2701-protected-basis/LAW.md), [continuum loader](../phase-2699-priced-loader/LAW.md). Reopen PB2701F with an unknown orbital and private control. All priority pending.

## PR2702A · CONDITIONAL · Game
On m particles in n=2m modes, m≥1, take the product of Majoranas of an orthonormal basis multiplied by i^m to make it a Hermitian involution G (the overall sign is immaterial). It interchanges complementary occupation patterns, so it preserves half filling and is traceless. Compare states with difference proportional to G, including any chord of the four-mode disk with its direction specified for testing. One uniformly randomized phase acts on one arbitrary unit orbital. The adversary knows the design but selects its orbital before seeing the fresh random setting. The tester knows the setting, not the orbital. Optimize the guaranteed signed difference in acceptance probabilities divided by the input trace distance, over passive randomized encodings on these n modes and arbitrary final effects. No spare storage, parallel reference or pre-noise interaction. This is a single-use minimax contrast, not the norm computed after disclosing the axis.

## PR2702B · PROVED · Averaged channel
Write J for conjugation in the Majorana basis. As in PB2701B, G n_u G=I−n_{Ju}. For an isotropic unit vector u, E n_u=I/2 on half filling. In these coordinates
E[u_i conj(u_j) conj(u_k) u_l]=(δij δkl+δik δjl)/(n(n+1)).
Indeed normalized independent circular complex Gaussians are invariant under unitary mixing. Phase invariance kills unmatched indices. If equal-index and distinct paired moments are A,B, mixing the first two coordinates equally gives A=(2A+4B)/4. Squaring the unit norm gives nA+n(n−1)B=1.

With Eij=a_i†a_j, this yields E[n_u n_{Ju}]=(N²+Σ Eij Eij)/(n(n+1))=(N²+N)/(n(n+1)), since off-diagonal squares vanish. For P=n_u the uniform phase channel is Φ_u(G)=G−PG−GP+2PGP. Using PGP=P(I−n_{Ju})G gives
E Φ_u(G) = [1−2m(m+1)/(n(n+1))]G = m/(2m+1) G.
This identity needs just the displayed moments including their contractions.

## PR2702C · PROVED · Exact minimax value
For the upper bound average the adversarial orbital isotropically. Conditional on every encoding, the decoded orbital is still isotropic. Any labeled effect can be pulled back through that encoding. B then bounds its average signed contrast by m/(2m+1), by diagonalizing the difference and projecting on its positive part. Some fixed axis does no better for that strategy. Conversely randomize the decoded orbital by D's construction below and use the same positive projection in decoded coordinates. B holds for every adversarial orbital after averaging the setting. Thus the exact value is m/(2m+1). For four modes this is 2/5 simultaneously on the whole disk at channel level, since the identity is fixed. The final effect for maximal binary contrast may depend on the chord.

## PR2702D · PROVED · Finite ensemble
Implement the following product as the inverse of the randomly chosen encoding, applied here to an arbitrary unit orbital in physical coordinates. Apply independent uniform fourth-root phases. With probability n/(n+1) mix by the normalized discrete Fourier matrix, otherwise leave unchanged. Apply a uniform permutation and a fresh independent fourth-root phase mask. All are passive. If p=Σ|u_i|⁴, each Fourier output has expected fourth power (2−p)/n² by pairing the two conjugated with the two unconjugated indices, subtracting the duplicated diagonal. The mixed expected sum is p/(n+1)+(2−p)/(n+1)=2/(n+1). Permutation equalizes the diagonal and distinct paired moments separately. The last mask removes all unpaired terms. This gives precisely B, also in a rotated basis since the moment tensors are invariant. The Fourier matrix is unitary by the geometric sum. No continuously random controls are required.

## PR2702E · PROVED · Decoder tolerance and continuum
If the passive decoder differs in one-particle operator norm by at most d per setting, telescoping on the m-fold tensor power and restricting to its antisymmetric part bounds the sector error by md. Conjugation changes the trace norm of the difference operator's image by at most 2md times the original norm (apply trace contraction before decoding). The fixed tester therefore retains at least m/(2m+1)−2md of the input distance.

For the [LS2700](../phase-2700-loader-stability/LAW.md) loader rotate the coupling vector by each encoding, leaving its norm and slew unchanged. Assume changing the setting does not reveal it to the environment before the axis is fixed. The ideal attenuated two-electron difference is t² times the disk difference with t=.912. Other sectors cancel. The stored trace norm error per input is ≤.0011 uniformly even at physical unit radius by the scalar one-body argument. For opposite unit points this costs ≤.0011 in acceptance contrast. By linearity along chords the same relative loss applies to arbitrary chords if implementations are input independent. At d=.01 the retained fraction relative to the incident disk is at least t²(.4−.04)−.0011>.298. This concerns stored distinguishability, before final bit loss. The finite ensemble needs additional passive switching, whose duration is unpriced.

For continuous reconstruction in the ideal decoded disk, averaging settings leaves the two axes with means .4v_j, or .4t²v_j after attenuation with observables extended by zero outside two particles. Independent equal allocation and division by .4t² give squared risk ≤4/[N(.4t²)²] for even N with known orientation and ideal projective readout, by bounded variance. This remains valid for fresh exogenous axes. It does not transfer the previous 100000-slot noisy risk gap.

## PR2702F · NO-GO · Setting leakage
If the adversary sees the encoding first, choose the encoded first basis orbital. In decoded coordinates every complementary matrix unit joins opposite occupations of that orbital and is erased. The guaranteed contrast is zero for that game including the original disk. This also rules out any deterministic passive basis for a completely unknown orbital. It does not apply to a finite known list of candidate axes.

## PR2702G · NUMERICAL · Controls
[Checks](checks/control.py), [output](experiments/control.txt). Exact four-mode phase enumeration for representative inputs and consistency checks of the general constants.
