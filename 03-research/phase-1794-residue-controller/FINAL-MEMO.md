# CLOSED · Number-controlled phases under partial field access
## Record check
[Screen](bibliography/). Change the hardware of [1791](../phase-1791-quantized-drive/FINAL-MEMO.md), outside the quadrature class of [1793](../phase-1793-controller-uncertainty/FINAL-MEMO.md). Digit coupling, polygon interpolation and resource values selected during analysis. Priority OPEN.

## RC1794A · PROVED · Minimum fixed occupation for threshold secrecy
Use the interacting filled loop and conserved rail charge Q₁ of 1791 on its two sectors, ordering the charged sector first. Two degenerate boson modes of angular frequency ω share N photons. In the interaction picture take H/ℏ=Q₁ n g(t) with signal number n and
    g(t)=2π(1−cos(2πt/T))/(MT)
on [0,T], zero elsewhere. This is bounded self-adjoint on the whole fixed sector, commutes with the charge-preserving drift and adds no oscillator excitations to the sea. Cost above vacuum is Nℏω and the peak and slew of H/ℏ are 4πN/(MT) and 4π²N/(MT²). No absolute optical phase is used. A timing reference and an electronic readout axis still matter.

For integer M≥2 demand exact commands exp(−2πij/M), j=0,…,M−1, on the electronic coherence. The time evolution multiplies it by the program average of exp(−2πin/M). Extremality on the unit circle forces support on n=j mod M (positivity removes all other rows). Conversely this gives a product output for each command.

Tap each mode after use with the same vacuum beamsplitter power fraction 0<η<1. Require identical tap states conditional on every total tapped count L<d, d a positive integer. For input |n,N−n〉 expanding the transformed creation powers gives independent binomial counts on the two rails. Distinct n cannot interfere in these probabilities since equal tapped counts leave orthogonal remainders. Thus L is binomial(N,η) and the conditional probability all L came from signal is comb(n,L)/comb(N,L). At L=N the command is readable, so d≤N. Secrecy implies equal factorial moments through d−1.

Let F be the probability polynomial of n under uniform commands. At each nonidentity Mth root z, z^k F^(k)(z) is the command Fourier sum of the kth factorial moment divided by M, hence vanishes for k<d. Thus
    N ≥ d(M−1).
Equality fixes F=(1+x+…+x^(M−1))^d/M^d by degree and normalization. Conversely use the diagonal mixture conditioned on each residue. Fourier inversion gives equal moments, hence equal probabilities for every split a,L−a since the numerator comb(n,a)comb(N−n,L−a) has degree L. The outputs are diagonal. This proves sharpness for exact threshold secrecy only. Direct encoding n=j fails already at L=1 for d≥2.

## RC1794B · PROVED · Leakage beyond the threshold
At equality sample d independent uniform digits in 0,…,M−1 conditioned on their sum modulo M being j. Load their sum as n. For counting only, split the photons into virtual blocks of M−1 with each digit the signal population. Independent thinning then summation gives exactly the two physical binomial laws by multiplication of generating functions. Each block total is independent of all digits. If any block is unseen, the other digits remain jointly uniform under every command because the missing digit can complete any residue. Thus even the refined classical record has a common component of weight at least 1−δ where
    δ=[1−(1−η)^(M−1)]^d.
The physical tap is diagonal, so every pair has half trace distance ≤δ, also for mixtures and unequal weaker taps by further attenuation. At full access distinct commands are perfectly readable. The proof excludes preparation records and taps during control.

## RC1794C · CONDITIONAL · Continuous reconstruction
Assume fresh independent isolated programs, the fixed electronic orbit of [1787 A–B](../phase-1787-private-visibility/FINAL-MEMO.md) including command-independent noise, even M≥4, and access only to rail and tap. For exact opposite grid challenges the product triangle bound gives D≤V+δ where V is rail visibility. With private fair signs and compulsory guesses (random fill on erasures), acceptance through 250 errors in 100000 calls falsely certifies V>.9938−δ with probability below .01 by 1787 B. Honest power carries over from 1791 C only under its additional visibility, efficiency and independence assumptions.

For any θ privately mix commands to give c exp(−iθ), c=cos(π/M). The regular polygon contains this disk because each side is distance c from zero. Discard program and tap. By linearity the electronic joint state and rail have their ideal off-diagonals multiplied by c. Apply the fixed isometry of 1787 A to this rail. Against the **ideal** joint orbit the error in full trace norm is W(1−cV/r)≤1−cV since W≤r≤1 (constant orbit if r=0). Against the actual mixed orbit it is cW(1−V/r). This is existence of a state-dependent recovery, without an implementation or calibration guarantee. Exact unit contrast at off-grid angles is impossible by the same extremality argument. The calibrated signs use exact grid vertices.

## RC1794D · NUMERICAL · Exposure
[Replay](checks/local.py) checks all 40 residue moment lists through order eight and rounds rational bounds upward using cos x≥1−x²/2 and π<22/7. At d=8, N=312 and η=.01, δ≤.000123 and certified ideal error ≤.009390. Peak times T is below 98.058 and slew times T² below 308.180. These dimensionless demands do not establish a feasible device. The next decisive test is whether mode-dependent coupling or loss during the pulse exposes the command or destroys the orbit. No macroscopic advantage over optimized marginal receivers follows.
