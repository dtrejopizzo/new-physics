# CLOSED · Finite words and endpoint reset

## Record check

[Design](DESIGN.md), [background](bibliography/), [ZOH1–3](../phase-119-sampled-register/FINAL-MEMO.md), [PLC2](../phase-118-pole-certificate/FINAL-MEMO.md). Same waveform, damping class, pulse, port and scoring model. This is a model input table. Electrical transduction to voltages remains unspecified.

## DAC1 · PROVED · Rational decay and rounding in trajectory coordinates

Set n=160. Choose τ=1/[n log(74/73)] so a cell retains exactly 73/74 of its initial pole value. Let q_j be the nearest integer to 2048 a(j/n), including exact zero endpoints. Drive the first coupling component with the signed integer 74 q_{j+1}−73 q_j divided by 2048 and the other component with zero. Induction on the pole equation gives exact nodal values q_j/2048, including terminal zero. Between nodes the difference from the exact-node held trajectory is a convex combination of the two knot errors by exponential interpolation. Its absolute value is at most 1/4096. The first interval obstruction in ZOH1 still applies to waveform equality.

Let t_j round n times 1024 times a quadrature estimate of the cumulative integral of w through the jth node. Program the internal angular rate (t_{j+1}−t_j)/1024 in that cell, with iH equal to this rate times J in normalized units. If each prefix integral error is at most Q, deviations of the piecewise linear primitive from exact-node linear interpolation are at most Q+1/(2048 n). The rotating frames coincide at the final time, so comparing primitives relative to that endpoint costs at most twice this bound. Add these radial and angular errors to E and L of ZOH2 respectively.

## DAC2 · NUMERICAL · Drive table

[Commands](experiments/commands.csv) use zero-based cell indices. Divide the second column by 2048 sqrt(T) for the physical drive, and the third by 1024 T for the angular rate. Hold each pair for T/160. Peak absolute words are 64248 and 28629, fitting signed 17 and 16 bits respectively. The [program](checks/dacwords.py) emits the complete table after three diagnostic lines in the [receipt](experiments/dacwords.txt).

The program reproduces the PLC2 interval arithmetic and ZOH3 derivatives with reciprocal pole time enclosed by alternating log sums. It uses 5120 equal integration cells, 32 within each hold. Write z=a²/2+2θ' B/D. Differentiating w'=wz gives

    w'' = w [z² + a a' + 2 θ'² ((D−A)/D+2(B/D)²)].

Each cell contributes its upper bound on |w''| divided by 24 times 5120 cubed to the composite midpoint error by integrating the second-order Taylor remainder. Summing absolute bounds covers every prefix. The check encloses the midpoint sums and knot amplitudes before validating integer rounding. The cumulative integration error is below 752 parts per billion of a radian. With the finite words the nominal map error relative to the continuous ideal is below 0.002594. The full UCR2 branch lower bound exceeds 0.940684 with nominal clock and pole. This is a sufficient margin, not a robust engineering tolerance by itself.

## DAC3 · CONDITIONAL · Clock and pole stress test added after synthesis

Permit independent shifts of interior command boundaries by at most j=10^(−6) aperture units, keeping order, endpoints and levels fixed. Allow relative pole-time error at most ρ=10^(−6), constant within each shot. Assume the register can be disconnected exactly at the end even if the perturbed coupling has not returned to zero. This extra switch is not needed for nominal reset. Retain the stationary conditions of UCR2.

A shifted hold changes a command in L¹ by at most j times the sum of the interior jump magnitudes. The drive and angular sums are 89654/2048 and 6187/1024. Let p be the actual pole time ratio. Its causal convolution kernel exp(−x/p)/p has L² norm 1/sqrt(2p) below 1.05. Its derivative with respect to p has L¹ norm at most 2/p by integration. Thus by convolution and the nominal drive norm bound 32 the L² radial discrepancy is at most

    b = 1.05 j (89654/2048) + 64ρ/(1−ρ).

Compare the two held dynamics directly, without changing frames. The coupling errors remain along the same real column, so the skew term of ZOH2 vanishes. The changed internal Hamiltonian contributes its integrated operator difference since the register norm is at most one. This gives extra map error at most b+b²/2+j(6187/1024), below 0.000116014. Subtracting four times that error leaves branch contrast above 0.940220. The arbitrary-occupation phase guarantee is unchanged.

At the 300 mK reference aperture near 20 ps the allowed edge displacement in this sufficient test is about 20 attoseconds. Neither this tolerance nor 160 updates is proved necessary. The construction does not establish laboratory feasibility. A different architecture must be compared if these control requirements are impractical.
