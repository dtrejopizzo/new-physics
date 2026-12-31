# CLOSED · Shorter observation by changing the source code

## Record check

[437-1](../phase-437-pure-contrasts/FINAL-MEMO.md) reopens with redesigned slots. [Search](bibliography/). Priority OPEN. The RMS extremum and particular gate grid were added after design. All times below are in T, energies in h/T with Fourier kernel exp(−2πiet).

## NYX1 · PROVED · Exact exchange at fixed band width

Keep the three disjoint positive bands of width W=4/9 spaced by one. In each band replace the rectangular amplitude of both inputs by the translate of

    g(e)=cos(πe/(2β))/√β on |e|≤β, zero elsewhere,
    β=W/2=2/9,  d=1/β=9/2.

Preserve arbitrary complex band coefficients. On [0,β] the intensities at e and e−β sum to 1/β. Thus folding any translated intensity modulo β gives the uniform probability density. Every nonconstant integer delay harmonic integrates to zero, including the slot overlap. Products across bands vanish pointwise. This proves exactly the same port and exchange law as [FER1](../phase-429-finite-exchange-router/FINAL-MEMO.md) by integrating its finite trigonometric polynomials. Arbitrary constant arm phases retain the same harmonic calculation. The seven-path maximum delay doubles to 27. Total spectral span stays below 5/2, so FER3's skew cost stays valid.

At the old critical spacing d=1/W, requiring all integer translates orthogonal forces a uniform intensity by uniqueness of Fourier coefficients on the band (trigonometric polynomials are dense in continuous periodic functions). This precludes continuous taper to zero. This obstruction concerns all translates, not just the seven-path receiver.

## NYX2 · PROVED · Sharp single-band RMS and finite tail

For a normalized single band, minimize the second time moment about a chosen center, absorbing that center into a linear spectral phase. By Fourier differentiation and Plancherel, finite moment requires the zero extension to have square integrable weak derivative, hence zero endpoint traces. The moment is the derivative norm squared divided by 4π². In the orthonormal Dirichlet sine basis on the band this is the sum of n²/(4W²) times squared coefficients for n≥1 (integrate by parts into the cosine basis, whose constant derivative coefficient vanishes). Equality at 1/(4W²) requires precisely g up to constant phase after centering. This optimizes RMS, not finite-gate survival.

Correction on 2026-12-27. The initial transform omitted 1/π. Its loose tail gave .114891 at R=28. The corrected grid retains the factor. Direct exponential integration gives

    ĝ(t)=cos(2πβt)/(4πβ^(3/2)(1/(16β²)−t²))

with removable poles. For L=R−1−.0001>1/(4β), bound the squared modulus outside L by
1/[16π²β³ t⁴(1−1/(16β²L²))²]. Three translated bands cost a factor at most three by Cauchy–Schwarz. Integrate both tails and sum two occupancies as in FER3 before unitary recombination. The missed-pair probability is at most

    l=1/[4π²β³ L³ (1−1/(16β²L²))²].

This holds by mixing for all states within the redesigned slots. Out-of-code leakage is excluded.

## NYX3 · PROVED · Finite reconstruction

Use PCT3–4 unchanged except for l, with the same protected coin, phase errors, iid isolated attempts, gain model, within-code deviations and 99990 electrons including references. The [check](checks/) adapts the PCT4 rational calculation. Columns in the [receipt](experiments/pulse.txt) are R and upper bounds on variance, absolute bias and total squared Hilbert–Schmidt risk in millionths. R=14 gives risk ≤.113073 in a gate of 7d+28=59.5 per attempt. R=12 is inconclusive. The score estimates the redesigned qutrit, with no claim of a lossless physical converter from old inputs.

## OPEN

A shorter certified gate than 783.75 comes at twice the delay depth and a different preparation. Gate duration excludes inter-attempt isolation. Can a train of successive pairs meet the same risk under coherent inter-attempt exchange? Hardware, throughput and global optimality remain open.
