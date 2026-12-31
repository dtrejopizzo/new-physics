# CLOSED · Calibration through the correlated channel
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1428-3](../phase-1428-priced-reference/FINAL-MEMO.md). Use the same disk, fixed [1427](../phase-1427-band-clock/FINAL-MEMO.md) ports, common |δ|≤d=0.13 and the full unknown stationary r interval [−0.91,−0.89]. All 100000 triples come from one chain. The signal uses 47 consecutive clock blocks, then two runs each of 64 discarded triples and 2936 retained pilots. Discards are actual attempts. The last 6000 slots use the known X eigenstate before rotation through precisely the same addition, rotation of b,c, loss and failure channel. The only change of input is from unknown to programmed. No phase reference bypass. The measurement Y basis remains trusted. Use at most the previous pause allowance with programming assumed to fit.

## GP1429A · PROVED · Pilot moments
First work on ideal coded ports. Measure the [1413](../phase-1413-common-attenuation/FINAL-MEMO.md) Y observable directly, without kicks or orientation swaps. Use Pauli Y on the one-electron a,b sector and the imaginary off-diagonal coupling from bc to √3 l ab + m ac in charge two (upper column −i times this vector), zero elsewhere including failure. Here l=66/227 and m=146/227. Independently reverse signs with probability 0.01. The 1413 rows apply through the full Bloch disk since each conditional expectation is linear in the input density and the squared observable has no cross entries between the input images. In particular a pilot with transverse coordinates (cos δ,sin δ) has conditional mean v d_i sin δ and second moment V_i, v=0.98, summing all rows for word i.

Write G(t)=v E d_i, V(t)=E V_i at t=−r. The left spin coefficient of d_i equals its mean and the right equals P+B d_b−A d_c>0 with the 1413 weights. By the binary transition law, two conditional slopes h triples apart have covariance equal to the product of these facing coefficients times r^(3h−2). The weighted sum over h is nonpositive by alternating decreasing magnitudes including multiplicity 2936−h. Conditional readouts factor given the word. Thus the mean report in either run divided by G(0.90) has expectation μ=G(t) sin δ/G(0.90) and variance at most q=max V(t)/(2936 G(0.90)²), or any upper enclosure thereof.

All three averaged functions are quadratic in t. Their range lies between the extreme Bernstein coefficients on the interval, namely endpoint values and twice midpoint value minus half the endpoint sum, by expansion in (1−u)²,2u(1−u),u² on rescaled u. [Check](checks/local.py) certifies positivity above, relative gain error e≤0.005293132 and q≤0.002017273. No r estimate enters the decoder.

## GP1429B · PROVED · Dependence and inverse rotation
The distance in total variation from three independent stationary segments (signal and two retained runs) is at most 0.91^193. Across each guard there are 193 spin transitions. Given the preceding endpoint, the next starting spin has bias r^193 times that endpoint and hence distance |r|^193/2 from uniform. Couple sequentially, summing the two errors. Within segments the transition and conditional quantum preparation kernels are unchanged. This comparison holds for the full record including correlated signal decoding, with fixed parameters.

In the independent comparison let U,W denote the two normalized run averages and H=1−UW/2−i(U+W)/2. Then

    |E H−exp(−iδ)| ≤ b = ed + e(2+e)d²/2 + d⁴/8,
    E|H−E H|² ≤ Q = q/2 + [2(1+e)²d²q+q²]/4.

Indeed the imaginary mismatch is ≤ed. The real mismatch uses |μ²−sin² δ|≤e(2+e)d² and 1−sin²δ/2−cos δ=(1−cos δ)²/2. For the variance expand the product into centered independent variables and their product, orthogonal in second moment. Real and imaginary squared errors add.

## GP1429C · CONDITIONAL · Common source gap
Under the 1413 clock assumptions, the 1428 block argument applies with 47 replacing 49. All within-block signs remain balanced and interblock signal covariance bounds hold for any number of blocks. The disk-projected complex report Z for the rotated signal has risk ≤0.000134598 times 50/47, root <0.011967. Return HZ projected onto the disk. In the independent comparison center H conditionally on Z, apply Minkowski to the remaining bias and use |Z|≤0.1. Restore dependence and finite capture by the bounded loss 0.04 and BC1427A. Thus

    risk ≤ (0.011967+b/10)² + Q/100 + 0.04(0.91^193+10^−8)
         < 0.000155433.

For the control fix r=−0.90 and δ=0. Even if pilot outputs reveal correlated occupancies, [1426](../phase-1426-separable-frontier/FINAL-MEMO.md) already grants the entire word. Conditional on it, programmed pilots carry no target derivative. The same bound applies for any predetermined allocation of up to 101000 triples between signals and such pilots. Finite capture costs at most the previous transfer allowance. Hence separable minimax risk >0.000160365 and the reduction exceeds 3 percent. [Receipt](experiments/local.txt).

This is a worst-case comparison, not a pointwise ratio. It prices calibration attempts but assumes a common stationary phase, accurate programming, independent readout flips and access to the prescribed ports. It does not derive a causal coupler. Next test the physical cost of extracting the three finite time modes per slot with bounded coupling. All gates OPEN.
