# When does charge conversion beat passive two-bit decoding?
## Record check
[Source](bibliography/), [2676](../phase-2676-counter-pencil/LAW.md), [2653](../phase-2653-quadratic-conversion/LAW.md), [080](../phase-080-majorana-retention/README.md). The new variable is the relative strength of two neutral paths, not the angle of a single mode. Reopen 2676 with gauge invariance instead of Wick factorization. Priority open.

## CI2677A · CONDITIONAL · Events
Two gauge-invariant states on the aperture CAR, arbitrary many-body correlations, same ideal quadratic access as 2676. Write Δ for either signed difference of expectations, B for the supremum passive two-bit TV. A one-bit event cannot beat B since the mean occupation of a Bogoliubov row is a convex mixture of a particle and a hole probability by gauge invariance. Two-word events are one-bit or even/odd parity. Complementation and changing the sign of Δ allow just joint occupation and even parity plus the one-bit test. Flip output bits as necessary by exchanging creators and annihilators (spare rows permit proper orientation). Unitary mixing of the two rows preserves both joint occupation and parity, by the determinant rule for their product.

## CI2677B · PROVED · Coordinates
Diagonalize the two-row particle Gram matrix. By CAR the hole Gram is then diagonal too. Write b_i=c_i A_i+s_i H_i where A_i are unit annihilators, H_i unit creators, c_i,s_i nonnegative with c_i²+s_i²=1. Each list is orthonormal within itself. For interior coefficients require {A_i,H_i}=0 and, writing u={A₁,H₂}, v={H₁,A₂}, x=s₁/c₁ and y=s₂/c₂,

    y u + x v = 0.

These and the list conditions suffice by expansion. For fixed directions either u=v=0 and x/y is free, or both nonzero and x/y=−u/v must be positive real, or no interior choice exists. Phases are included in directions. Zero coefficients require only the CAR constraints on surviving terms.

## CI2677C · PROVED · Isolated contributions
For each choice i,j in {0,1} let X be A₁ or H₁ and Y be A₂ or H₂ respectively. Define W(X,Y)=((XY)*XY+(YX)*YX)/2. Define event operators L=W for joint occupation and L=I−X*X−Y*Y+2W for even parity. At the actual canonical rows these are precisely the event projections. Every isolated score l_ij=ΔL(X,Y) is ≤B.

For equal types the rows are orthogonal and passive up to bit flips. For opposite types write X=a(f), Y=a(g)* after swapping if necessary, r=|{X,Y}|. In the two-mode span let P₀,P₂ be empty and full projections (pad if collinear). The two squared products in W equal I−n_g−(1−r²)P₀ and n_f−(1−r²)P₂ respectively: subtract the squared double annihilation or double creation product using CAR and the Gram determinant. The first is a convex mixture with weights r²,1−r² of a hole event and a hole in g with its orthogonal companion occupied. The second mixes occupation of f and occupation of f alone with the same weights. For even parity L=I−(1−r²)(P₀+P₂), a mixture of certainty and passive odd parity. Thus the assertion holds even for noncanonical mixed paths. Symmetrizing the order is essential to this argument.

## CI2677D · PROVED · Interference
Set U=A₁H₂, V=H₁A₂, U'=H₂A₁, V'=A₂H₁. Put

    R = Re Δ(U*V + U'*V') / 2

for joint occupation and twice this for even parity. Gauge invariance kills cross terms of unequal charge in both orders and in each marginal. The two neutral products alone interfere. With d_ij=B−l_ij≥0, the signed score minus B multiplied by (1+x²)(1+y²) is exactly

    2xy R − d_00 − x² d_10 − y² d_01 − x²y² d_11.

Indeed the marginal terms distribute over the other row's weights summing to one. Boundary coefficients have no interference and cannot improve. This also rules out strict gain whenever either particle or hole Gram has deficient rank in the event-adapted basis.

## CI2677E · PROVED · Exact continuum threshold
For each sign and event strict improvement exists at the given interior directions iff an admissible t=x/y satisfies

    2R > t d_10 + d_01/t + 2 sqrt(d_00 d_11).

Divide by xy and minimize d_00/p+p d_11 over p=xy>0. The infimum follows by completing a square, attained at sqrt(d_00/d_11) for positive deficits. With one zero take p sufficiently small or large, with both zero any p works. Strict slack suffices even at an unattained infimum. Recover x=sqrt(pt), y=sqrt(p/t). For free t replace its two terms by 2 sqrt(d_10 d_01) by the same argument. For locked t the common rephasing of both H rows leaves R unchanged. For free t their relative phase can optimize R by replacing the real part with modulus. All directions lie in the original continuum, with no fixed input truncation. This is a necessary and sufficient test after searching directions, not a verdict for Paper 02. An anomalous input can retain the discarded charge terms.

## CI2677F · NUMERICAL · Controls
[Exact replay](checks/control.py) tests the symmetrized mixed-path identities in the two-mode CAR and the locked-ratio polynomial identity with zero and positive deficits. [Output](experiments/control.txt). These finite checks establish neither priority nor a global extremum.
