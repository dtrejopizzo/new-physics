# CLOSED · Exchange before time reporting

## Record check

[509-1](../phase-509-clock-smearing/FINAL-MEMO.md) reopens with two synchronized input rails. [Search](bibliography/). Priority OPEN. The stability metric, edge sequences, broad-noise obstruction and finite allocation are post-design. The comparison to [424](../phase-424-exchange-inversion/FINAL-MEMO.md) changes both the preparation geometry and the measured variables. Exchange as an overlap measurement is prior technique.

## XCD1 · PROVED · A clock-independent diagnostic

Use a compact positive band, written in envelope angular frequency coordinates [−π,π]. Prepare independent identical one-electron states ρ in orthogonal input rails with synchronized waveforms, spin polarized, no other populated detector modes and an energy-independent balanced splitter acting before the time-tag error. Label the output ports ±. Assume number resolution, correct pair assignment without arrival timing, and for now complete collection. A uniform random ordering of two energy reports x,y defines a symmetric joint density. Let S=1 for different ports and −1 for the same port. Then

    E[S 1_{(x,y) in B}] = ∫_B |ρ(x,y)|² dx dy,
    Pr((x,y) in B) = ∫_B p(x)p(y) dx dy,

where p is the energy density. Indeed for pure input modes f,g the creation operators transform with columns (1,1)/√2 and (1,−1)/√2. Anticommutation makes the different-port density |f(x)g(y)+g(x)f(y)|²/4 after summing port assignments and randomizing order. The corresponding same-port expression uses the minus sign. Subtraction gives the real cross product. Independent spectral mixtures give |ρ(x,y)|². For trace-class inputs the argument extends by summing nonnegative component probabilities; the kernel expansion converges almost everywhere by Cauchy–Schwarz with p. Thus E S=tr ρ² even without resolving energy.

Let K be the full effective state from ideal single-copy delay data with constant compensated response as in TSM3. With time error τ+J the characteristic multiplier is exp(−iτu)χ(u), u=x−y, χ(u)=E exp(−iuJ). Hence

    tr ρ² − tr K² = ∫ (1−|χ(x−y)|²) |ρ(x,y)|² dx dy.

The gap is strictly positive for every nondeterministic J. Equality |χ(u)|=1 implies exp(−iuJ) is constant almost surely, hence u times the difference of any two support points belongs to 2π times the integers by continuity. Two distinct points restrict such u to a countable set. The nonzero Hilbert-Schmidt kernel has positive squared mass off these lines. A fixed shift alone is invisible. This tests downstream clock smearing against the alternative that K itself entered the splitter with an exact clock. It cannot label all physical causes of mixing.

## XCD2 · PROVED · A stable continuum inverse

Fix τ=0 or undo a known offset. Suppose J is symmetric with RMS ≤σ. For |u|σ≤π the bound χ(u)≥cos(|u|σ) follows by Jensen applied to cos(√v) continued by −1 for v≥π². This minorant is convex and decreasing since sin t/t decreases through π. For σ≤1/4, χ is positive almost everywhere on the accessible gaps. Thus

    ρ(x,y)=√A(x,y) K(x,y)/|K(x,y)|,    A=|ρ|²,

setting zero where K vanishes. This identifies an arbitrary mixed continuum state from the two complete population records without knowing the jitter distribution. A is the signed exchange density in XCD1. No pointwise estimate from finitely many counts is implicit.

For two admissible explanations with σ<1/4 let c=cos(2πσ). Then

    ‖ρ₁−ρ₂‖²_HS ≤ ‖A₁−A₂‖₁ + c^(−2) ‖K₁−K₂‖²_HS.

Indeed the squared difference of two complex numbers splits into squared radial difference and the product of radii times squared unit-direction difference. Bound the former by the absolute difference of squared radii. Effective radii retain at least c times each radius with unchanged directions. Integrate. On a known common rank-r support, trace distance is at most √r/2 times the resulting Hilbert-Schmidt bound. No dimension-free converse to trace-norm domination is used.

The angular factor is sharp. Choose equal superpositions of two disjoint normalized bumps approaching opposite band edges with opposite relative signs. Their exchange laws agree and they are orthogonal. With J=±σ equally likely their kernel difference lives on the cross rectangles, where cos(σu) converges uniformly to c. The norm ratio tends to c. At σ=1/4 the inverse therefore lacks uniform Hilbert-Schmidt continuity despite population uniqueness. The sequence uses growing temporal extent.

## XCD3 · NO-GO · A blind frequency interval

For any RMS budget σ>1/2 choose π/σ<L<2π. In the gap variable use the unit function g(v)=√(2/L) sin(πv/L) on (0,L), zero elsewhere. Take the jitter density to be the squared modulus of its unitary Fourier transform. It is symmetric since g is real. Its second moment is ‖g′‖²=π²/L² by Plancherel and zero endpoint values. Its characteristic function is the autocorrelation of g by translation, vanishing for |u|≥L.

Choose disjoint smooth spectral bumps inside the band whose cross gaps exceed L. Equal superpositions with arbitrary relative phase have identical p and A because their energy supports are disjoint. All effective K coincide since cross terms are killed. Opposite phases yield orthogonal states. Even adding known relative delays to the exchange test only multiplies its signed integrand by a cosine, since the two input kernels differ by a translation phase. Neither these data nor marginal energy measurements restore the phase. This concerns the specified probes and downstream single-copy time noise. The interval 1/4<σ≤1/2 is not classified.

## XCD4 · PROVED · Paid purity estimation and its limits

Use 50000 independent pairs, each electron independently registered with identical efficiency ≥.8, irrespective of port, energy or coincidence. Accept only complete pairs. Assume no dark counts or false pairing. Keep the first 30000 accepted pairs and average S. Shortage probability is at most exp(−2(50000·.64−30000)²/50000) by Hoeffding. Conditional on acceptance the signs remain unbiased and independent. The two-sided deviation probability above .02 is at most 2 exp(−30000·.02²/2). The [check](checks/exchange.py) and [receipt](experiments/exchange.txt) give combined failure below .005 uniformly over ρ. This uses all 100000 electrons for purity alone, without estimating K, A or a detector calibration.

For an explicit TSM3 comparison take a pure flat spectrum on the envelope band and J=±1/2 equally likely. The two translations are orthogonal by integrating exp(iω) against uniform frequency. Thus K has purity 1/2 whereas the input has purity one. The same one-copy records arise from input K without jitter. Threshold .75 separates the two explanations using the preceding estimate. More generally the estimate concerns a continuous purity parameter. The phase of a deterministic source translation is still absent from both K with compensating clock offset and A. If the random translations act independently before the splitter, both inputs already have state K and the diagnostic cannot tell how that mixture arose. Pair synchronization and placement of the clock noise are essential.

## OPEN

Can energy-resolved exchange plus digital delay counts yield a finite-risk reconstruction without estimating an unrestricted two-dimensional density? Also open is the exact RMS threshold for population nonuniqueness.
