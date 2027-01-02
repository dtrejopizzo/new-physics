# Reading operator degree through randomized spectator occupations
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2546](../phase-2546-three-kick-memory/LAW.md), [2545](../phase-2545-interacting-echo/LAW.md), [2544](../phase-2544-binomial-reconstruction/LAW.md). Change the input of the bath channel rather than adding a fourth kick. This tests the intervening map with trusted nonlinear probes.

## SD2547A · CONDITIONAL · Experimental contract
Use IE2545A's tracial aperture gate algebra with no coupling to its purifying complement during the sequence. On each fresh group replace spectator c₁ by a fair randomized occupation r using a swap with a prepared vacant or filled mode. Discard the displaced mode. The preparation label must not control the dynamics by a side channel. This costs one prepared mode per group, 198656 swaps in the BR2544 schedule. All other gates remain in independent half occupations. Apply exp(iπKn/2), then an independent bath channel with Heisenberg map T, then the same kick again. The alternative has T(O)=W* O W at λ=π/2. The tested mixture chooses any quadratic evolution with a distribution independent of r, source and settings. It may mix spectator and probe modes and include pairing. The coupling pulses themselves are not quadratic nulls.

Require fixed shared response within each reader, the JB2531 pairing and BR2544 independent visits, with additional conditional TV error ≤1/25000 for every label and setting about the predicted readout. No conclusion assumes an experimentally verified swap or isolation.

## SD2547B · PROVED · A degree selector
Write Z=1−2n and Z_j=1−2c_j* c_j. The prepared density relative to normalized trace τ is I+(−1)^r Z₁. For branch difference two the second kick inserts Z, and the first pair of branch factors can be joined by cyclicity because the initial density commutes with n. Thus the mean-line multiplier is
    F_r=τ((I+(−1)^r Z₁) Z T(Z)).
This derivation also holds for noisy channels by applying T to the second insertion. The contrast multiplier is one by unitality. Averaging gives F=τ(Z T(Z)), and multiplying the signed hit by (−1)^r before averaging gives G=τ(Z₁ Z T(Z)). Both are real by trace cyclicity. With several independent fair replacements the sign product on any finite subset S selects τ((∏_{j in S} Z_j) Z T(Z)) by expanding the product density.

Each parity is a product of two distinct Majorana fields times a unit scalar. Distinct ordered Majorana monomials are orthonormal for the trace inner product: a nonempty reduced product has zero trace by conjugating with one of its factors for even length or an unused Majorana for odd length. Finite gate words are dense in the trace Hilbert space. A Bogoliubov transformation sends each Majorana to a real linear combination of Majoranas, with norm convergence by the CAR for square-summable coefficients. Hence the image of Z belongs to the closed span of degrees zero and two, also after probabilistic mixing or adjoining independent even ancillary modes and taking their expectation. Every nonempty selector therefore vanishes. By orthogonal projection the squared norm of the degree 2+2s part of T(Z) is at least the sum of squared selectors over |S|=s. This is a one-sided test: off-diagonal monomials can escape these projections.

## SD2547C · PROVED · Infinite hierarchy in the interacting lead
Condition on the binary digits of X as in IE2545B. The two-time parity correlation is 1−sin²(λX)=cos²(λX). Thus F=1/2, and G is the integral of cos²(πx/2) over the first half of the unit interval minus the integral over the second half, giving 1/π. The degree-four squared weight exceeds .101, since T preserves trace norm in the Hilbert space sense of the τ-weighted 2-norm here and ||Z||₂=1.

For every nonempty finite S the selector is
    (1/2) Re[(2i/π) ∏_{j in S} (−i tan(π/2^(j+1)))].
Indeed the unweighted expectation of exp(iπX) is 2i/π. Each weighted digit replaces (1+exp(iπ/2^j))/2 by its difference counterpart, giving the indicated ratio. Thus all odd subset sizes give nonzero coefficients and the operator has no finite degree cutoff. This last statement uses the ideal infinite spectator generator. The one-bit experiment alone cannot certify that entire hierarchy.

## SD2547D · NUMERICAL · Joint finite experiment
Use the standard-role BR2544 score with Y replaced by (−1)^r Y and the ordinary role tables for both angles. Define B(d) as in TK2546D. For a prespecified null |G|≤b, the score mean modulus is at most qRb(1+C₀)+4ε, since the primary window modulus is ≤1. Under C it is at least qR(7/22)(W₀−C₀)−4ε. Hit probabilities are unchanged before leakage. The eight-direction bound gives false rejection at most
    8 B(.923t−qRb(1+C₀)−4ε).
The miss bound is B(qR(7/22)(W₀−C₀)−4ε−t). Ordinary mean gain 1/2 and contrast gain one yield combined angular failure ≤.006490 at radii (.31,.08) radians. Choose one row before collecting the 99328 bundles.

| Null b | Reject above t | False rejection upper | Miss or angular failure upper |
|---|---|---|---|
| 0 | .006 | .024311 | .006712 |
| .04 | .0083 | .028321 | .033528 |

The second row tests even small transfer, implying a test of degree-four squared weight ≤.0016 under B. No observed data enter these power bounds. Ordinary reconstruction is guaranteed under the specified alternative, not every null.

## SD2547E · NO-GO · Dependence and classical memory
Let a controller read r or the occupation it encoded, sample x uniformly in [r/2,(r+1)/2], and implement the corresponding quadratic hopping. This reproduces the alternative exactly on system records since the selected bath occupation is conserved. Even a classical phase sampler can draw the two occupation bits conditional on x by IE2545C. Thus the result excludes random quadratic channels chosen independently of the prepared input, not a controller with feedback or arbitrary classical positive mixtures. Under the fair design the marginal gate state is tracial, so failing to enforce independence can conceal this distinction. This does not close the strict witness gate.

## SD2547F · NUMERICAL · Replay
[Control](checks/control.py) accepts standard rows via reject(rows,threshold) with integer settings, spectator bit and signed mean hit including misses. The supplied default is the zero-transfer test. Pass cut for the stronger test. [Results](experiments/control.txt) are rational upper bounds in ppm, not experimental measurements. Priority open.
