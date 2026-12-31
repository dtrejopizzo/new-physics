# Parallel paths and a quantitative obstruction to duplicated supports
## Record check
[Design](DESIGN.md), [screen](bibliography/), [two arms](../phase-2038-free-delays/LAW.md), [continuum model](../phase-2026-span-frontier/LAW.md). The slope, delay cuts and coupling multiplier were selected after exploratory comparisons. Priority open.

## PA2039A · PROVED · Continuum experiment
Keep the FD2038 nuisance box, source, gates, phase range ±0.8 radians and 100000 trials. Permit any parallel passive SF2026B network with two counted outputs and no postselection. Clocks and delays range over [0,1] and all controls can depend on earlier classical records. The score path is PR2035A. For fixed controls each row's excess t and derivative d are Hermitian quadratic forms on the two endpoint coordinates: write k(a)=α(a)k(0)+β(a)k(1) as in PD2024B and integrate these two real coefficients against the complex arm weights. Their total variation is at most one by Cauchy–Schwarz. In the continuum use the same Hilbert space with delay acting by multiplication, unit splitter vector ψ and orthonormal recombiner rows. The entries for the endpoint forms are the corner formulas FC2037D. This representation uses linearity of amplitudes before squaring.

## PA2039B · PROVED · Single-row upper matrix
For a real linear functional of (t,d) write its Hermitian matrix H with diagonal x,y and off-diagonal z. Define M as the maximum of zero and the endpoint support in FC2037E. Put Y equal to M on the diagonal with off-diagonal z clipped radially to modulus M. Then Y≥0 and Y≥H. Indeed M≥x,y and if |z|>M, (M−x)(M−y)≥(|z|−M)² by the support formula. Thus a row's functional is bounded by
    M sup_a [α²+β²+2cαβ],   c=Re Y₁₂/M
by the triangle inequality in the Y seminorm. Zero M gives zero upper bound.
For q=a² the PD2024B bounds give q≤β≤q+q(1−q)/5 and α≤1−q. Also
    1−q(1−q)/24 ≤ α+β ≤ 1+0.066q(1−q).
The upper bound follows from GS2029C. For the lower, the chord error for cos(x√q) is at most q(1−q)/24 because its second derivative is ≤1/12 by integrating t sin t≤t². Use β≥q in the sum formula and average. Hence α≥0.75(1−q). For c≤0.9 the displayed quadratic is ≤1 since (α+β)²−1≤0.134q(1−q) and 2(1−c)αβ≥0.15q(1−q). Otherwise use 1.017². In the first case the independent row support is exact since a two-arm row with moduli summing to one realizes M by matched splitter and combiner magnitudes. Zero can be realized by sending the input elsewhere.

## PA2039C · PROVED · Finite-risk floor
Apply B to both signs of the derivative at the polygon slopes of FC2037E. For interval entries, use upper bounds on x,y,|z| to evaluate M by monotonicity. Use the uninflated cap only when Re z≤0 or (Re z)²≤0.81|z|² is certified for positive real parts. The interval calculation in H verifies positivity of all paired cells and bounds their joint information by convexity, relaxing the two rows independently. With the IR2032 cosine-squared prior the average conditional information is below 0.001444728 per trial. Orthogonality of conditional scores and prior integration by parts give
    worst phase MSE ≥ 1/(100000·0.001444728+9.87/0.8²) > 0.006254.
This applies to biased estimators and arbitrary parallel arm counts. The paid direct upper bound 0.011100 still holds. The interval overlaps the stored upper certificate 0.006669.

## PA2039D · NO-GO · Independent ports cannot prove the old envelope
At θ=0 maximize d−0.022t. The endpoint matrix has x=−0.022 X₁₁, y=−0.022 X₂₂, z with real part −0.022 X₁₂ and imaginary modulus |Z₁₂| in FC2037D notation. Put r=|z|. Here r>max(x,y), and B is exact since c=Re z/r lies between −0.25 and −0.23. An attaining row has moduli a=(r−y)/(2r−x−y), 1−a and phase chosen to give positive cross term in the functional. Thus
    t=a² X₁₁+(1−a)² X₂₂+2a(1−a)X₁₂ c,
    d=2a(1−a) Z₁₂²/r.
H gives 0.072<t<0.074 and d>0.0083. Using this pair twice gives positive cells and information above 0.001334 by substituting total 2t and derivative 2d in the balanced formula PR2035C. This exceeds the 0.001293 target at reflection. The example is feasible only in the independent relaxation. It refutes this proof method for the old pointwise target, not the actual physical bound or a different integrated bound.

## PA2039E · PROVED · A common two-by-two multiplier
For the preceding support Y has rank one. Write f(a)=α(a)+exp(iφ)β(a) with cos φ=c, choosing the phase to factor Y. For the two clocks h_j form columns F_j=f(|d−h_j|)ψ(d) and let F collect them. Each functional is at most M times the squared modulus of the corresponding diagonal of RF for the common output contraction R. For any positive definite matrix C with unit diagonal,
    Σ_j (d_j−0.022t_j) ≤ M Tr(F C⁻¹ F*).
Indeed |(RF)jj|²≤(RF C⁻¹ F*R*)jj by Cauchy–Schwarz with C and C⁻¹. Sum and use R*R≤I. For real off-diagonal multiplier u this gives the upper factor
    sup_d (|f₁|²+|f₂|²−2u Re(conj(f₁)f₂))/(1−u²),
where f_j=f(|d−h_j|). The supremum bounds the splitter average. This step retains the common delay even with continuously distributed paths.

## PA2039F · PROVED · A uniform strict obstruction
Choose u=0.002 for clock gap below 1/2 and −0.002 otherwise. Each |f|≤1. At any distance in [0.08,0.96], PD2024B gives α²+β²≤1−1.6q(1−q)<0.99. Thus if either distance is intermediate the numerator is ≤1.99+0.004.
Otherwise put m=0.08² and n=0.96². For a near distance α≥1−1.25m and β≤1.2m by B. For a far distance β≥n and α≤1−n. Two near or two far distances force clock gap below 1/2 (both far clocks must be on the same side). A mixed pair forces gap above 1/2. For like pairs the real overlap exceeds 0.12 by retaining the two dominant factors and subtracting the cross terms with |c|≤0.25. For unlike pairs the overlap is at most
    (1−n)+1.2m−0.23(1−1.25m)n < −0.12.
Consequently the numerator in this case is at most 2−2·0.002·0.12. Dividing either bound by 1−0.002² gives
    Σ_j (d_j−0.022t_j) < 1.9996 M.
This excludes the duplicated maximizer for every physical network in A. It does not bound all directions of the joint score body.

## PA2039G · OPEN · Ordering
The next dependency is a family of coupled supports sufficient for the Fisher objective, allowing unequal slopes and both derivative signs. A single separating plane cannot certify the full risk gap. The fixed-arm lifetime theorem cannot be transferred until the lower bound beats an attainable stored risk or a competing strategy settles the ordering.

## PA2039H · NUMERICAL · Verification
[Code](checks/control.py), [output](experiments/control.txt). Reuse the padded endpoint coefficients and integer interval rules of FD2038H. For each of 80 positive phase slabs construct the concave polygon roof, clipping the right edge wherever a positive slope forces a nonpositive height. Use both derivative signs and every vertex pair. The prior mass on the reflected pair of slabs is the integral of 1+cos(πx) with x=|θ|/0.8 over the corresponding eightieth. Integrating the degree-20 alternating upper sum with outward π bounds gives a rational upper weight. The omitted terms decrease from degree 22 onward. The script also checks the exposed row, the information lower bound and both clock-gap regimes. No sampled data.
