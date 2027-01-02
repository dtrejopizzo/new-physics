# One pulse and one observable gain
## Record check
[Design](DESIGN.md), [screen](bibliography/), [connected arms](../phase-2973-tunnel-control/LAW.md), [readout](../phase-2970-signed-frame/LAW.md), [thermal budget](../phase-2971-repulsive-encoder/LAW.md). Reopen 2973-7. Replace geometry-dependent dwell by one common area. The scalar fit and numerical interval were chosen during analysis.

## FT2974A · CONDITIONAL · Unknown geometry
Use TC2973 with dimensionless rail spacing Y replacing √3 throughout both arms, common and fixed in [1.45,2.20]. The transverse distance D and other units remain known. Inputs follow the local end orbitals. Assume the same ideal local operations and transfer as TC2973E, including the residual .00015 budget. No knowledge of Y or the Coulomb means is used by the estimator or pulse. Use unit ramps, plateau π−1 and total area π. Apply the fixed −i phase on both second rails before the final ancilla Hadamard. Retain the private uniform settings, balanced trine trials and independent vacuum-comparison attempts of SF2970 and RE2971.

## FT2974B · PROVED · Uniform dynamical margin
The cutoff supports end .7 from either tube end and remain disjoint. The barrier width does not enter the Neumann lower bound. The separation in x remains ≥.9. Thus TC2973B–E apply with duration π+1<8, comparing against the actual mean phases rather than exact controlled Z. In particular the vector error is below .00085. Let Δ=μ_near−μ_far and u denote the relative displacement from nominal centers. The second moment bound of TC2973E gives ⟨|u|²⟩≤v=.81/64. On the entire interpolation segment the Hessian of inverse distance has norm ≤2/.9³ (radial eigenvalue twice the absolute tangential one). The mean Taylor remainder is ≤v/.9³. The near linear term vanishes by transverse symmetry. The far one has magnitude ≤√v/(1+Y²) by Cauchy–Schwarz. Consequently

    |Δ−1/2| ≤ |1/√(1+Y²)−1/2| + 2v/.9³ + √v/(1+Y²) < .16.

This controls unknown spacing without a center-position measurement.

## FT2974C · PROVED · Phase cancellation
Put δ=π(Δ−1/2). After the fixed phases and removal of a common phase the pair diagonal is (1,exp(iδ),exp(iδ),1). With the second arm initially plus and finally Hadamard rotated, the two code inputs become

    c|00>+d|01>,    −d|10>+c|11>,
    c=(1+exp(iδ))/2,   d=(1−exp(iδ))/2.

Equatorial products connect only complementary bit strings. In order 00,01,10,11 of analyzer settings, the cosine and sine tables of the angle difference are (++−+) and (+−++) divided by √2. Both are orthogonal to both SF2970 signed tables. Thus the 01 to 10 coherence drops out of both score means. The 00 to 11 term retains |c|² times the input coherence, with no residual rotation. Including enable, transmission and bit flips as in RE2971, the ideal attempted vector mean is s z with

    s=.97·.995⁶·.98² cos²(δ/2)/√2.

This is a response law for two chosen scores. It does not give a controlled-Z gate uniformly close in operator norm to the nominal target. The actual gate error in B is relative to the spacing-dependent diagonal.

## FT2974D · PROVED · Observable confidence rule
For each reference attempt dot its signed pair with its known unit trine direction and average all 45000 such values to form ŝ. Use the 55000 target score mean m. In the vacuum comparison each score component may have bias ≤β=.002 by TC2973E and RE2971 sensitivity, including deterministic label dependence. Thus gain bias is at most √2 β. Target component deviations t=.016 and reference scalar deviation h=.022 fail jointly with probability at most

    4 exp(−55000 t²/2) + 2 exp(−45000 h²/4),

by SF2970D since the scalar ranges within ±√2. Add 10⁻⁸ for the joint thermal record. On the good event |ŝ−s|≤e=h+√2 β. For positive ŝ project m/ŝ to the disk. By the triangle inequality and nonexpansiveness a reportable radius is

    [√2(t+β)+e]/ŝ.

Abstain if ŝ≤0 or the radius exceeds the requested tolerance. This gives a simultaneous event controlling false reports, not conditional coverage after selection. Apply the original component tests |m_j|−t against both null ceilings on the same shots. Their null assumptions and sizes are unchanged because the reference fit does not rescale those tests.

## FT2974E · NUMERICAL · Uniform power
[Rational replay](checks/control.py), [output](experiments/control.txt). Bound cos²(δ/2) below by 1−δ²/4. Rational comparisons yield s>.597, a radius below .089 even at ŝ=s−e and .9s−β−2t>.5. Thus with probability above .95 there is no abstention at .089, the reconstruction error is below .089 and, when max(|x|,|y|)≥.9, both nulls are rejected. This includes calibration in the same 100000 attempts. No empirical efficiencies inferred.

## FT2974F · NO-GO · Identifiability boundary
In the larger diagonal phase family at δ=π modulo 2π the two means vanish throughout the disk. Opposite phase errors always give the same gain. Thus the scalar calibration cannot identify the sign of detuning or rescue the zero-gain mean map. These are statements about the selected expectations, not the full law. A target-only unknown phase rotation also makes two rotated inputs indistinguishable by taking the inverse rotation upstream, with unchanged references.

## FT2974G · OPEN · Remaining audit
Common symmetry and known local phase operations matter. Compare the II and III closure requirements directly with the signed experiment, separating classical rejection, non-Gaussianity and reconstruction of a prepared rail coherence from the broader passive Pauli problem. Independent proof, priority and hardware audit remain outstanding.
