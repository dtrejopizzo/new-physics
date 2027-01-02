# Matched drift and complex Gram projection
## Record check
[GS comparison](bibliography/), [classical design](../phase-2645-precision-ellipsoid/LAW.md), [joint cost](../phase-2654-joint-holevo/LAW.md), [four modes](../phase-2655-four-mode-cost/LAW.md). Reopen 2655-1 for unknown temporal shifts, including entangled estimators in the converse. Priority open.

## DC2656A · CONDITIONAL · Local experiment
For each receiver take N independent slots with identical finite-dimensional central state ρ and target tangent matrices D_j (the Y,Z packet example has X fixed). Known labels s_i are 1 for signals and 0 for center references. At the expansion point, slot i responds to target θ by s_i D_j. For every column f in a known real temporal design F, allow independent unknown shifts in every D_j direction with profile f. Also allow any differentiable detector perturbation with derivative f_i T for fixed tangent T and f in col F. All parameters are deterministic, local and common across repetitions of this design. Neither nonzero unknown changes of the baseline nor pilot preparation errors outside this span are covered. Every slot costs one.

Write C for the one-slot, known-reference Holevo functional with positive weight W. Use the real symmetric majorant of the complex Gram as in JH2654B, centered Hermitian estimators and unit derivative matrix. C_N is the analogous infimum on the whole product with zero response to every nuisance. No division by N in C_N.

## DC2656B · PROVED · Exact law
Put r=(I−P_F)s for Euclidean projection onto the column span removed, R=rᵀr. If R>0 then

    C_N = C/R.

For any centered product-space estimator vector X, take its single-slot conditional expectations X_i by applying the other central states. These are centered and self-adjoint. They preserve pairings with each derivative inserted in that slot by the product trace identity. The embedded one-slot vectors are mutually orthogonal in the complex state inner product. The residual X−Σ X_i is orthogonal to every one-slot operator by the same identity, so G(X) ≥ Σ G(X_i) in complex positive order. No faithfulness is needed.

Identify the slot algebras. U=Σ r_i X_i is locally unbiased for the single-slot target since s−r is in the nuisance span for every target direction. Complex Cauchy–Schwarz applied after any complex combination of components gives G(U) ≤ R Σ G(X_i). Thus every real majorant for X multiplied by R is feasible for U. Conversely lift any centered feasible U as Σ r_i U^(i)/R. Its signal derivative is identity, every nuisance derivative vanishes, and its complex Gram is G(U)/R. Taking infima proves equality, including the imaginary penalty. The same argument works in the charge-invariant setting by local gauge averaging before lifting (the target states and derivatives are invariant).

## DC2656C · PROVED · Scheduling
With an intercept in F and n signal slots, R ≤ n(N−n)/N ≤ N/4. Equality throughout requires exactly half signals and s−1/2 orthogonal to every column. An unknown constant shift alone gives C_N=C(1/n+1/(N−n)). For equally spaced affine drift, repeated 0110 balances count and first moment. More generally the signs of coefficients of the product of (1−x^(2^j)) for j=0,...,p are ±1 at all indices 0 through 2^(p+1)−1 by unique binary expansion. Its zero of order p+1 at unity cancels all falling factorial moments through p and hence ordinary moments. Mapping signs to bits and repeating complete blocks balances any polynomial drift through degree p, since translation preserves this polynomial space.

For affine drift and even N, one contiguous half of references followed by one half signals gives R=N(N²−4)/(16(N²−1)): subtract the centered time projection using j_i=2i+1−N, i starting at zero, Σ j_i²=N(N²−1)/3 and Σ j_i s_i=N²/4. For N divisible by four this costs strictly more than four times the balanced functional.

## DC2656D · NO-GO · Aliasing
If s lies in col F, every signal derivative is a linear combination of nuisance derivatives. Local unbiasedness is impossible. For example, an independent unknown signal-only offset in the same packet coordinates makes even the incident state locally insufficient. In the additive packet model this is exact since changing the target and subtracting the same vector from the offset leaves every input unchanged. If detector perturbations omit the target-like shifts, the lift still gives an upper bound for R>0 but the converse need not hold. With no nuisance the same argument with empty F gives C/n.

## DC2656E · NUMERICAL · Checks
[Replay](checks/), [output](experiments/control.txt). Exhaustive binary schedules at lengths 4,8,12 and exact rational projection at 100000. Costs below reuse [2654](../phase-2654-joint-holevo/LAW.md) and [2655](../phase-2655-four-mode-cost/LAW.md).

## DC2656F · PROVED · Matched comparison
At identical positive R, the known-reference ordering is preserved. Even optimizing the schedule separately under affine drift, both receivers attain maximum R=N/4 for N divisible by four. Thus with unit efficiency, central Y,Z, W=diag(1,1/200), fixed triple and its four-mode extension,

    N C_N(triple) > 15.976616,    N C_N(four) < 15.740332.

The gap exceeds 0.236284 including reference slots. This is an exact comparison of local quantum bounds. It does not establish a finite-sample risk gap or construct an implementable collective measurement. Nonidentical centers, slot memory and unmatched control drift require separate analysis.
