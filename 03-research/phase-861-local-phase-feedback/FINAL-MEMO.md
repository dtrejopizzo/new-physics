# CLOSED · Portwise readout with a charged second stage

## Record check

[860](../phase-860-product-phase-pilots/FINAL-MEMO.md) PPP3 uses a collective pilot measurement. Retain the model and per-port cap, varying the number of pilots explicitly. [Search](bibliography/), [certificate](checks/local.py), [receipt](experiments/local.txt). After design, a single pilot followed by greedy binary refinement gave poor floating-point objectives. A scan of midpoint pooling sizes and initial profiles motivated the schedule below. The exploratory [greedy](experiments/greedy.py.txt) and [scan](experiments/scan.py.txt) scripts are historical selection records only, with no inferential weight. The original scan exhausted its moment array on its final step before the length fix. No claim of greedy optimality or impossibility follows.

## PFBX1 · PROVED · Local angle averaging

Use sixteen separate sine pilots of [859](../phase-859-shared-phase-budget/FINAL-MEMO.md) SPB2 with 193 bins each. Measure each separately by the continuous phase POVM with density |u_t><u_t|/(2π). Equivalently randomly offset a 193-point Fourier basis uniformly over one grid cell and report the corresponding angle. Integrating Fourier modes gives identity. For error X=α−t, the real moments a_j=E exp(i jX) are the autocorrelations of the normalized sine coefficients, zero beyond index 192. Errors are independent and symmetric at every fixed α.

Merge disjoint pairs by the midpoint along the shorter arc, four rounds. Antipodal ties have probability zero. For two iid errors with Fourier support [−n,n], the midpoint moments b are zero above 2n and

    b_(2j) = a_j²
    b_(2j+1) = (4/π) sum_(k=0 to n−j−1) (−1)^k a_|j−k| a_(j+1+k)/(2k+1).

Indeed integrate the joint density in coordinates X and wrapped difference Y−X in (−π,π]. Integration over X forces the two density frequencies to sum to the desired index. Integrating the difference gives sinc of π times the displacement from half that index. For odd indices pair equal displacements of opposite sign. This proves the finite formula without approximating wrapped errors by linear ones.

For sixteen pilots the scaled orientation loss 100000(1−b_1²) exceeds 1.643 after all four rounds. Here b_1 denotes the final first moment. For known apparent unit point and uniform phase, the retained midpoint alone has posterior first moment of modulus |b_1| by translation covariance, so shrinking by b_1 is optimal given this compression. This fails the PPP3 sufficient orientation allowance, not the full disk benchmark by itself. The uncompressed sixteen-pilot problem remains OPEN.

## PFBX2 · PROVED · Local refinement

For each of sixteen further independent ports prepare equal amplitudes at 0 and 192. Given current angle t, measure the equatorial spin component at phase 192t+π/2 in this two-bin basis. The binary outcome Y has conditional mean sin(192X) by the two-amplitude Born rule. Update t to t+δY modulo 2π with δ in radians from the integer list ds in the certificate divided by 10^9. This uses classical feedforward only. Conditioning on X and expanding the exponential gives

    a'_j = cos(jδ) a_j + sin(jδ) (a_|j−192| − a_(j+192))/2.

Symmetry persists. Sixteen updates require starting indices through 3073, so the missing last initial coefficient is exactly zero. No infinite series truncation enters. The final first moment a gives scaled orientation penalty below 0.271 by the following enclosure.

## PFBX3 · PROVED · Arithmetic enclosure

Use integer scale S=10^38. Machin's identity π=16 atan(1/5)−4 atan(1/239) follows by tangent doubling twice (tan(4 atan(1/5))=120/119) and subtraction giving tangent one in the first quadrant. Forty alternating terms per series err in combination by less than 1/S. The integer P differs from Sπ by less than two. For arguments of magnitude below one the degree-39 Taylor errors are at most 1/40!. Including argument and truncation errors, each initial complex step errs by less than 6/S. Repeated multiplication with component flooring adds at most 2/S per step beyond propagated error. For at most 3074 steps the geometric sum gives norm error below 10^5/S. Each sine product then errs by less than 3·10^5/S. The exact normalization sum is 97 by root orthogonality. Dividing the perturbed autocorrelations by the perturbed norm and flooring thus gives error below 10^9/S.

For input moment errors at most E/S below 0.01 each product errs by at most 3E/S. The odd reciprocal sum is bounded by 1+log(3072)<10. Replacing π by P/S adds less than 100/S after weighting. Each integer division inside the sum adds at most one unscaled integer before division by P. Hence (200E+10^6)/S covers either parity including final flooring. For binary updates the linear row absolute sum is at most two, so (3E+10^7)/S covers input, trigonometric and flooring errors. The check propagates these bounds and squares a positive lower endpoint. Physical decoding uses the exact first moment as shrinkage, not a rounded exploratory score.

## PFBX4 · CONDITIONAL · Disk comparison

Use 5768 data batches per order, 960 audits of eight electrons and 32 pilots, exactly 100000 electrons. Only the reference ports are read locally. Signal processing still uses the collective receiver. Apply SPB2's independent rotation and shrinkage to the guarded signal output. PPP3's proof applies with m=5768 and the certified orientation penalty replacing its old upper bound. The check re-evaluates the primary concentration exponent, second moment, variance factor, radial completion and fault allowances. Scaled squared disk risk is below 3.937543 under the same certified kick, jump and selected secondary fault assumptions. Local phase settings, delay, source coherence and exact reference reads are still trusted. This is neither a hardware certificate nor a macroscopic gain.

## OPEN

Can the reference readout be made nonadaptive within this budget? Does any sixteen-port local decoder suffice? Price phase setting errors and audit shared failure rates before interpreting the gap experimentally. Priority remains open.

Editorial correction 2026-12-28. PFBX1–4 replace the LPF prefix duplicated from phase 693. Results unchanged.
