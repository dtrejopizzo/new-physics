# Energy cost of exterior concentration at two edges
## Record check
[Screen](bibliography/). Change [2756G](../phase-2756-hole-port/LAW.md) from one specific arch to all real unit exterior profiles. Use [2755](../phase-2755-exterior-strength/LAW.md) only for the receiver translation. No auxiliary readout. Priority open.

## EW2757A · CONDITIONAL · Scope
Translate the aperture to (0,T). Let r be any real unit L² function supported in its exterior. Use n=1/2 in [2754](../phase-2754-matched-holes/LAW.md). For the second pair alone define dimensionless energy E=T∫|ν||r̂(ν)|²dν and β=||√2 J*P₊r||. Its extra mean energy is hE/T. The relaxed optimum R(B) is the supremum of ρ=2β² at E≤B without finite orthogonality constraints. Upper estimates therefore apply with those constraints as well. The lower construction for R is not assumed to satisfy them.

## EW2757B · PROVED · Exact transform
Use inside coordinate t=T exp(x)/(1+exp(x)), outside s=T exp(u)/(exp(u)−1). Pull back both functions with absolute square-root Jacobians and absorb the exterior sign of exp(u)−1 into the real unit profile φ(u). The Cauchy kernel of twice the cross projection becomes, up to a constant phase, convolution with 1/(2π cosh((x−u)/2)). Indeed the two Jacobians cancel the factors 1+exp(x) and |exp(u)−1| in 1/|s−t|. Substitution exp(x)=v and the beta integral give the convolution multiplier sech(πk) at angular frequency k. Thus with unitary angular transform

    ρ = ∫ sech²(πk)|φ̂(k)|² dk.

The fractional energy identity in HP2756G, keeping both orders across the aperture, gives

    π²E ≥ ∫ (cosh u−1)|φ(u)|² du,

since the inside integral of |s−t|⁻² is 2(cosh u−1)/T. Both identities extend from functions supported off the edges by L² continuity for the first and the nonnegative difference integral for the second.

## EW2757C · PROVED · Wall comparison
Since sinh²(πk)≥π²k², the concentration operator is bounded by the inverse of H=1−π²∂² on H² of the line. For a,b>0 put W=a+b(cosh u−1). If on H¹

    ∫ π²|v'|²+(1−1/W)|v|² ≥0,

then ρ≤a+bπ²E. Indeed the supremum of 2 Re〈φ,v〉−〈v,Hv〉 in form notation equals 〈φ,H⁻¹φ〉 and is at most ∫W|φ|² by completing squares. No boundary condition is imposed at u=0.

## EW2757D · NUMERICAL · Staircase certificates
[Exact control](checks/control.py) decreases π² to 9.8695 and replaces (1−1/W)/9.8695 by lower constants on successive intervals of width .1 on the positive axis, using the left endpoint, positive Taylor terms for cosh and downward rounding. Start y=1,y'=0 and propagate y''=v y for the lower constant v. For starting logarithmic derivative r the final one is (vS+Cr)/(C+Sr), with C=Σ(vh²)^j/(2j)! and S=hΣ(vh²)^j/(2j+1)!, h=.1. This map is increasing in r by determinant one. The truncated tails after j=5 are each below 3·10⁻²¹ since |v|≤1. Throughout the step the unit-start solution for |r|≤1 exceeds .8 by absolute series bounds. Numerator magnitude is below 1.2. Subtracting 10⁻¹⁹ before rounding down covers both errors. A larger true starting derivative preserves positivity since S≥0. The script bounds the propagated lower slopes and stops with nonnegative slope and nonnegative remaining potential. Continue linearly and reflect evenly. The positive C¹ solution implies the form bound by writing the test function as y times a compactly supported function and integrating by parts, then using H¹ density. Machin's arctangent series checks the π bounds.

[Output](experiments/control.txt) gives the following strict lower bounds on E. Each row uses (ρ−a)/(9.87 b) rounded down for the corresponding certified wall.

| Required ρ | a | b | E exceeds |
|---|---|---|---|
| .865928 | .841 | .000185 | 13 |
| .90 | .885 | .0000193 | 78 |
| .94 | .933 | .000000187 | 3792 |
| .9522 | .9472 | .000000016 | 31661 |
| .98 | .979 | .000000000000048 | 2110773387 |

## EW2757E · PROVED · Sharp relaxed asymptotic
As B tends to infinity,

    (1−R(B)) log² B → π⁴/4.

For the lower bound on concentration take φ=L^(−1/2) cos(πu/(2L)) on |u|≤L, zero outside. Its loss is at most π²||φ'||²=π⁴/(4L²) by |tanh v|≤|v|. Pulling back gives r(s(u))=2 sinh(u/2) φ(u)/√T. This real profile is H¹ on the line: it vanishes at both finite support boundaries and decays at infinity. Since |du/ds|=4 sinh²(u/2)/T, differentiation gives T||r'||≤exp(L)(1+||φ'||) by the triangle inequality. Thus E≤T||r'||/(2π) by Cauchy–Schwarz. Set L=log B for large B.

Conversely fix 0<ε<1, L=(1+ε)log B, b=8 exp(−L), a=1−(1−ε)π⁴/(4L²). Bound the potential in C below by 1−1/a inside |u|≤L and by 1/2 outside for large L. On [0,L] take y=cos(ku), k=√(1/a−1)/π. Since kL tends to √(1−ε)π/2 below π/2, y is positive and k tan(kL) tends to zero. Continue with matching value and derivative solving y''=y/(2π²). The growing exponential coefficient is positive once k tan(kL)<1/(√2π), so y stays positive. Even reflection proves C as in D. The term bπ²B is negligible compared with L⁻². Taking ε down to zero proves the limit. This is a leading constant for the relaxed second mode, not the whole receiver.

## EW2757F · PROVED · Translation to the fixed trial
For β≥.690 the fourth row applies. A separate necessary condition concerns the .67380 success threshold in ES2755. Keep its feasible x,y, first-mode packet orthogonality, equal positive and negative first-test norms, real second test with the same dark constraints, and optimize the single x-hole rotation angle. For any such first exterior test normalized to unit norm, projection in ES2755B gives |〈x,g₁〉|≤√(2k₀), k₀<.059352 by the [interval output](../phase-2755-exterior-strength/experiments/control.txt). Hence H≤.8√(2k₀)β. Let L=t(1−A_y)+u(A_x−.6). The best normalized increment v solves v(v+L)=u²H² by the two-dimensional eigenvalue formula. The same interval data imply L≥.96461(1−.20891)+.81769(.43155−.6), u≤.81769, ηd<.3024. With passive success at most .66873422, required v is at least 2(.67380−.66873422)/.3024. The rational check gives v(v+L) above the available right side for β≤.658. Thus E>13 is necessary for this trial, even before paying for the first pair or readout. The stronger 31661 bound applies to the sufficient overlap used previously and is not necessary merely for this success threshold.

## EW2757G · OPEN · Remaining optimization
The relaxed asymptotic omits the dark constraints. The measurement implication fixes a plane and a rotation family. Neither result bounds all paired preparations or gives a universal thermodynamic ceiling. Next impose the actual packet constraints on the two-edge profiles and test whether they change the leading constant.
