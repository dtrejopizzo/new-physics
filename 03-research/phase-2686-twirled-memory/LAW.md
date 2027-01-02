# Calibrating the combined flag and memory response
## Record check
[GS screen](bibliography/), [flag and deadline](../phase-2685-memory-timeout/LAW.md), [reference](../phase-2684-heralded-pairs/LAW.md), [phase cycling](../phase-2679-rotation-calibration/LAW.md). Route 2330-3 treated offsets. Reopen MT2685 with a fixed coherent flag rotation and uncalibrated complex memory response. Priority open.

## TM2686A · CONDITIONAL · Experiment
Keep MT2685A–B including misses ≤0.001, false accepts ≤0.0001, q=η²≥q₀=0.64, radius b=0.1, common source phasor |a|≥g=0.995, 92000 unknowns and 8000 standards |w−1|≤0.01. Independently for each attempt choose k uniform on 0,1,2,3 and send i^k z instead of z. On acceptance apply the inverse quarter turn on the logical qubit. These relative rotations are trusted, including on the standards. Ignore the classical k after decoding. The uncontrolled operation is the same for every k and batch.

Model coherent flag disturbance by an unknown fixed qubit unitary after extraction before the inverse turn. Its Bloch rotation R may have arbitrary longitudinal phase but tilts the positive third axis by at most 0.1 rad. This excludes leakage and outcome-dependent coherent filtering. Each storage interval preserves the third component and multiplies the transverse complex mean by the same unknown λ with |λ|≤1 and |1−λ|≤0.001. Independent channel uses, ideal readout and gates. Only bounds, not realized parameters, are supplied to the estimator. These engineering tolerances are assumed, not certified by the standards.

## TM2686B · PROVED · Exact cancellation with selection
Before R the accepted qubit times its acceptance probability is affine in z by linearity of the source and instrument. Its trace is affine as well. Average these unnormalized states after R and the inverse turn. Then divide by the average acceptance probability. The latter is the constant p at z=0 and p≥cq with c=0.9999·0.999. The longitudinal output is a constant t. The transverse output is A z: multiplying each rotated transverse response by i^(−k) and averaging kills constant and conjugate terms. Thus the two batches have the same gain. Independent choices ensure conditional product states given the flag string alone.

Let e=0.0004+2·0.0001(1−0.9999 q₀)/(cq₀). By HP2684C and MT2685B the pre-rotation conditional vector for any unit-disk input differs from (a z,0) by ≤e. Rotation preserves the error, and averaging weights are the actual conditional k probabilities. For |z|=1, R acting on the ideal transverse vector has complex form α a i^k z+β conjugate(a i^k z). Here |α|=(1+R₃₃)/2 and |β|=(1−R₃₃)/2: the squared Frobenius norm of the planar block is 1+R₃₃² and its determinant R₃₃, giving the sum and difference of the squared moduli. The alternating harmonic of the acceptance probabilities vanishes by affinity, so the β contribution cancels exactly even with conditional weights. Hence

    |A| ≥ g−e−1/400,     |A|≤1,     |t|≤e.

The last bound uses z=0 before averaging. No assumption of uniform k after selection is required.

## TM2686C · PROVED · Unknown storage response
Use MT2685C's deadline d≤8, reading expired singles and pairing consecutive eligible successes. Use raw triplet outputs and raw random-axis single outputs, without age corrections. Give pairs weight two and singles one. For K accepted qubits the conditional average mean is A z B with B=Σ λ^{j_i}/K, j_i the age of each accepted qubit at readout (fresh partner age zero). A singleton contributes its rotated transverse mean. A pair contributes the average of the two transverse means by DH2683F.

Use only batches with K≥0.59M, returning the zero estimate if either batch fails. Since Σ j_i≤M by disjoint storage intervals, |1−B|≤0.001/0.59. For two good batches their factors differ by at most 0.0018: write λ^j=1+j(λ−1)+r_j, |r_j|≤j(j−1)·10⁻⁶/2 by summing the geometric series and |λ|≤1. The two average ages lie in [0,1/0.59], so their difference costs at most 0.001/0.59, and both remainders together cost ≤56·10⁻⁶. Both gains have modulus at least G=g−e−1/400−0.0018.

For the stored multiplier l=λ^j, twice the squared fluctuation of a raw triplet output is 3+t²−(1+|l|²)|Az|²/2 by the triplet probability and the squared mean. A raw single has variance 4−|lAz|². Hence use v=3+e²−m² for pairs (twice variance), v+1 for singles, with m=0 on signals and m=0.99(g−e−1/400)(1−0.001d) on standards. This last bound uses the worst individual age, not the average.

## TM2686D · PROVED · Joint risk
Write H,W for the reciprocal and singleton bounds of MT2685D. The scaled mean conditional variance on good records in either batch is at most V=vH+W. Bad records cost ≤10⁻¹² in total scaled risk: for p≥cq₀, Markov applied to exp(−sK) yields exp(−2M(p−0.59)²) by choosing s=4(p−0.59), since the centered Bernoulli log moment has second derivative ≤1/4 (variance under exponential tilt). The exponent magnitude exceeds 38 for either batch. The check uses exp(1)>5/2 and a union bound.

Let Y,Z be the two batch averages. Project Y h(Z) onto the disk with h(Z)=conj(Z)/max(G²,|Z|²). On good records apply RC2679D to the signal gain A B_s. The reference mean differs from this gain by at most 0.01+0.0018 by C. Centering the independent measurement noises conditional on the records therefore gives

    q risk ≤ [V_s + b²(V_c + 0.0118²)]/G² + 10⁻¹².

The lower bound for scaled separate risk improves to

    L = 4/[100000(1+b²/(4(1−b²))) + 2400/q₀].

Indeed the radial prior of HP2684B has mean squared radius b²/4. Integrate the pointwise trace ceiling q/(1−r²) using 1/(1−r²)≤1+r²/(1−b²) before applying the same joint score argument. The oracle can simulate all phase rotations. This compares biased estimators throughout the disk. No uncounted memory calibration copies enter.

## TM2686E · NUMERICAL · Deadline scan
[Control](checks/control.py), [output](experiments/control.txt). After preliminary screens with bounded generic vector errors, the rotation model was selected to test a larger physically structured perturbation. Three intervals suffice at the stated tolerances. Two intervals do not pass this certificate. The scan is not an optimality proof.

## TM2686F · NO-GO · Wrong conditioning
Take a diagonal classical qubit input with scalar coordinate x in [−1,1]. Accept its plus eigenstate always and its minus eigenstate with probability 1/2, reporting the corresponding sign. The conditional mean is (1+3x)/(3+x). Averaging conditional means at ±1 gives zero, whereas pooling equal numbers of attempted shots then conditioning gives 1/3. Thus averaging normalized branches with prior weights is invalid in general.

## TM2686G · NO-GO · Unrestricted tilt
A π rotation about the first logical axis conjugates the transverse coordinate. For an ideal input qubit with transverse z, the same random encoding and inverse decoding then average to zero transverse response since the surviving factor is (−1)^k. With constant longitudinal component and discarded k the states coincide. The protocol requires a nonvanishing retained harmonic. This does not preclude using k or a different decoder.
