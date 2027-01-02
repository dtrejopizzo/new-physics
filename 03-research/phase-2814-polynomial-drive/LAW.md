# A finite coefficient budget for the driven bank
## Record check
[Screen](bibliography/), [three-slot equations](../phase-2813-driven-slew/LAW.md), [inverse coordinates](../phase-2790-covariant-capture/LAW.md). Reopen 2813-7. The disk ratio, acceptance thresholds, fixed-point grid and approximation tolerance are design choices. A preliminary replay reused the target sample variable for an exponential bound and failed the risk assertion. The corrected replay keeps them separate.

## PC2814A · CONDITIONAL · Contract
Keep DS2813A–F and allow a waveform evaluator with exact segment timing, exact arithmetic on stored dyadic data, and no hold or filtering error. Charge stored real coefficients, full norm and slope. This is an approximation theorem. The replay verifies a priori bounds and the allocation of degrees, without computing the actual Taylor data. The physical switching clock and analog realization remain open.

## PC2814B · PROVED · Inverse continuation
Let r be the length of a dyadic interval and expand z about its midpoint on the complex disk of radius r, twice the half-width. Continue the interior formula beyond endpoints only for estimation. Write sharp for reflected adjoint F♯(s)=F(conjugate s)*. Let Z,Y bound the norms of z,z' throughout the disk. Set R=W⁻¹. At the real center ||R||≤1/√.2. Continue R and its reflected partner by the polynomial system

    R' = −R z z♯ R♯ R / 2

and its reflected equation, from CC2790B. Along each radius the maximum norm of the pair has upper derivative bounded by Z² times its cube divided by two. Integration gives H=(.2−r Z²)^(−1/2) when the denominator is positive. Local analytic solutions exist by Picard iteration for polynomial systems. This uniform bound rules out a smaller Taylor disk since the solution can be extended from every point near its boundary with uniform positive existence radius.

## PC2814C · PROVED · Through the square root and rotation
With b=3.5 let V=HZ<b, so v=Rz and its reflected partner have norm at most V. The positive real slack continues by the principal square root of b²−v♯v. Its modulus is at most S=√(b²+V²) and its reciprocal at most 1/√(b²−V²). In DS2813 notation replace Re(v*g) by (v♯g+g♯v)/2. Then

    ||g|| ≤ G=H(Y+b²Z/2),
    ||d|| ≤ D₀=G(1+V/√(b²−V²))/b,
    ||A|| ≤ A₀=3D₀(V+S)/b,     ||K|| ≤ K₀=SV/2.

The last bound uses the off-diagonal block norm. The unitary initial norm at the center and radial integration give ||U||≤exp(r(K₀+A₀)). Thus each of the five real coordinates of D=Ud (real and imaginary parts of two complex entries and the imaginary last entry) continues with bound D₀·3^n for n>r(K₀+A₀), using reflected functions for real coordinates. The last entry is imaginary on the real axis.

## PC2814D · NUMERICAL · Disk tree
The [replay](checks/control.py) bisects Bernstein controls of the degree-19 raw kernel. On the right half the jth midpoint Taylor term at radius r uses the leading jth forward difference times binomial(19,j)·2^j. Multiply its vector norm by √(.8/.999) and round upward. Their sum gives Z and summing with weights j/r gives Y. Accept only on passing B–C, n<18 and A₀·3^n<2²². Otherwise bisect. Exact arithmetic gives 164 leaves through depth eight with total length one. Use M=floor(D₀·3^n)+1≤2²² on each leaf.

## PC2814E · PROVED · C¹ fixed-point representation
Use local x in [−1,1]. Cauchy's coefficient bound is M/2^j. Truncate each coordinate at degree k and store the coefficients on a 2⁻³⁶ lattice. Store shared true knot values and physical normalized-time derivatives on the same lattice, using exact zero at the aperture ends. With u=2⁻³⁶ and tail T=M/2^k, scalar value and local derivative errors are bounded by

    E=T+(k+1)u,    F=(k+2)T+k(k+1)u/2.

Add the unique cubic matching residual values and local slopes at the two ends, converting stored physical slopes by r/2. In t=(1+x)/2 the value basis is 1−3t²+2t³ and its complement, the slope basis 2t(1−t)² and −2t²(1−t). The former is a convex pair with absolute x-derivatives summing to at most two. The latter has absolute sum at most four and absolute x-derivative sum at most two. Thus corrected errors are at most E+(E+u)+4(F+u) and F+2(E+u)+2(F+u). Shared data give exact C¹ joins including zero extension. Store no separate correction coefficients. The DS2813C generator map is real linear and isometric on this five-dimensional space. Multiply scalar errors by 3>√5 and local derivative errors additionally by 2/r.

## PC2814F · NUMERICAL · Price
The first degrees passing value error below 10⁻⁶ and slope error below .01 range from 38 to 48. The [output](experiments/control.txt) counts 36560 signed 64-bit words, or 292480 bytes, for the polynomial coefficients and shared knot jets. The 36 fractional bits leave sufficient room for M, the actual peak and derivative. Tree and degree metadata can be regenerated from the replay. Peak is below 31.000001 and normalized slew below 2482.01. This count excludes evaluator workspace. It is not a claim that the 164 pieces can be generated by 164 point samples or that their Fourier support is finite.

## PC2814G · PROVED · Transfer
DS2813G's trajectory comparison now gives operator error below 10⁻⁶ and combined guard norm below √2·10⁻⁶. The same variation and paired-pilot bounds at the unchanged sample counts give risk below .001976938. This removes the need for a uniform 300-million-interval linear grid as an existence certificate. OPEN — construct and validate actual rounded controls, including accumulated error in the inverse and rotation ODEs, before claiming a waveform available for playback.
