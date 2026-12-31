# Reference order and joint decision costs
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CO1914A–B](../phase-1914-common-optimum/LAW.md), [LT1915A](../phase-1915-logarithmic-tradeoff/LAW.md). Use the rotating disk with normalized worst rewards I and V, single-axis SLD C, W=s(C²) and V₀=s(|C|). Define the excess as V−V₀ and deficit as W−I. All measurements are single-copy classical records with logged randomization allowed.

## CT1916A · PROVED · A centralizer comparison on arbitrary type
Suppose a positive normal functional τ satisfies τ≤s≤κτ, κ≥1, and τ(CX)=τ(XC) for every X. No trace or gap is required. In a matrix algebra the minimum reference eigenvalue times ordinary trace works with κ the condition number. Write b(κ)=(κ−1)/√κ. Then

    V−V₀ ≤ min(√κ, κ−1) √(W−I) ≤ 2 b(κ) √(W−I).

First use a finite scalar record as in CO1914A with effects E_i, probabilities p_i and real scores u_i. Write e=W−Σ p_i u_i². Set

    B=Σ (C−u_i) E_i (C−u_i),     X=Σ E_i (|u_i|−|C|).

Then s(B)=e by the SLD identity. Schwarz for the column of effect square roots gives X*X≤Σ (|u_i|−|C|) E_i (|u_i|−|C|). Moving continuous functions of C through τ by polynomial approximation gives τ(X*X)≤τ(B) by the scalar absolute-value contraction. Thus |s(X)|≤√(κ e). This is the first bound for the scalar excess.

For the second put d_i=sign(u_i) C−|C|, with sign(0)=0, Y=Σ E_i d_i. The scalar excess is Re s(Y) by the score equation. With h=(κ+1)τ/2 we have h(Y)≤0 since each d_i≤0 and h centralizes C. Also h(Y*Y)≤Σ h(E_i d_i²)≤4h(B) by the same column argument and |sign(u)x−|x||≤2|x−u|. The Hermitian functional φ=s−h satisfies −ρh≤φ≤ρh with ρ=(κ−1)/(κ+1). Hence |φ(Y)|≤ρ√(h(1)h(Y*Y)). Indeed the Hermitian form φ(A*B) on the h completion has diagonal bounded in absolute value by ρh(A*A), so polarization and the self-adjoint norm formula give this Schwarz bound. Since h≤(κ+1)s/2 the result is at most (κ−1)√e. Finite alignment and binning as in LT1915A transfer both bounds to the original record. The final factor two follows by splitting at κ=2. At κ=1 no gain is possible.

## CT1916B · PROVED · Matching condition dependence
Fix κ>1. Take three sites with reference diag(1,κ,1)/Z, Z=κ+2. Write S(v) for the real self-adjoint star from site zero to the last two sites with column v. Set

    u=(4/5,3/5),   a=1/(2√κ),   C=a S(u).

Use tangent density (sC+Cs)/2 and its quarter turn under the site-zero projection. They are centered. After conjugating the first density by s^(−1/2), the column components acquire factors (κ+1)/(2√κ) and 1 relative to C. The resulting norm is at most (κ+1)/(4κ)≤1/2. Thus the whole rotated disk is admissible. The reference meets A with τ the ordinary trace divided by Z. It also has condition number exactly κ.

Measure the spectral projections of D=a S(u−t e₂), where e₂=(0,1) and 0<t≤(κ−1)/(10(κ+1)). These projections are real, so the imaginary tangent has zero response. Rotate onto the two perpendicular bisectors with equal logged probabilities. The resulting single record has I equal to the scalar Fisher value and V equal to its scalar absolute score mean. Evaluating the quadratic score reward at the eigenvalues of D gives

    W−I ≤ s((C−D)²)=2a²t²/Z.

Write y=3/5 and H=2+(16/25)(κ−1). Then V₀=aH/Z by squaring the star and using |S(u)|=diag(1,uuᵀ). Decoding with sign D gives

    V ≥ ℓ(sign D) = (a/Z)(H−2yt)/√(1−2yt+t²).

The inverse square root is at least 1+yt−t²/2 by convexity. After subtracting H the bracket is at least y(H−2)t−(H/2+2y²)t². Since H/2+2y²≤κ+1 and y(H−2)=48(κ−1)/125, this is at least (κ−1)t/4. In particular the same fixed experiment works as t decreases.

## CT1916C · PROVED · Uniform frontier near the endpoint
For each κ>1 let G(κ,δ) be the supremum of positive excess (including zero) under A and deficit at most δ. For

    0<δ≤(κ−1)²/[200 κ (κ+2)(κ+1)²]

one has

    b(κ) √δ / 10 ≤ G(κ,δ) ≤ 2 b(κ) √δ.

Indeed choose t=√(δZ/2)/a in B. The stated range is exactly its permitted upper limit. B gives coefficient (κ−1)/(4√(2Z))≥b(κ)/10 since Z≤3κ. This proves matching joint dependence up to absolute factors. It holds also for the matrix condition-number class alone. Tensoring the construction and its comparison functional with a faithful normal type III spectator preserves order, centralization of C⊗1, scores and the achieved rewards. The upper estimate still holds for arbitrary POVMs on that algebra. This extension uses functional comparison, not a density condition number on type III.

The guaranteed range shrinks as κ grows. Thus there is no contradiction with the inverse-logarithmic unrestricted family of LT1915C. These bounds do not determine the crossover or the sharp leading constant.

## CT1916D · NUMERICAL · Controls
[Script](checks/control.py), [results](experiments/control.txt). Exact rational checks square positive quantities to avoid floating-point roots. They test the explicit sign decoder and quadratic trial estimator, not a fitted optimum.
