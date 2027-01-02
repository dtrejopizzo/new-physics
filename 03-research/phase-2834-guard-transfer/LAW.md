# From retained leakage to a continuum derivative budget
## Record check
[Screen](bibliography/), [Sobolev bound](../phase-2833-sobolev-ceiling/LAW.md), [finite witness](../phase-2831-loss-planes/LAW.md), [free tests](../phase-2829-terminal-loss/LAW.md), [feedback](../phase-2810-selective-storage/LAW.md). Reopen 2833-7 in the inverse direction. Guard probe lengths and Taylor order chosen after inspecting sufficient bounds. A preliminary parameter sweep included negative denominators in the information scaling formula. Those values are invalid and excluded by the explicit scale check. No optimal tuning inferred.

## GT2834A · CONDITIONAL · Scope
Fix the 23601-slot TD2812 bank, same one incident line, carrier ω=11.8, connected clock [−32,33], blank initial slots and arbitrary two-row passive terminal contraction with independent intensity transmission p=.8. Let f be its effective test columns in rotating coordinates, including loss. Use a centered carrier so that time reflection followed by conjugation commutes with the carrier change. Assume combined exterior Hilbert–Schmidt norm at most g=6.5·10⁻⁶. The full transfer has operator norm ≤√p. Bounds B–E require no symmetry or prescribed shape. For the information comparison use the sharp midpoint and the SC2833 source. As in TL2829, b=3.5, a=147/16, c=b²/2, λ=a+c, D=2ab². Let k_N be the truncated return kernel, period 36.

## GT2834B · PROVED · Endpoint traces from guards
For the pair jointly, pointwise derivative order j≥1 has Euclidean norm at most d₁ 2070^(j−1), where d₁=b(√[2a(2N+1)/36]+c)<406. Indeed differentiate the finite impulse response in rotating coordinates. The generator norm is at most 2πN/36+c, and on the port vector its norm is at most d₁ by ν_n²μ_n≤2a/36. Subsequent propagation and readout are contractions. Conjugating a response to form its test column preserves these norms.

On each adjacent exterior interval of length l=.00084 expand at its midpoint through degree n−1=6. With d₂=2070d₁ the value and derivative remainders are bounded by

    r=d₁(l/2)(2070l/2)^(n−1)/n!,   r'=d₁(2070l/2)^(n−1)/(n−1)!.

The two polynomials together have L² norm at most m=g+√(2l)r. Shifted orthonormal Legendre evaluation at an endpoint has norm n/√l. Its derivative has squared norm Σ_{j<n}(2j+1)j²(j+1)²/l³, by the endpoint derivative formula. Therefore the Euclidean norms across both endpoints and both columns are bounded by A=nm/√l+√2r for values and B=m times the derivative norm plus √2r' for derivatives. [Replay](checks/control.py) gives A<.001736, B<56.905. All later calculations use the unrounded enclosures.

## GT2834C · PROVED · Inverse equation
In this section f denotes any unit combination. Its free test w satisfies

    w(t)=f(t)+c∫_t^33 k_N(s−t) f(s) ds.

By the exact PS2810B row cost and one-period Parseval, ||w'−aw||² on [0,1] is at most pD, since the full period costs at most pDτ. Differentiate the finite sum and subtract aw. On the aperture part write k_N=k∞−E, where k∞ is the periodized exponential. Since k∞(0)=1, integrating the E' term by parts cancels E(0)f(t). In particular

    (w'−aw)−(f'−λf) = c [ E(1−t) f(1)
       + ∫_t^1 E(s−t)(af(s)−f'(s)) ds
       − ∫_t^1 (k∞'+ak∞)(s−t) f(s) ds
       − ∫_1^33 (k_N'+ak_N)(s−t) f(s) ds ].

The infinite kernel is Lipschitz with a one-sided derivative at zero. All integrations by parts are on a single smooth side with continuous endpoint values.

## GT2834D · NUMERICAL · Uniform energy
Parseval and the omitted inverse fourth-power sum give ||E||₂≤T=√[4a²/(9·2040³)] per period using π>3. On a unit interval the shifted tail integral has Hilbert–Schmidt norm at most T. The image term costs below 10⁻¹⁰ since on (0,1) only the rising exponential copies contribute, bounded by 2a exp(−35a)/(1−exp(−36a)). On the post-guard use at most two periods, ||k_N'||₂≤√(2a), ||k_N||₂≤√(2/a) per period from the weights and their sum ≤1. Thus with S=||f'−λf||₂ on the aperture, ||af−f'||₂≤S+λ, and

    S ≤ [√(pD)+c(T(A+λ)+√2(√(2a)+a√(2/a))g+10⁻¹⁰)]/(1−cT).

Expanding the square adds at most λA² to recover ||f'||²+λ²||f||². This bounds every combination by 180.402271 before endpoint repair.

## GT2834E · PROVED · Zero-trace repair
Subtract the two boundary values times linear tents with width h=.000035 decreasing from one at the endpoint to zero inside. Denote the repaired pair by u. Joint aperture L² cost is ≤P=A√(h/3). The derivative energy increase per unit combination is at most

    A²/h + 2A(B+√2 d₂h/2).

Indeed the mixed term integrates the derivative against a constant on each strip, and each strip average differs from its endpoint derivative by at most d₂h/2. The mass term increases by at most λ²P(2+P). The [output](experiments/control.txt) verifies a final derivative-plus-mass bound k pD with k<1.00381. Thus all finite pairs, even complex ones, admit a zero-trace replacement within g+P in full-clock norm. This statement requires no uniform second derivative of an infinite-dimensional optimizer.

## GT2834F · PROVED · Reflection defect
In any unitary output basis let δ be the aperture Hilbert–Schmidt distance to the real fixed space of Jf(t)=conjugate(f(1−t)), i.e. ||(I−J)f/2||. Project u by (I+J)/2 before restoring the carrier. The total distance from the physical response after zero extension is at most g+P+δ by real orthogonal projection. Since J preserves the energy norm, the energy bound persists on every real combination. The projected energy Gram is real, so the same bound holds on complex combinations. Dividing the projected columns by √k makes them ideal-admissible under SC2833: for actual output columns the continuum energy budget is pD. A dependent pair can be completed in a two-plane and processed by contraction.

As in EX2832F, scaling the normalized ideal pair back up in amplitude by √k bounds its midpoint information by k·.03318174/[1−4(k−1)]. In detail the normalized pair factors through H-orthonormal columns by a contraction, which can be applied after scaling. The enlarged pair remains passive since k·.64/.83<.8. The determinant estimate is 2 det M≤4Q. The two field transfers have Hilbert–Schmidt norm ≤√(2p), so endpoint state distance is at most 2√(2p)(g+P+δ) by expansion and CO2826F. LR2830E gives information cost at most six times that distance.

## GT2834G · NUMERICAL · Verdict
At the sharp midpoint every such finite readout has quantum information below .03401181+15.18δ, using 12√1.6<15.18. With δ≤7 ppm the direct calculation gives <.0341181. LP2831's real target pair has the required reflection symmetry before circular analysis, and its actual distance from that pair is below 5.320 ppm. Hence its signed information >.0319524 reaches over 93 percent of the supremum among these guard-limited, nearly symmetric finite pairs. This extends the previous polynomial class without a degree cutoff. No assertion that general complex pairs have small δ is warranted. OPEN — control the sharp midpoint information for genuinely complex planes without a reflection assumption.
