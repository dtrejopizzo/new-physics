# CLOSED · Exact passive cost of loss information

## Record check
[Design](DESIGN.md), [screen](bibliography/), [1813](../phase-1813-copy-threshold/FINAL-MEMO.md). The trigger is a growing budget of measured modes. The uniform additive deficit and minimal-budget Fisher optimum were added after design. Priority OPEN.

## LF1814A · PROVED · Full experiment
Use the two disjoint m-electron determinants A,B of 1813, m≥2, with diagonal probabilities 1/2 and real off-diagonal x/2 for −1<x<1. This is any chosen diameter of the complex disk by rephasing a rail. Use N independent copies. Choose identical positive compact-band envelopes on orthogonal chiral rails as in CT1813C with a vacuum complement. Gate restriction gives a common squared transmission η strictly between zero and one. Only the normalized accessible packet on each rail carries signal. The result also covers identical subsequent vacuum attenuation. A filled sea mixed into the gate is outside this model.

For one copy, tracing the lost ports kills the coherence unless every electron survives, since any nonempty lost subsets of opposite branches are orthogonal. A proper nonempty subset of j surviving orbitals from either branch has weight η^j (1−η)^(m−j)/2, and vacuum has weight (1−η)^m. The intact vectors (A±B)/√2 have weights η^m(1±x)/2. Thus at zero the score L is ±1 on the intact signs and zero elsewhere (extend by zero off support). For the product state ρ at zero write S for the sum of local scores. Its variance is Nη^m. Every POVM samples through this fixed eigenbasis along the diameter, so conditioning the score bounds Fisher information by this variance.

Measure both outputs of each balanced A_i,B_i rail pair. Exactly m clicks per copy flag survival. On intact copies the sign is the product of output signs, by expanding the two determinants in the same pair order. Thus 2mN simultaneous occupations attain the bound. This concerns one direction, not simultaneous saturation on both axes.

## LF1814B · PROVED · Necessity even with coherent pooling
Allow any fixed passive network with vacuum extensions and k output occupations, including mixing all copies. For k<2mN, its information I at zero satisfies

    Nη^m − I ≥ η^m / (2 (1+2√(η/(1−η)))²).

In particular no sequence at this fixed N and budget approaches equality. This additive gap is uniform in N but does not exclude sublinear loss of information.

Proof. Pull the measured orthonormal modes back to input coordinates. Some unit vector u in the 2mN-dimensional signal space is orthogonal to them. Its annihilator a commutes with all counted occupations by CAR. Let T be the observed conditional score written as a real function of their joint projections, zero on null words. With ||X||ρ²=Tr ρ X*X, conditional variance gives ||S−T||ρ²=Nη^m−I by expanding the square in the eigenbasis. Vacuum extensions are implicit.

Write u as a direct sum of local vectors u_c. On every product eigenword in support, annihilation in copy c either removes an electron from a proper subset without changing score or removes one from an intact sign and resets its score to zero. Different c produce orthogonal charge patterns. An intact sign has one-body matrix I/2 because m≥2. Consequently

    ||[S,a]||ρ² = Σ_c η^m ||u_c||²/2 = η^m/2.

To control right multiplication, put r=η/(1−η). The support is invariant under annihilation. On it B=ρ^(−1/2) a ρ^(1/2) is a sum of local odd operators with fermionic signs. For one copy, adjacent positive eigenweights have upper-to-lower ratio r except the single-to-vacuum ratio r/2. The intact block is scalar at zero. Thus each local B_c is a restriction of annihilation scaled by at most √r on each input charge block, with orthogonal output blocks. Its norm is at most √r ||u_c||. Local support projections are even, so cross anticommutators with adjoints vanish. Hence ||B||² ≤ ||{B,B*}|| ≤ 2r, in particular ||B|| ≤ 2√r. This is a finite support calculation even with infinitely many empty ports. From a√ρ=√ρ B we get ||Xa||ρ ≤ 2√r ||X||ρ by the Hilbert–Schmidt inequality. Also ||aX||ρ ≤ ||X||ρ. Apply both to X=S−T and use [T,a]=0. Squaring proves the claim. Independent recorded random settings preserve the bound by averaging. Within-batch feedback is excluded.

## LF1814C · PROVED · Exact opposite endpoint
With m total counts across any N copies the best directional information at the center is

    (η/(2−η))^m.

Indeed equal vacuum loss commutes with passive mixing by rotating the independent vacuum ports in parallel, with fictitious identical loss on empty extensions. Thus the word distribution is the ideal distribution followed by independent thinning of occupied bits. Before thinning every word has derivative ±c with alternating vacancy signs by CT1813B. The affine dependence holds over the whole diameter since a word cannot connect two copies at order m. Positivity gives every baseline probability at least |c|, hence |c|≤2^(−m). After thinning each derivative has magnitude η^m |c| by tensoring the one-bit signed difference. Each word with j clicks has baseline at least |c| η^j (2−η)^(m−j) by summing over supersets. For nonzero c the Fisher sum is bounded by

    |c| η^(2m) (1/η + 1/(2−η))^m ≤ (η/(2−η))^m.

Zero c is blind. Balanced one-output-per-pair counting on a single copy makes all ideal baselines uniform and |c| maximal. At perfect transmission m counts per copy suffice for full information and the obstruction in B vanishes. At zero transmission all experiments are blind.

## LF1814D · NUMERICAL · Cross-check and open frontier
[Exact word sums](checks/local.py) at η=4/5 for m=2 through 8 reproduce C and compare to A and the conservative B bound in the [output](experiments/local.txt). At m=2 on one copy the ratio of full to minimal information is 36/25. These are ideal local Fisher values, not calibrated finite-sample performance. No claim about the best intermediate budget follows. Next decide whether omitting a fixed positive fraction of modes forces an extensive deficit as N grows. All gates OPEN.
