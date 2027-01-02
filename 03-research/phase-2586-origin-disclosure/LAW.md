# Which baseline information matters?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [IR2585](../phase-2585-intrablock-reference/LAW.md), [HE2574](../phase-2574-hidden-exchange/LAW.md). Reopen the hidden-origin assumption, keeping the hidden frequency choices. Local access includes coherent spectral transformations.

## OD2586A · CONDITIONAL · Model
Keep the IR2585 joint strategy and independent band choices. Permit an arbitrary law of baseline histories independent of β, even a deterministic common origin, plus any classical log derived only from those origins. Feedback remains preset with mean cosine at least .95. For lower bounds restrict to zero feedback, which belongs to that family. The local receiver gets all particles ungated with delay removed. Per-block information comparisons below refer to this ideal zero-feedback submodel and one signal plus one standard.

## OD2586B · PROVED · Oracle comparison
Reveal the entire baseline history to the local receiver. Even replace every standard by a signal with known origin, for T=50000 signal slots. At zero feedback, conditioned on the log, HE2574C gives transposed information a²/(2d) per signal. Indeed on each slot the two uniform vectors have total weight q=1/(2d) and their normalized radius is a. The transposed remainder is diagonal. Additivity and the uniform β integration of PE2572C give worst squared chord risk at least 1/(1+T q a²), uniformly for any origin history. The schedule is preset, with arbitrary joint PPT readout across banks. This stronger comparator can regenerate standards locally by shared classical draws at known phases. Partial logs cannot help more. The joint upper bound of IR2585C holds conditional on every preset history independently of any log, so also after averaging. This does not preserve the much larger blind-component lower bound under disclosure.

## OD2586C · PROVED · Local scaling with partial logs
For independent identically distributed origins and separate independent log channels, write μ=E[exp(iθ)|log] and h=E|μ|². Within the auxiliary transposed product, only a signal in its two-dimensional active sector can carry β. If the standard is inactive, the conditional signal radius is a|μ|. If both are active, revealing θ bounds information by a². Thus the PPT Fisher information per block, averaged over the log, is at most

    a² [q(1−q)h + q²].

This bound adds over independent blocks even for joint PPT effects. If μ=0 for every log, double transitions of opposite signs retain radius a², and equal signs retain a² times the modulus of the conditional second harmonic. Their masses are each q²/2 by the four equal diagonal entries in the double-active sector. This recovers IR2585's weight q²/2 for uniform unlogged origins and checks the normalization independently.

For a local lower bound measure each source's band index in the same discrete Fourier basis without measuring its rail, and keep equal Fourier outcomes. For each fixed input tuple the two outcomes are independent uniform since tracing the rails leaves a diagonal label mixture. On equality the two odd histories acquire identical Fourier factors, so the normalized rail state has odd coherence a exp(iγ)/4. Local equatorial sign products therefore have mean (a/2)cos(γ+α). On the signal this gives local quadrature information a²h/(4d) using the log. Alternatively retain equality on both slots (probability 1/d²), use a shared uniform analyzer rotation plus a fixed relative angle, and discard the common rotation. The product of the two sign products then has mean (a²/8)cos(β+relative angle) by trigonometric averaging. Local quadrature gives a⁴/(64d²) per input block. These are pointwise Fisher designs. Their maximum matches the upper dimension order h/d+1/d² at fixed a>0. No claim of optimal constants or of physically priced Fourier mixing.

## OD2586D · NUMERICAL · Cost
At d=128 and a=.8, the expanded oracle lower bound is 1/126. With only 25000 signals and the mandated 25000 references it is 1/63.5. The [check](experiments/control.txt) compares the larger comparator budget to IR2585's .004680 joint upper bound. The worst-case ratio remains below .590 even when all 50000 local slots are signals. Both sides use 100000 incident electrons in the ideal model.

## OD2586E · NO-GO · One bit is not a unique resource
For uniform origins, the fair flag sign(cos θ) has h=4/π² by integration. The equally fair flag sign(cos 2θ) has h=0 by π-periodicity, but its second harmonic is nonzero. Hence equal-length baseline logs can have different dimension exponents. The quadratic suppression is not universal over partial logs.

## OD2586F · NUMERICAL · Replay
[Checks](checks/control.py) verify constants and Fourier character indices. No experimental or novelty certification.
