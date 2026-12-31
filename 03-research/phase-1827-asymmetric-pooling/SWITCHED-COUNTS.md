# Five retained modes with feedforward and a finite disk-risk separation

## Record check

[Design](DESIGN.md), [HC–HE](DUAL-FLAGS.md), [GX–HA](FIVE-RISK.md), [GK](MAJORITY.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [screen](bibliography/). The original plan allowed flag and partner mixing. A simpler change within the retained space already separates the risks. Keep the two flags, align the two longitudinal directions and switch a passive count basis on the flag record. The second switch, calibration width and prior were chosen after analysis. No optimality of the switches or priority claim is made.

## Experiment and comparison

There are n=50000 independent pairs of the common two-electron disk source. Each pair has five retained modes, common stationary independent transmission η in [.7999,.8001], and trusted rotations. Loss is squared Euclidean error on the entire closed disk. In the independent comparison each source has its own passive collection plane, with at most five modes in total per pair. Planes may depend on past classical records but are fixed before reading that pair. Allow an arbitrary joint POVM within the pair, unlimited classical memory and arbitrary final estimation. No quantum memory crosses pairs on either side. Collection adapted within a pair, flexible budgets and coherent decoding across pairs are outside the converse.

## AP1827HF · PROVED · An explicit readout without inter-pair quantum storage

Use HC's balanced flags with identical longitudinal axes. Choose local partner bases A,C on the first source and B,D on the second so the equatorial disk becomes the real Bloch plane with x longitudinal and y off-diagonal (a qubit rotation taking Pauli X,Y to Z,X). Retain s=(A+B)/√2, c=C, r=D and the two flags. At any η write u=η/2, j=u². The independent flag coefficients v,t are 1 on detection and −u/(1−u) otherwise, with detection probability u. As in HC, conditional on a flag, the partner has vacuum mass 1−η and single-particle matrix u times

    [1+v x,  v y]
    [v y,  1−v x],

and likewise for t. These are conditional likelihoods, so the hardware only needs the bits.

* Equal bits. Put p=(c+r)/√2 and m=(c−r)/√2. Count (s±p)/√2 and m.
* Unequal bits. Label the detected site first by swapping c,r if needed. Count (s±r)/√2 and c.

Save all outcomes, including vacuum. The two flags must be available before the remaining three modes are measured. Number-preserving rotations and counts suffice in the ideal rail model. The required delay, losses during storage and switching speeds remain unpriced.

### Likelihood and reproducibility

For any three orthonormal readout rows R on A,C,B,D, the one-body means are the diagonal of R times the direct sum of the two single matrices times R*. For each distinct row pair form the four coefficients

    w_ik = R₁ᵢ R₂ₖ − R₁ₖ R₂ᵢ,     i in {A,C}, k in {B,D}.

The coincidence is the quadratic form on w of the tensor product of the single matrices (all rows here are real). This follows by two fermionic annihilations. There are at most two partners, hence subtract incident coincidences from means for exclusive singles, and subtract the sum of means from one and add the coincidences for vacuum. Multiply by the flag probabilities. This specifies every likelihood without inversion.

Let p_o be the nominal probability of outcome o at zero, and d_o its gradient at η₀=4/5. Write s_o=d_o/p_o for the score, ignoring identically impossible cells. At zero, the conditional Fisher traces for two detections, neither, and one detection respectively are

    667/375,   2668/3375,   6997/6750.

For example at two detections, in the order vacuum, m alone, both switched ports, minus alone, plus alone, minus with m, plus with m, the null probabilities are .12,.16,.08,.20,.20,.12,.12. The [exact replay](checks/switched_counts.py) evaluates the likelihood through the single and pair sectors and independently through these exterior minors over rational numbers with √2. On unequal bits its sample variable is y/√2, so divide the squared derivative in that variable by two. The test points (0,0),(±1,0),(0,±1),(1,1) in the sample coordinates determine each degree-two polynomial, with extrapolation outside the disk used only for polynomial identities.

Weighted by .16,.36,.48 the trace is T=30002/28125. Direct counting without switching gives 14/15 by the same computation. A recorded uniform random signed permutation O of the disk coordinates before collection makes the Fisher matrix (T/2)I. Implement rotations by relative branch phase and reflections by swapping both branch orbitals on both sources.

## AP1827HG · PROVED · Uniform risk with a fixed score table

For each pair independently randomize O as above and report Z=2 Oᵀs_o/T. Project the sample mean onto the disk. No unknown efficiency enters this estimator. To see its global behavior let p_o(θ;η) denote the unrotated joint likelihood and set

    A = Σ ||s_o||² p_o(0;η),
    B = Σ ||s_o||² tr Hess p_o(0;η)/4,
    C = Σ s_o · ∇p_o(0;η).

The likelihood is quadratic in θ. Averaging over signed permutations cancels constant and quadratic terms of the vector report, averages its linear map to half the trace times identity, and isotropizes the scalar second moment. Thus

    E Z = (C/T) θ,    E ||Z||² = 4(A+B||θ||²)/T².

At nominal efficiency A=C=T and B=34388/253125. For arbitrary efficiency, n times projected risk is at most

    4A/T² + [4B/T² − (C/T)² + n(C/T−1)²] ||θ||².

Every joint probability coefficient is polynomial of degree at most four in η by uniform attenuation of at most four electrons (or cancellation of the two conditional flag denominators). The replay interpolates A,B,C at η=.8+i/10000 for i=0,...,4. In the coordinate 10000(η−.8) it bounds each deviation by the sum of absolute nonconstant coefficients on [−1,1]. Substitution gives a negative radial coefficient and 4A/T²<3.751. An initial target 3.750 for the padded constant failed and is not used. Therefore worst-case risk is below 3.751/n, including the calibration interval.

## AP1827HH · PROVED · Independent pair-local minimax converse

It suffices to consider η=.8 even granting it to the competing estimator. For radius r≤R=1/5 bound the conditional classical Fisher trace in each pair, including when earlier observations determined the planes.

For rank two, use GK's commuting probabilities with q affine. At any fixed direction of the gradient, the bound reduces to center q₀=1/4 and gradient length 1/4. Indeed write q=q₀+g·θ, with |g|≤min(q₀,1/2−q₀). Interpolate this channel between the extremal channel with slope g/(4|g|) and a constant channel with weight 1−4|g|. The required constant q is (q₀−|g|)/(1−4|g|) in [0,1/2], with the zero and full slope cases immediate. Revealing the mixture label can only increase information. In the extremal channel the center probabilities are (.16,.24,.24,.36) and slopes (.16,−.16,−.16,.16) along its axis. Expand each reciprocal using 1/(1+x)=1−x+x²/(1+x). Since the relative slopes have magnitude at most one, the trace is at most

    a(r)=4/9 + |Σ slope³/probability²| r + (4/9) r²/(1−R).

For rank three use the two qubit sectors in [1819](../phase-1819-shared-disk/FINAL-MEMO.md). Each has constant mass and normalized Bloch vector b=(l x,l y,z) up to a rotation, with l²+z²≤1. For a qubit POVM with effects c(I+n·σ), the trace per sector is bounded by l²/(1−r²). Indeed the classical matrix F_b for all three Bloch coordinates satisfies

    tr[(I−bbᵀ)F_b] = Σ c (|n|²−(n·b)²)/(1+n·b) ≤ Σ c(1−n·b)=1.

The largest eigenvalue of the transverse compression of (I−bbᵀ)⁻¹ is 1+l²r²/(1−|b|²)≤1/(1−r²). Zero slope sectors are constant. Granting the sector labels and summing mass times l² gives at most 8/15 at the center by 1819. Hence use b₃(r)=(8/15)[1+r²/(1−R²)]. The same reasoning gives (16/25)/(1−R²) at rank four. Ranks zero and one are blind.

When ranks sum to at most five and both sites are informative, at least one has rank two. Its state is diagonal in a fixed basis, so revealing the label and allowing a conditional POVM on the other site simulates any joint pair measurement. The conditional score has mean zero, giving additive trace bounds. Thus a(r)+b₃(r) suffices for every allocation since a(R)<b₃(0) and the rank-four bound is below a(0)+b₃(0). Empty extensions factor through literal local planes followed by parameter-independent loss. Conditional scores across pairs are martingale differences, so multiply by n.

Use the disk prior 3(1−r²/R²)²/(πR²) on r≤R. Polar integration gives E r²=R²/4, E r≤R/2 and prior Fisher trace 24/R². Integration by parts against the joint prior-data score gives expected dot product two with the estimation error, since the boundary density vanishes. Cauchy-Schwarz therefore gives n times worst-case risk at least

    4 / [4/9 + 8/15 + |Σ slope³/probability²| R/2
         + ((4/9)/(1−R)+(8/15)/(1−R²)) R²/4 + 24/(nR²)]
    = 10125/2546 > 3.97.

This applies to biased estimators too. The [replay](experiments/switched_counts.txt) also includes a weaker square-prior check.

## AP1827HI · PROVED · Separation and limits

At 50000 pairs the switched protocol has worst-case squared error below 0.00007502 versus a lower bound above 0.00007940 for the stated independent class. The former is less than 95 percent of the latter. This is a finite continuous-disk comparison with all outcomes retained. It is not a general pooling gain under the Grand Goal's flexible resource accounting. Neither arbitrary quantum storage across pairs, distribution of modes across trials, untrusted alignment, nor device bandwidth is settled. The comparison with GZ is covered since its acquisition is independent and pair-local. OPEN whether incorporating a physical feedforward delay and differential attenuation preserves the separation.
