# A sharp orientation theorem for the coupled local relaxation

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BV](ANGLE-COST.md) using both single and vacuum rows in both quadratures. The determinant rescaling and asymmetric second C row were chosen after inspecting the angular Hessian. A first printout used the wrong normalization for trial costs and an assertion initially referenced local variables outside their scope. The [final replay](checks/frame.py) uses exact primal checks and signed occupation enumeration. See [output](experiments/frame.txt). Priority OPEN.

## AP1827BW · PROVED · Balanced orientation is worst at (1,1/2,0,0)
In [BM1826K](../phase-1826-balanced-compressions/FINAL-MEMO.md), at the center and η=4/5, the maximum local two-axis mean over orientations of this spectrum is

    F* = 362181201096445/523259590647144 < 25/36.

Equality requires and suffices that both branch projections of the leading eigenframe have Gram matrix I/2. This concerns a local upper relaxation, not a measurement attaining F*.

### Coordinates and columns
Let the leading unit eigenvectors have branch columns (A_i,B_i), i=1,2. Their phases make the off-diagonal of the first branch Gram real. Both Gram matrices are then real and sum to identity. Independent branch unitaries make the columns real by factoring these Grams, including at deficient rank. Choose reflections so both two-column determinants are nonnegative. These changes rotate the two score axes without changing their trace. Write

    G=AᵀA=[[1/2+p,l],[l,1/2+q]],    BᵀB=I−G,    s=4 det A det B.

Then 0≤s≤1 and 1−s²≤4(p²+q²+2l²) by multiplying 1−4λ² over the two eigenvalues λ of G−I/2.

Use R=1 for the real score, R=0 for the imaginary one. In the [BQ](HIGH-RATE.md) signed lowering coordinates put c₁=c, c₂=b=1−c, d₁=d, d₂=e, v₁=v, v₂=w. For derivative i use C along the swapped pair annihilation with donor coefficients c_i times the orbital components. On i=2 only, multiply the components in the first branch by 1+kq and those in the second by 1−kq, k=2R. The C input is the opposite branch from the removed orbital. Use D and V along ordinary annihilation with coefficients s d_i and s v_i times the respective orbital components. On the imaginary axis take imaginary entries with opposite signs on the two input branches, positive on the first. On the real axis use the same sign. V reads half the single-to-vacuum entry. The signal coefficient is P=1+2kbq².

### Exact dual price
Write m(d,v)=(68/25)d²+(4/5)dv+(113/75)v² and α=43/25. Normalize squared costs by the intact pair weight. The intact score component costs P²/2. At balance the remaining local and exterior cost is

    C = ((c+e)²+(b+d)²)/2 + 2[(c−w/2)²+(b−v/2)²]
        + R[(d+e)²/2+2((d−w/2)²+(e−v/2)²)+2(v+w)²]
        + αb² + m(e,w).

Choose the unique minimizer over c,d,e,v,w by the five positive pivots in the replay. Define Δ=(5/2)(c²+b²)+αb²−C. The full remaining price C' away from balance is

    C + Δ(1−s²) − 10c²p² − 10b²q² − 20cb l²
    + b²q²[2k²(1/4−q²)+α(4k+k²)]
    + s² [L p² + M q² + H pq + J l²],

where

    L=8R d²−2(1−R)(d²+v²),    M=8R e²−2(1−R)(e²+w²),
    H=R[4de−8(dw+ev)],
    J=R[12de+8(dw+ev)]−(1−R)(4de+4vw).

Here are details of the contraction. Let J₀ rotate a real branch plane by a quarter turn. For an intact first input the mixed pair output of C has tensor A_i⊗J₀B_i, and that of D has −J₀A_i⊗B_i. Exchange the factors and branch roles for the other input, with the wedge ordering sign. For the cross single block the coefficient is the sum of −2c_i J₀A_i⊗J₀B_i and s v_i A_i⊗B_i, with squared dual weight two. The opposite C tilts cancel on that block and in the C,D cross term by adding the two orientations. Only the moved C squares retain the extra 2b²k²q²(1/4−q²). The exterior C price uses the second orbital only, giving αb²[1+(4k+k²)q²] by its two branch lengths.

The remaining real-only terms, before multiplication by s², are the sum over U=A,B of (Σ d_i ||U_i||²)² and four times the squared Frobenius norm of Σ[−d_i(J₀U_i)(J₀U_i)ᵀ+(v_i/2)U_i U_iᵀ], plus 2(v+w)² from vacuum. They vanish on imaginary entries by symmetry. Expanding with A₁ᵀA₂=−B₁ᵀB₂=l and (J₀U₁)ᵀU₂=det U gives L,M,H,J above. The mixed C and ordinary cross term contains det A det B and so also scales as s². The exterior ordinary cost is s²m(e,w). These facts give the stated C' by comparison at s=1,p=q=l=0. The replay independently constructs the commutator on occupation columns and checks 54 rational frames and axes.

### Joint comparison
Freeze the overall subtraction multiplier at 2/(1+2C), the balanced optimum for a score of squared norm two. Completing the square gives an upper change from 2C/(1+2C) of

    [2(C'−C)−4C(P−1)+(P−1)²]/(1+2C)².

The quartic term cancels exactly. Since Δ>0 use the determinant bound above and majorize the last bracket of C' by replacing L,M by max(0,L+|H|/2), max(0,M+|H|/2), H by zero and J by max(0,J), dropping s². Averaging the resulting two quadratics by rational arithmetic gives

    F ≤ F* − (1295p²+470q²+212l²)/10000.

The replay independently solves [AF](UNEQUAL.md) at balance: eliminate c₁=d₂−a, e'₁=f−d₁, e'₂=b+c₂ from its three unit-weight constraints in AF notation, then invert the positive quadratic on each axis. The two values agree exactly with 2C/(1+2C). This proves sharpness within the relaxation and resolves the earlier BV example for every orientation.

## AP1827BX · PROVED · An open region relative to feasible spectra
For ordered spectrum x,y,z,w with x≥0.998, y≥0.499 and trace ≤1.503, the local 5(4−Tr Q)/18 comparison holds strictly. Ignore the last two directions by monotonicity. Keep the same trial. The two exterior multipliers are now at most 1/499 and 1+2/499. In the preceding average add at most (0.350+2·0.129)/499 by s²≤1 and 1+(4k+k²)q²≤1+3R. The replay uses unrounded rational coefficients for the positive margin. This permits full-rank nonaligned blocks.

## AP1827BY · NO-GO · Exact local failure at a different spectrum
At the balanced (1,3/10,0,0) spectrum the same independent primal calculation with second exterior multiplier 7/3 gives mean 98652577799195/130602648283224 > 3/4. Thus even optimizing every row in BM1826K cannot establish the allocation line pointwise. Ten active copies missing each first plus and three Fourier combinations of the ten second plus modes realize these blocks. Repeat twice and omit seven more copies to retain 54 modes on 27 copies. [AW](MIXED-EDGES.md) excludes physical gain here. It uses intersite endpoint constraints outside the local relaxation. Next investigate whether that correction extends to nonaligned eigenframes at this obstruction. No change to the global 72/125 ceiling follows yet.
