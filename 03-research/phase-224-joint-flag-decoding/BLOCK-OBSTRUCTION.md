# The fallback basis and nonorthogonal letters

## Record check

[224-1](INTERIM.md) left the possibility that an uneven correlation moment attains the Hilbert-Schmidt ceiling. This pass uses the two zero partial traces simultaneously. [Search](bibliography/). Priority OPEN.

## JFD3 · PROVED · Exact off-diagonal bound

Take 0<b<1/2, so a,m of JFD2 are positive. For upper bounds one may assume a nilpotent fallback by the convex decomposition in JFD2, since late failure contributes at most p independently in normalized units. Rotate the message basis to put F=|0〉〈1|/2, including its phase. Write

    W=8M/a = [ D     B+tI ]
             [ C      −D  ],      t=2m/a.

Here D,B,C are traceless two-by-two matrices by the zero partial traces of R. The two off-diagonal blocks of 8R/a each have nuclear norm at most two: every maximally entangled letter has expansion (|0〉u+|1〉v)/√2 for orthonormal u,v, so its corresponding block is rank one with norm 1/2. Each of the four coefficients in 8R/a has modulus one. The phase labels need not be orthogonal as states.

If D=0 then

    ‖W‖₁ = ‖C‖₁+‖B+tI‖₁ ≤ 2+2√(1+t²).

Indeed any two-dimensional unitary is a phase times hI+iK with h real and K traceless Hermitian of norm √(1−h²), by factoring out half the sum of the eigenphases. Pair with B+tI and use tr B=0 to bound the modulus by 2t|h|+2√(1−h²). Maximize over h and use trace duality. Multiplication by a/4 and addition of p give precisely L of JFD2. Its attaining Bell construction has D=0 because the nilpotent (Z+iX)/4 has its two singular directions along the Y axis and both Z and X are off diagonal there.

The same conclusion holds for arbitrary D when the late-pass pre-pilot polar readout unitary is off diagonal in the fallback basis: only the two off-diagonal blocks contribute to the trace pairing. In particular a strict improvement requires a coherent component on the diagonal of both the correlation moment and the optimizing readout for at least one extremal fallback. Equivalently the traceless diagonal block D is half the difference of the two conditional Fourier components on the late rail obtained by projecting the message onto the fallback basis.

## JFD4 · PROVED · The general upper endpoint is impossible

Suppose U of JFD2 were attained. A maximizing nilpotent fallback could be taken as above. Equality of trace and Hilbert-Schmidt bounds forces

    WW* = W*W = s² I,     s²=1+t²/2>1.

This follows by equality in Cauchy-Schwarz on the four singular values and the saturated squared norm 4+2t². The D=0 case contradicts ‖C‖₁≤2 since C would have both singular values s. The following argument excludes every other D. Set E=B+tI, so tr E=2t and tr C=0.

Take D=V diag(x,y) Z* with x≥y≥0 and write E'=V* E Z, C'=V* C Z. Applying the same left and right changes on both block rows and columns preserves scaled unitarity. Both left and right squared moduli of E' and C' equal diag(s²−x²,s²−y²).

If x>y, E' and C' must therefore be diagonal (they commute with that diagonal matrix). For H=Z*V the two diagonal entries have equal modulus by two-dimensional unitarity. But tr D=x H11+y H22=0 forces both entries zero. This gives tr E=tr(H E')=0, impossible.

If x=y>0, the off-diagonal block of the scaled unitarity identity gives C'* = E'. The unitary H has trace zero and hence H* is a scalar phase times H by its opposite eigenvalues. Thus tr C=tr(H E'*) has modulus |tr(H E')|=2t, also impossible.

The parameter sets of unitary letters, phases and nilpotent fallbacks are compact and the late-pass trace norm is continuous. Thus the strict inequality holds for the supremum, not just for individual decoders. No quantitative gap follows from compactness alone.

## Status · OPEN

The general normalized score lies in [L,U) in the interior. At b=0 or b=1/2 return directly to JFD2 (at b=0 the family forces a useless early pass and the Hilbert-Schmidt upper estimate need not be sharp). The obstruction does not determine whether nonzero D can give an intermediate improvement. Next compare the possible increase in ‖W‖₁ from D against the forced reduction of the off-diagonal contributions using the common four maximally entangled projectors.
