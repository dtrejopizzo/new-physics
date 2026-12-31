# CLOSED · Source erasure without an external flag
## Record check
[Coverage](bibliography/). Reopen [1697-3](../phase-1697-terminal-parity/FINAL-MEMO.md) at source loading. The cosine aperture, clean-class estimator and local weighting were selected during analysis. Priority OPEN.

## SC1698A · CONDITIONAL · Continuum reduction
Use independent fresh two-rail lines with empty unused modes, a single excitation with common temporal envelope f and rail state (I+xX+yY)/2 on the closed unit disk. The receiver extracts the same normalized mode g on both lines and discards orthogonal modes before the half mixer of [1655 C](../phase-1655-bank-law/FINAL-MEMO.md). A common pure-loss transmission η precedes extraction. Splitting f into g and its orthogonal residual and tracing the unused one-electron versus vacuum sectors yields a source qubit with probability p=η|〈g,f〉|² and vacuum otherwise. Assume unknown fixed p>0, ideal Bell bath and no source success flag. These are independent preparations, not adjacent translations on a common line.

For a concrete positive angular-frequency example use g=√(2/T) cos(πt/T) exp(−iω₀t) on |t|≤T/2, zero elsewhere, and take f the normalized band projection of g onto ω₀±B with ω₀>B. Fourier convention uses positive sign in the transform. Zero boundary values eliminate delta terms in the first weak derivative. Plancherel after demodulation gives second spectral moment π²/T² about the carrier. Outside-band mass is at most π²/(BT)² by integrating this moment. Hence BT≥4π ensures p≥15η/16. The gate has finite baseband rms width and peak envelope slope √(2/T)π/T, not a hard spectral cutoff. This presumes a full-line vacuum dilation for the gate, not a filled negative continuum or an implemented dot transfer.

## SC1698B · PROVED · Exact central information and strict flag penalty
For either axis i let z be its incident component. In the Bell basis of [1695 A](../phase-1695-capacitive-score/FINAL-MEMO.md) read charge and resolve the signed score in each of four classes. Use positive signs for positive score. The two single-charge planes pair identity with i, and the two remaining Pauli vectors, respectively. The probabilities of signs s=±1 are (w+s b z)/32:

|class|w|b|
|---|---|---|
|empty|8−6p|2p|
|double|2p|2p|
|identity plane|8+2p|6p|
|other plane|2p|2p|

Indeed the successful central weights times 16 are 2,2,10,2 by 1655 C, with signed coefficients given by multiplying by 1,1,3/5,1. The transverse derivative has zero diagonal by the π rotation around i on S and conjugate rotation on E. Affinity makes this exact throughout the disk. With vacuum input the bath electron exits on either side with equal probability. Losing it leaves E tracial and retaining it leaves the identity Bell vector. These add 8,0,8,0 in the same normalization. The single-sector signs and planes can also be resolved by separate aligned Pauli and transposed Pauli readings since left and right action agree on the identity plane and disagree on the other.

At the center the symmetric logarithmic derivative is the successful score scaled within each class to eigenvalues ±b/w. Indeed the central density stays diagonal in the Bell basis, and each coupled pair has diagonal sum w/16 while the derivative scales by p. On flags the central block is scalar. Thus the sharp per-use directional Fisher information is
    H(p) = Σ b²/(16w) = p/4 + p²/[4(8−6p)] + 9p²/[4(8+2p)].
For any effect M, differentiating its mass gives Re Tr M Lρ. Hilbert–Schmidt Cauchy with √M√ρ and √M L√ρ bounds its squared derivative divided by mass by Tr M LρL. Summing proves optimality even with known p. Product scores add with zero cross means, extending the directional bound to collective readings. At 0<p<1 the p score w'/w is sign-even, orthogonal to the sign-odd directional score, with positive information from double counts. The same fixed measurement attains H with unknown p at center. This does not assert joint attainability of two directional optima.

A success oracle gives 3p/5. Both contaminated classes have strictly larger denominators than p times their success weights for every 0<p<1, with unchanged numerators relative to the flagged informative contributions. Hence H<3p/5 strictly. Calibration cannot restore that missing bit. At p=1 equality holds, with nuisance on the boundary. An unknown relative rail phase instead rotates (x,y) without changing p. Oppositely rotating the input cancels it identically, so absolute phase then fails identification.

## SC1698C · PROVED · Finite reconstruction without a calibration oracle
Split 2m fresh uses equally between axes. The class law determines p from eight times double frequency in expectation. Each clean class (double or other plane) has conditional sign mean z. Their combined count K per axis is binomial with success p/4. Average clean signs, returning zero at K=0. Conditional squared error is (1−z²)/K for K>0 and z² otherwise, bounded by 2/(K+1). Integrating the binomial generating polynomial over [0,1] gives total disk squared risk at most
    16[1−(1−p/4)^(m+1)]/[(m+1)p].
Euclidean projection to the disk can only decrease it by the nearest-point variational inequality. No trials are dropped from cost. This conservative estimator does not attain H.

Alternatively form each axis average of s b(p̂)/w(p̂) divided by H(p̂), with p̂ eight times the pooled double frequency clipped to [1/m,1]. At fixed interior p the empirical frequencies obey the iid central limit theorem separately on each axis. At the center the signed population sums vanish classwise, so the derivative with respect to the plug-in argument vanishes. Taylor expansion on a neighborhood of p has bounded second derivatives and remainder of order in probability 1/m by finite multinomial variances. The resulting √m scaled errors converge jointly to independent normals of variance 1/H(p) each, accounting for the shared calibration estimate. This is a local split-design statement only.

## SC1698D · NUMERICAL · Synthetic check
[Exact replay](experiments/local.txt) checks likelihood normalization and central information on 100 rational captures. At p=15/16, H=3165/6004 versus 9/16 flagged. For η=1 and BT≥4π the clean estimator with 100000 uses has total mean square error ≤256/750015. No hardware advantage follows. Next replace empty unused modes by an occupied background and test whether charge still identifies capture separately from contamination. All gates OPEN.
