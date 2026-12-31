# Rare delivery with a retained local record

## Record check

[Design](DESIGN.md), [JZ](FILTER-GAIN.md), [KJ](COLD-EDGE.md), [JK](ONLINE-PAIR.md), [screen](bibliography/). Reopen 297 by changing the first instrument. The rare-delivery limit and test widths were chosen during analysis. Priority OPEN.

## AP1827KL · PROVED · Sharp leading one-way law

Condition on a first equatorial disk qubit of fixed slope L>0. The second independent qubit has revealed slope k≥0 drawn independently after the first operation, with J=E k>0 and B=E k² finite. The first station has an unrestricted instrument and classical message. With independent probability R its residual quantum memory is delivered intact, otherwise only the classical message survives. The first station does not know the delivery flag. Allow arbitrary late POVMs. At the disk center the optimal trace exceeds L²+B by

    R² J²/4 + O(R³) as R decreases to zero.

For the converse fix a first message of nonzero central probability. Normalize its first effect to trace one, denoting it by A. Rotate axes to give A transverse mean (r,0), r≥0, and put δ=√(1−r²). On failure the conditional contribution including the message is at most L²r²+k². On success the overall effects on the two inputs sum to the first effect tensor identity. Thus their trace-normalized ensemble with conditional central weights has mean A tensor I/2. Refine to pure vectors by convexity. This argument also covers general message spaces by using trace densities.

Write each vector as |+X⟩u+|−X⟩v with phases making first Y real off-diagonal. Let x,y be its second-qubit transverse means. Then E x=E y=0, E vu*=0 and E||v||²=β=(1−r)/2. The first X correlation with x is at most 2β since its value is 1−2||v||². Set y₀=⟨u,Yu⟩/||u||² (zero for u=0). Replacing y by y₀ in the first Y correlation costs at most 2β. The remaining correlation equals

    2 Re E ⟨u,(y₀ I−Y/2)v⟩ ≤ √(β(1−β)) = δ/2,

since the subtracted operator has zero average cross term and ||(y₀ I−Y/2)u||=||u||/2. Each marginal squared transverse mean is at most one. Expanding the squared joint score therefore bounds excess by

    R L J δ − [(1−R)L²−4R L J] δ²,

using β≤δ²/2. For positive bracket the maximum is at most (RLJ)² divided by four times that bracket. This holds uniformly over messages.

For attainment take the two first Kraus operators √[(I±rX)/2], retaining the sign and the postmeasurement qubit. For the minus branch rotate both qubits by π about Z and relabel coordinates. In the plus branch the central memory Bloch vector is (r,0), conditional derivatives along X,Y are Lδ²,Lδ and the sign score is (rL,0). Allow optional isotropic memory depolarization of visibility t on delivery. On failure measure the second qubit locally. On delivery measure in the four orthonormal vectors

    (|+X⟩|s_j⟩ + ε_j |−X⟩ Y|s_j⟩)/√2,

where j=X,Y, s=±1 labels the second eigenstate, ε_X=−1, ε_Y=1. Orthogonality follows from Y²=I and opposite signs across bases. The conditional probabilities at center are 1/4. Contraction gives full scores (rL+s k tr,0) for X and (rL,s(k+tδL)) for Y. Hence excess is exactly

    −L²δ² + R[JtLδ + (t²L²δ²−B(1−t²r²))/2].

For t=1 choose δ=R J/(2L) for sufficiently small R. This matches the upper leading coefficient. Randomizing the common axes restores isotropy. Noise with 1−t=o(R) preserves the leading term by this formula and data processing. No assertion is made for fixed nonzero noise in the rare limit.

## AP1827KM · CONDITIONAL · Normal continuum realization

Use JP real mirrored log rows on the sharp sea with η=.8. Then p=q=.4 by Fourier symmetry. Trigger on odd first charge, of mass H=.48. Use the weak instrument before teleporting the residual qubit via the odd resource. On odd match the JV Pauli correction (with local basis change for the singlet) gives t=2z/W with W=2z+4de, d=.16−z and e=.2+d. Otherwise retain the sign. Independently discard delivery with probability 1−s, announced only later. The conditional delivery probability R=sW/H is parameter independent. On rejection ignore other records. Use local measurement on inactive first sectors and outside the trigger.

The [certificate](checks/weak_record.py) uses JP's lower z and lower visibility, positive delivery increment and JK slope bounds. [Receipt](experiments/weak_record.txt). At log width 192 with s=1 the relative gain exceeds 1.567 percent. At width 512 with s=1/4 it exceeds 0.0989 percent. In the latter case a full sacrifice on initiation cannot help even with perfect delivery visibility: the conditional chance is ≤1/4 and JM caps the incremental trace by 2L² on delivery. Thus local fallback after initiation matters. Taking width 1/s as s decreases to zero gives 1−t=O(s²) by JP and R/s tending to 2/3. The odd matched state is a Werner pair and the unmatched later even block has an independent maximally mixed early odd rail by line symmetry. With complete discard on extra erasure this is simulable by an ideal flagged quantum link sending the first odd half's purification partner on success, followed by local noise. Thus KL applies to this conditional branch. The widths demand extreme controls and do not meet KJ's response limits.

## Alignment decision

This is a conditional two-signal result. It does not resolve the cold bounded-control arbitrary instrument comparison, asymmetric pooling, or a Grand Goal gate. Park the detector branch. Return to the original [phase criterion](README.md) and test the unresolved asymmetric contractions against the corrected full simultaneous score before further receiver variants.
