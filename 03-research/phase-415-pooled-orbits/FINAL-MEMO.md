# CLOSED · A random interval without boundary labels

## Record check

[414-1](../phase-414-growing-phase-blocks/FINAL-MEMO.md) reopens for the full state and hidden boundaries. [Search](bibliography/). Priority OPEN. The smooth drift extension, choice of k and projection refinement followed initial bound inspection. The crude division by minimum efficiency on every term gave .152508 at k=3000 and four jumps, insufficient for separation.

## POA1 · PROVED · Uniform squared orbit risk

Take arbitrary three-band density ρ, independent copies with deterministic unknown ramps σ_i=R_{α_i}ρ as in BRF1. Allow r arbitrary jumps and circular increments at most L radians elsewhere. This concerns inter-shot phase slopes across bands. Keep MAT1 stationary apparatus, CBR2 tolerance and BRF1 nominal inverse Z including nulls, common η in [a,1]. Set a=.8, c=.4, S=231. Select one length k interval uniformly among N−k+1 starts independently of data. Form Y from the diagonal of the global Z mean and off-diagonal of the interval mean. Clip the global mean trace to [a,1] obtaining g. Report density projection X of Y/g. No angle estimation or pilot is needed.

For interval average μ of σ_i, choose a nearest interval member τ to μ for analysis alone. Its squared error is bounded by the mean squared deviation, equal to the sum of squared pair distances over unordered pairs divided by k². At lag h at most rh pairs cross jumps and each pair occurs in at most k−h intervals. Their squared distance is at most two. All others have squared distance ≤2h²L² by BRF1 (use two when hL≥1). Summing gives

    E ||μ−τ||² ≤ W = r(k²−1)/(3k(N−k+1)) + L²(k²−1)/6,

using sums of h(k−h) and h²(k−h) for h=1,...,k−1. All norms are Hilbert–Schmidt. Diagonals coincide exactly under ramps. Conditional on interval, each projected mean has bias at most 2εη√S relative to its ideal scaled component by BRF1. Diagonal and off-diagonal subspaces are orthogonal even when shots overlap. Thus centered variance is ≤ηV with V=S(c+2ε)(1/k+1/N). Adding conditional squared bias via the RMS triangle inequality gives

    E ||Y−ητ||² ≤ ηV + η²(√W+2ε√(2S))².

The projection condition gives ⟨Y−gX, X−τ⟩≥0. Expanding and using ||X||≤1 yields η||X−τ||≤||Y−ητ||+|g−η|, including zero error. By BRF1 the gain RMS error is at most H=(2ε+√((c+2ε)/N))/c. Since τ belongs to the target orbit, the expected squared orbit distance is at most

    [√(V/a+(√W+2ε√(2S))²)+H/a]².

This stays valid at vanishing coherences and repeated eigenvalues. It does not cover outcome-dependent phase paths.

## POA2 · PROVED · Conditional apparatus comparison

With the phase 410 tolerance ε=24((22/7)²/32)^9+(22/7)/9000, [exact upward rounding](checks/) at N=100000 gives ≤.107429 for four arbitrary jumps, L=0 and k=3000. With two jumps and L=1/15000 it gives ≤.089656. The longer k=5000 bound .126687 for four jumps is inconclusive. These are upper bounds, not measured errors. The marginal-only minimax lower bound .125 follows by restricting to the constant path and phase 414 segment. Hence strict separation holds over the full density class against that benchmark. It gives neither an absolute phase nor a comparison to all coherent signal controls.

## OPEN

Can multiple anchor intervals exploit redundancy without knowing boundaries or dividing by small coherences? Laboratory phase stability and apparatus tolerance still need independent validation.
