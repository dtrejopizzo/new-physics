# CLOSED · Thermal price of comparing the entire noise input to vacuum

## Record check

[Repeated streams](../phase-170-repeated-stream/FINAL-MEMO.md), [pulse](../phase-169-smooth-heralds/FINAL-MEMO.md), [thermal context](bibliography/), [check](checks/). Unlike 039-278 the comparison includes the correlated input of the adaptive experiment. Priority OPEN.

## TST1 · PROVED · Exact infimum for the noise register

Use RST1 with M=400000 slots, t=199/200, δ=1−t. In each independent incoming line take the gauge invariant quasifree covariance given by Fourier multiplication by F(ν)=1/(1+exp(Bν)), with dimensionless angular frequency ν relative to the chemical potential in carrier units and B=ℏΩ/(k_B Θ)>0. Each fresh independent receiver d starts in thermal equilibrium at ν=1 with occupation p=F(1). Keep the source and controls as in RST1. Only e=(√t b+d)/√(1+t) enters c=−t a+√(1−t²)e. Orthogonal completion as in RST1 therefore permits discarding the complementary noise coordinates before any decisions.

These M orthonormal e modes have gauge invariant quasifree covariance K=(t K_b+pI)/(1+t), by linear restriction of Wick determinants. Their half trace distance D to vacuum equals 1−det(I−K). Indeed number symmetry isolates the vacuum block and diagonalizing K gives vacuum weight equal to the product of hole probabilities by expanding the product of vacancy projections and applying Wick.

For every normalized real envelope modulated at the common carrier, the spectral density about ν=1 is even. With z=exp(B)>1 and w=exp(Bv), the difference F(1+v)+F(1−v)−2p has numerator z(z−1)(w+1/w−2) over (1+z)(1+zw)(1+z/w). Hence every diagonal of K exceeds p strictly for square integrable pulses. The Gram volume inequality for I−K bounds its determinant above by the product of its diagonals (orthogonal projection only shortens each successive vector). Thus

    inf D = 1−(1−p)^M.

To prove sharpness, dilate SGH1 to length L on disjoint slots. For any normalized superposition g of incident modes, disjoint supports and the real envelopes give mean frequency 1 and central second moment at most (8π/L)² by the first derivative version of SGH1. This also holds across independent lines by direct sum. Taylor expansion with |F''|≤B²/4 bounds every quadratic form of K_b−pI in absolute value by B²(8π/L)²/8. Hence all eigenvalues converge to p and the determinant converges for fixed M. No uniform determinant limit in growing M is assumed.

For tolerance τ in (0,1), D≤τ is feasible at some finite length precisely when B>−log((1−τ)^(−1/M)−1), within B>0. Equality fails by strictness. This is a floor for the input comparison only. A weakly coupled receiver can discard much of that distinguishability. Complex frequency shifts, cooled resets and correlated source inputs are outside this optimization.

## TST2 · CONDITIONAL · Finite controls and risk

Set τ=1/4000000. At B=28 the infimum exceeds τ since (1+exp(−B))^M≥1+M exp(−B) gives D≥M/(exp(B)+M). For any 0<α<1 the SGH1 eighth derivative estimate bounds incident mass below 1−α by (32/(αL))^16. Above that cut F≤exp(−B(1−α)), which also bounds p. Therefore D≤Tr K≤M times the sum of those bounds. The [receipt](experiments/thermalstream.txt) certifies D<τ at (B,L,α)=(29,16384,1/50) and (60,512,1/2). The degree 100 exponential sum is a lower bound with remaining terms dominated by a geometric series starting from term 100 with subsequent ratio at most argument/101.

RST2 contraction gives risk surcharge below one millionth on either side against the vacuum experiment. Applying [BRR2](../phase-168-bracketed-retries/FINAL-MEMO.md) and [FMG1](../phase-138-finite-memory-gap/FINAL-MEMO.md) at the same interface yields quantum risk below 0.000859 for up to 155 sign changes and classical worst risk above 0.000869. The two constructions require 100000 L/Ω live seconds plus guards, with SGH2 bounds rescaled to L. Thermal initialization still costs independent registers or resets. No finite storage lifetime, validated device or universal thermal ceiling follows. Next quantify how much of D is operationally visible after attenuation.
