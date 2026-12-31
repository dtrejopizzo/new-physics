# CLOSED · A recorded entrance on the spectral arm

## Record check

[575-1](../phase-575-one-sided-localization/FINAL-MEMO.md) reopens with an entrance instrument. [Search limits](bibliography/README.md). Dimensions and stronger launch and prefix hypotheses selected after design. No priority claim.

## EAP1 · PROVED · Guard the population before propagation

Use the signed momentum extension of BTL1 with incident k>0. On spectral attempts only apply the two Kraus multipliers m and √(1−m²). Here m is the indicator of [−1.5A,1.5A] convolved with 20 normalized boxes centered at zero of width A/20, A=10¹⁴. The second result counts as an alarm. Do not condition on transmission. The first branch has spatial support in [−2A,2A] and unit plateau through A. This assumes an ideal spatial instrument at the defined launch time.

Let P denote the positive-momentum enlarged cells in CSW1 restricted to j=0 and P' their erosion by b=5·10⁻¹² in momentum at each endpoint. With the unitary Fourier convention the convolution kernel of m is bounded by min(1,(40/(A|ξ|))²⁰)/(π|ξ|). Thus by integrating its tail outside b and applying the triangle inequality to shifted inputs,

    ‖P' m (1−P)‖ ≤ ℓ = 2(40/(Ab))²⁰/60.

This holds for arbitrary coherent contamination. The [check](checks/entrance.py) verifies that erosion costs at most 1.1b in energy since k/32<1.1 there. The SCB1 guard after common clock dilation still exceeds 16 bins. Thus the ideal outside acceptance bound 0.012 applies outside P' (negative momenta have zero forward acceptance). This does not change the original P in the statistical null.

## EAP2 · PROVED · Forward control on the transmitted state

Take K=50000, R=2·10¹⁶. Use the OSL1 charge mask and its commutator estimate. Write W for the localized circuit and U for the unlocalized one before terminal readout. Assume every ideal prefix has FST2's product form with sum of absolute time coefficients ≤D=2·10¹², now for signed k, and all input drift phases are accounted separately. Let χ be the even version of the FST2 cutoff at K, equal to one through |k|≤K and zero from 2K, with derivative bounds (64/K)^j through order 64.

For any unit incident vector g let h=mg in spatial notation. Its momentum derivatives of order j have L² norm ≤(2A)^j by spatial support. For each prefix U_t the analytic continuation on radius r=64/(7·10¹⁵) around |k|≤2K has norm ≤exp(D(2Kr/32+r²/64))≤3⁶⁴. Cauchy and the cutoff derivative bounds give ‖(U_t χ)^(j)‖∞≤2·3⁶⁴ j! r^(−j) for j≤64, since (1+64r/K)^64<2. Leibniz on the product with h now gives

    ‖1_{|x|>R} U_t χ h‖ ≤ 2·3⁶⁴ 64! (Rr)^(−64) Σ_{j=0}^{64}(2Ar)^j/j!
                           ≤ 2·3⁶⁶ 64! (Rr)^(−64).

The last step uses 2Ar<2. With the ideal prefix and actual suffix in Duhamel, multiply this bound by 232π to get η bounding ‖(W−U)χh‖. This avoids imposing any timing moment on the unknown original input.

## EAP3 · CONDITIONAL · Soundness and power

For soundness enlarge the final time window to the full line. Write L for the accepted-bin terminal map on that line. Its squared effect is momentum diagonal, zero for k≤0. Split ‖LWh‖² exactly using χ² and 1−χ² on the output. Commute χ through W at cost c_s=232π·10·64/(RK) in amplitude by OSL1. The first term is then at most ‖LUχh‖²+2(c_s+η). For the other term use λ rising from zero at K/2 to one at K on positive momentum. Since the terminal survival above K is ≤132/K, this term costs at most (132/K)‖λh‖²+2c_s by the same commutator bound.

Both remaining forms are now diagonal on h. For k>K/2 their combined weight is ≤3·132/K<0.012 by absorption. Below that threshold use EAP1. For a purified input with e=‖(1−P)g‖², total acceptance is therefore at most

    0.012‖h‖² + 0.988‖P'h‖² + 4c_s + 2η
    ≤ 1−0.988e + 2ℓ + 4c_s + 2η.

Indeed ‖P'h‖≤√(1−e)+ℓ and both compared norms are at most one. This preserves the one-sided margin of BTL3. Counting entrance misses is essential to this inequality.

For power assume the clean incident packet has rms position ≤2.3·10⁸ relative to the aperture at launch. For example an SCW2 cosine comb with spectral translation |Z|≤10⁸ meets this: in dk normalization the incident wave is √(k/32)g(E−16) exp(−iEZ), whose derivative norm is bounded by 1+1.01(π/w+|Z|) on the nominal band. Hence ‖h−g‖≤2.3·10⁸/A by the plateau. Also ‖(1−χ)h‖≤ℓ by the same Fourier tail estimate since the original frequencies are below 33. Comparing W h to U g costs at most η+2ℓ+‖h−g‖. To account jointly for the entrance alarm, the rejected amplitude norm is itself ≤2.3·10⁸/A. Use the contractive comparison on the transmitted arm and add the rejected probability separately. Under PSC3 and SCB assumptions the total clean alarm probability is below

    (0.000372+0.00005+0.000003)² + (2.3·10⁸/A)² + 0.00000031 < 0.0000005.

The [receipt](experiments/entrance.txt) checks the bounds. Thus the HMA2 population proof transfers under the same remaining monitor and pilot contracts. This uses the full terminal time only for soundness; the real finite window remains in the power proof. The plateau radius drops by 10000 relative to OSL3, with an additional entrance device and stronger hypotheses. Neither a microscopic aperture implementation nor practical length scales have been established.

## OPEN

Determine whether the two-outcome amplitude taper can be implemented by finite-duration local coupling without a hidden momentum or launch assumption on adversarial inputs.
