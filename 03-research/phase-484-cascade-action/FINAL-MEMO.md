# CLOSED · Action bounds for passive tag synthesis

## Record check

[483-1](../phase-483-passive-tag-cascade/FINAL-MEMO.md) reopens under summed action optimization. [Search](bibliography/). Priority OPEN. Polynomial degree, regularization and endpoint interval were chosen after design. An attempted .899 release certificate failed. The actual lower bound exceeds .896979 and suffices for the same .8 tag requirement.

## CAB1 · PROVED · A terminal slope obstruction

Use the one-port ordered proportional cascade of PTC1, now with arbitrary constant stage amplitudes c_i and a unit initial one-electron vector, possibly complex. Constant phases can be absorbed in stage coordinates. In normalized action time s=∫β²/H from 0 to 1, H=−log(1−b), write l_i=√H |c_i| and C=Σ l_i², the summed integrated squared coupling. The state solves z′=−Mz where M is lower triangular with diagonal l_i²/2 and entries l_i l_j below diagonal, by the PTC1 flux substitution. Let f=lᵀz, so residual norm squared S obeys S′=−|f|². Require release P≥8/9 and the CTS conditional tag density between .996 and 1.013 times g². These are sufficient design constraints for .90 counter efficiency, not necessary conditions on all statistical protocols.

Write v=|f|/√P. Since dF/ds=(1−b)H exp(Hs)/b lies between 1−b and 1/(1−b), the density constraints imply .9979<v<1.0067 throughout by continuity. In particular v²>.995. Cauchy at s=1 gives v²≤C(1−P)/P≤C/8, so C>7.

The row lᵀM has entries l_j times the midpoints of consecutive intervals of lengths l_j² tiling [0,C] in reverse order. Its projection onto lᵀ is (C/2)lᵀ. The squared residual row norm is at most ∫₀^C (x−C/2)² dx=C³/12 by midpoint convexity. Applying the residual only to the component of z perpendicular to l gives

    v′ ≤ −Cv/2 + C √((C S/P − v²)/12).

This follows by differentiating the modulus, nonzero everywhere. On the final .01 of the interval, S/P≤1/8+.01·1.014<.136 by integrating the remaining flux. For 7≤C≤24,

    C(.9979/2 − √((.136 C−.995)/12)) > .9

where the radical is real. Square the positive left comparison .9979/2−.9/C and compare 12 times its square to .136 C−.995. The difference is concave on this interval since the second derivative of (a−d/C)² is 2d(3d−2aC)/C⁴ with a=.9979/2 and d=.9. Both endpoints pass. Hence v must drop by more than .009, exceeding the allowed width .0088. Every feasible finite cascade has C>24.

## CAB2 · PROVED · A 44-stage certificate

Set all c_i=√(44/H), so C=1936. Write y=22s and take the unnormalized emission amplitude

    f₀(s)=exp(−y) Σ_{i=0}^{43} (c[i]/10^65) y^i/i!,

where the exact signed integers c[i] are embedded in the [check](checks/action.py). They are polynomial coefficients, distinct from stage gains. By PTC1 triangular inversion choose initial amplitudes solving 1ᵀN^i z(0)=(−1/2)^i c[i]/(√44·10^65), then normalize. The full squared norm is exactly

    B = Σ_{i,j} c[i] c[j] binomial(i+j,i) / (22·10^130·2^(i+j+1))

by integrating to infinity. Exact integer cancellation is important here.

Let T be the degree 110 Taylor sum of exp(y) and p the polynomial in f₀. The checker proves .9989T<p<1.0005T on [0,22]. For each difference substitute y=22s, multiply by 10000·10^65·110!, and convert to Bernstein coefficients using s^i having coefficients binomial(j,i)/binomial(110,i) at j≥i by the binomial theorem. Repeated adjacent averaging gives the two half-interval coefficient lists by binomial expansion, with powers of two cleared exactly. Positive coefficients imply positivity since the basis is nonnegative and sums to one. The [receipt](experiments/action.txt) records three and five positive leaves. The omitted exponential tail is below 2·22^111/111!<.00001 by geometric comparison. Thus .9988<f₀<1.0005.

Release exceeds .9988²/B>.896979. After normalization on the physical interval the conditional density relative to g² lies between R=(.9988/1.0005)²(1−b) and 1/R by the same Jacobian as CAB1. This meets both CTS limits. Consequently the conditional [CTS3](../phase-482-causal-tag-supply/FINAL-MEMO.md) combined risk bound below .098331 applies with 100000 attempts under its resource assumptions. The cascade uses the empty auxiliary channel of PTC3, without a nonlinear gain computer. Each proportionality is below 664 by H≥.0001. The total action ratio to PTC3 is 2592000/1936>1300. This compares constructions, not optima.

## OPEN

The infimum lies in [24,1936]. This bound excludes internal Hamiltonian control beyond the ordered proportional model. It omits the cost of preparing precise coherent amplitudes and distributing matched controls. Can a stronger finite-action converse exploit more than one derivative, or can the certificate survive stage mismatch?
