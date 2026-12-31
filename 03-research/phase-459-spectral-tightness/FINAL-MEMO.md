# CLOSED · A uniformity criterion for the sea law

## Record check

[458-1](../phase-458-uniform-edge-floor/FINAL-MEMO.md) reopens for upper control. [Search](bibliography/). Priority OPEN. The inhomogeneous register test and bounded variation constants were added after the spectral argument.

## STG1 · PROVED · Escaping spectral mass

Consider any family under UEF2 with common duration and uniform b,l,g. Envelopes are defined before carrier modulation. Use ordinary Fourier frequency and the ESC convention on the input variable. Define R=1_{s<t} ∂_t k, T=1_{s<t} ∂_s k, U(t)=−B(t)*Φ(t,0) and V=U′(I−S)^(1/2). All are extended by zero. The register input is independent with covariance S. For a Hilbert-space valued time function Z put

    d_ν(Z)=∫_{x<−ν} (ν/x)² ‖Ẑ(x)‖² dx.

Use t as time for R with the input coordinate in L², and s as time for T using the plus-sign transform on s. The following equality holds uniformly as ν→∞:

    4π² [ν² H − C(a)] = d_ν(R)+d_ν(V)+o(1).

For holes from field crossing alone drop V. For the opposite crossing alone replace R by T, retaining the input plus sign. The statement compares crossings with the leading coefficient for each individual envelope.

Proof. In the quadrant e<0<f the ESC2 identity gives the squared sum of diagonal and regular transforms with weight (ν/x)², x=e−ν, y=f−ν. The diagonal square changes from 4π²C(a) by at most 2X²/ν by UEF1. The mixed term on f−e≤ν/2 is absolutely bounded by 2(XL+YM)/(πν). On the remainder its magnitude is at most 2√(2X²/ν) ‖R‖₂ by Cauchy–Schwarz. All constants are uniformly bounded. Extending the regular square to all y adds at most the spectral mass of R on y<−ν. By the mixed derivative identity of UEF1 that is at most

    [M²/ν² + L²/ν]/(2π²),

since the integral over x of |r̂_t(x−y)|² is independent of y. The extended square equals d_ν(R). The register term is exactly d_ν(V) after scaling, by Fourier differentiation and U vanishing at the endpoints. Reversing roles proves the other crossing statement.

## STG2 · PROVED · Exact octave criterion

Uniform equality for total holes holds if and only if the sum of the R and V Fourier masses in [−2ν,−ν] tends uniformly to zero. Analogous single terms characterize each individual crossing. Indeed d_ν dominates one quarter of the octave mass and is bounded above by the sum of the octave masses at 2^j ν weighted by 4^(−j), j≥0. The latter is at most 4/3 times the supremum over all scales ≥ν. Thus an initial proposal to require the entire unweighted tail to vanish would be unnecessarily strong.

For empty registers S=0 the criterion reduces to the same negative octave condition for c(t)=B′(t)*+B(t)*G(t), where G is the internal generator. In the pure cascade of LSC4, G is polynomial in the uniformly Lipschitz controls, so one can equivalently use B′* alone, whose negative frequencies correspond to positive frequencies of B. Indeed the remaining compact Lipschitz term has uniformly vanishing L² tails by its derivative bound.

To see the reduction, the row (R,−U′) is c(t) times the map from incident field and initial registers to the register at t,

    L_t = [1_{s<t} Φ(t,s) B(s), Φ(t,0)].

This is a coisometry by finite-time flux conservation. It is uniformly Hölder of exponent 1/2 in operator norm: between t and t+h the earlier columns are multiplied by Φ(t+h,t) differing from identity by ≤gh, and the added field interval has norm ≤b√h. Extend L_t constantly outside the interval. Multiplication by L_t or its adjoint preserves the property of vanishing octave mass. For proof take a smooth multiplier equal to one on [−2,−1] and supported on [−3,−1/2], rescaled by ν. Its commutator with multiplication by L_t on rows has L² operator norm at most a constant times ν^(−1/2), by convolution with the absolute inverse transform times the square root of the translation length and the integral triangle inequality. The integral is finite by repeated integration by parts. The expanded frequency window is covered by finitely many octaves. Apply in both directions using L_t L_t*=I and the uniform L² bounds. The reduction also holds if I−S is uniformly positive by comparison of the register terms. It is not asserted for arbitrary occupied inputs.

## STG3 · NO-GO · Total tail tightness is not necessary

Use a scalar nonzero smooth bump b₀ supported inside (0,1), and a nonzero smooth real bump ψ supported inside (0,1). For n≥1 define

    u_n(t)=Σ_{j=0}^{n−1} ψ(nt−j) exp(2πi ω_j t),   ω_j=16^(n+j).

Take B_n=b₀+χ(t)∫₀ᵗ u_n(s) ds where χ is smooth compactly supported in (−1,2) and one on [0,1]. These are valid one-port controls on a common translated interval. The primitives are uniformly O(n/16^n) by integration by parts on each piece using its bounded L¹ derivative before modulation. Thus B_n′=b₀′+u_n+o(1) in L² and first slew is uniformly bounded since the supports are disjoint. Use the empty memory with G=−|B_n|²/2.

The total norm squared of u_n is ‖ψ‖². Its jth component has norm ‖ψ‖/√n. Outside [ω_j/2,3ω_j/2] that component has norm at most √n ‖ψ′‖/(π ω_j) by differentiation after demodulation. Summing the errors gives o(1). Each octave intersects at most one such interval. Hence octave norms vanish uniformly at large frequency: first take n large, then handle the finitely many remaining controls by Plancherel. Yet for any fixed cutoff essentially the entire u_n mass eventually lies above it. The smooth baseline cannot cancel that escaping mass, by its vanishing high-frequency tail. Thus STG2 applies but the total derivative tail is not uniformly tight. This example has bounded first slew and does not claim to keep a prescribed transfer matrix.

## STG4 · PROVED · Explicit sufficient upper price

If the zero-extended t sections R(·,s) have total variations with L² norm Z over s, and V has vector total variation U₀, their transforms are bounded sectionwise by variation divided by 2π times absolute frequency, by integration against the distributional derivative measure. Thus d_ν(R)≤Z²/(4π²ν) and likewise for V. The high-separation cross term in STG1 now costs at most 2√2 X Z/(2πν), using its weighted regular norm. No extension error is needed for the upper bound since the square only increases on extension. Combining with UEF1,

    |ν²H−C(a)| ≤ [2X²+2(XL+YM)/π+(Z²+U₀²)/(4π²)+2√2 X Z/(2π)]/(4π²ν).

For the scalar contact of UEF2 one has |c|≤2.5, |c′|≤7 inside and |(cΦ)′|≤8.25. Each relevant section has variation at most 2·8.25+2·2.5 including both possible jumps. The [check](checks/) and [receipt](experiments/tail.txt) certify relative error below ten percent at ν≥10000 for that contact. This is a sufficient dimensionless threshold, not a necessary frequency for a detector.

## OPEN

Price the octave criterion for a prescribed multimode code with occupied inputs. Audit mathematical priority before claiming originality. No uniform finite-temperature or device conclusion follows.
