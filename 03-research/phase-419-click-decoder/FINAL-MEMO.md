# CLOSED · A decoder with a physical output for every letter stream

## Record check

[418-1](../phase-418-splitter-design/FINAL-MEMO.md) reopens at the digital interface. [Search](bibliography/). Priority OPEN. The adjugate cut and gain-tail allowance were chosen during implementation. No observed device data.

## CLD1 · PROVED · Interface and inversion

[decode.py](checks/decode.py) takes a list of 100000 integer letters after PBT1 thinning. Zero includes all nulls, 1 through 5 are port zero, 6 through 8 port one and 9 port two, in increasing bin time. Call decode(data) with its default private uniform draw. It returns the three populations then real and imaginary parts of upper entries 01,12,02 as nine fractions in one tuple, followed by the zero-based selected block and cut count. A custom pick is for reproducible tests only. The SPD3 assumptions include calibrated band shapes, an excitation-selective detector and a stationary response with predictable input phase jumps.

Use 45 blocks of 2222, with the ten remaining letters counted in the clipped gain. The code carries the reviewed DTR3 selector into this standalone file. For each unit letter invert the SPD1 DC matrix by back substitution. The first harmonic at port one contributes its corrected Fourier weight divided by √(uz) to entry 12 and minus √y times that to 01. Port zero contributes its first and second weights divided by √x and √y respectively. The Fourier phase is 2πk(floor(L/2)−j)/L. The absolute sine at integer index k times the inverse of 2 modulo odd L equals sin(πk/L) here, giving exactly PBT2's sinc correction.

For precision put P=10⁴⁰ and Q=10¹². The arctangent identity π=16 atan(1/5)−4 atan(1/239) follows by tangent doubling twice (119/120), then subtraction giving tangent one in the first quadrant. The 32-term alternating errors are bounded by the next terms, so rounded π error is below 2/P. Each square root floors within 1/P. The fifth-root cosines (±√5−1)/4 follow from the sum of fifth roots, the third-root cosine is −1/2. Nonzero computed sine magnitudes exceed 1/2, so their errors are below 4/P by difference of squares. For clarity, each nonzero harmonic component is a product of π, k/L, a trigonometric component, 1/c, reciprocal sine, reciprocal square root and optionally √y. Each factor has magnitude ≤5 and error ≤100/P (all square root divisors exceed .4). Telescoping bounds the error by 7·5⁶·100/P before rounding to 1/P. Thus even after the final block mean rounding each component is within 1/Q. DTR3 applies unchanged.

## CLD2 · PROVED · Trace and positivity repair

Write Y for the exact selected block and g for clipped gain. Work in units 1/Q. Initial rounding, trace adjustment and last diagonal correction start within 20/Q of the orthogonal trace-one projection of Y/g (input error ≤4/Q, gain ≥.8, component rounding ≤.5/Q, common shift floors by less than one unit, last correction at most two). This projection cannot increase distance to any density. Distance to I/3 starts below 16 by SPD2.

While X+δI fails positivity, δ=.001, bisect shifts on the integer grid until a positive semidefinite shift high is one tick above a failing shift. Testing all principal minors is exact (equivalently add a positive scalar identity, making the leading minors strictly positive, then take the limit). The upper bracket 32 suffices by the norm bound maintained below. At t=high+1 tick the shifted matrix is positive definite with smallest eigenvalue at most 2/Q. Divide its adjugate by its trace to obtain W, a density. The determinant central difference gives the adjugate exactly since each coordinate occurs at degree at most two, with off-diagonal derivatives doubled in the real Hilbert–Schmidt metric. Therefore

    k = tr(WX) = 3/tr((X+tI)⁻¹) − t ≤ 6/Q − δ.

Update X to X−k(W−I/3), restoring exact trace after component rounding with total norm error ≤5/Q. For every density τ the unrounded squared distance change is

    −2k(k−tr(Wτ)) + k² ||W−I/3||² ≤ −k².

For τ=I/3 it is at most −k²+2k/3. Rounding increases squared distance to I/3 by at most 161/Q while that distance before the step is below 16 in norm. Hence each iteration decreases its square by more than .0006, maintaining the bracket and terminating before one million steps. Total distance cost from all rounding is below .000006. Return (X+δI)/(1+3δ), a density. Its distance to any density is bounded by the previous distance plus 3δ√(2/3) by convexity about I/3. Thus for every τ the final distance is ≤||Y/g−τ||+.0025. No exact nearest-density solver is assumed.

## CLD3 · PROVED · Eight-jump risk with finite processing

The sharper POA1 gain argument for exact projection cannot simply be transferred to cuts. Instead let T be the nearest grid rotation of ηρ to Y. The DTR2 derivation through SPD3 bounds the RMS of (||Y−T||+|g−η|)/η by √.113922 < .338 before projection. Division now costs a further factor η/g. On η−g≤.021 this is ≤1+.021/.8. The predictable mean of each retained indicator divided by c differs from η by ≤2ε/c<.005. A downward deviation exceeding .016 after averaging these centered terms has probability ≤exp(−2N(.016c)²)<exp(−8). Indeed for a centered indicator the conditional log moment generating function and derivative vanish at zero and its second derivative is a tilted Bernoulli variance ≤1/4. Integrate twice, iterate conditional expectations and minimize the exponential bound at tilt 4(.016c). Clipping cannot worsen the one-sided event.

Use the RMS triangle on the good event and squared density diameter two on its complement. Since e>2.7 from the exponential series, the [receipt](experiments/decode.txt) gives

    risk ≤ [(1+.021/.8)·.338+.0025]²+2/(2.7)^8 ≤ .122770 < .125.

The fixed tests exercise ten constant-letter block repairs and a complete deterministic histogram stream for the ideal state with populations (1/2,1/2,0) and 01 entry −i/2. Endpoint cosine differences integrate its sine term. This is a rounded expectation fixture, not a random sample or independent hardware check. The guarantee concerns all three-band densities modulo ramps. It does not cover arbitrary timestamps before thinning, nor show that physical detectors meet the assumed tolerances.

## OPEN

Can finite timestamp quantization before thinning and realistic readout imperfections fit the remaining risk margin?
