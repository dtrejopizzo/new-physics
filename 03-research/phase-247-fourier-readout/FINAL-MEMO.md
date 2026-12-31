# CLOSED · A classical encoder basis with a sharp fourth-effect threshold

## Record check

[246-1](../phase-246-effective-plateau/FINAL-MEMO.md) reopens by changing the encoder as well as the measurement. Use [DPH1](../phase-245-dephasing-price/FINAL-MEMO.md) for the memory cut and [MAL2](../phase-244-memory-algebra/FINAL-MEMO.md) for paired implementation. [Search](bibliography/). Priority OPEN.

## FRO1 · PROVED · Exact onset for a fixed basis and fixed square

Keep b=1/2 and the qutrit visibility v of DPH1. Use the input middle excitation and symmetric and imaginary antisymmetric outer combinations as in EPL1, signing the last vector so the two payoff quadratures couple the middle to each of the other two with amplitude 1/4. Encode these three vectors unitarily into storage coordinates as the orthonormal triple

    m=(1/2,√(3/8),√(3/8)),
    e=(−√3/2,1/√8,1/√8),
    w=(0,1/√2,−1/√2).

Permit arbitrary four-effect POVMs with fixed estimates along ±e and ±w in the phase plane. These names refer to the two harmonic quadratures. The pre-pilot score equals the classical optimum C=3√3/8 after optimization precisely for

    0 ≤ v ≤ v₀=(√57−3)/8.

Above v₀ it strictly exceeds C. To prove this multiply payoffs by 16 and write r=√3, h=√2 v. Directly dephasing 4(meᵀ+emᵀ) and 4(mwᵀ+wmᵀ) yields

    E = [−2r  −h  −h]       W = [ 0    h   −h]
        [ −h   r  vr]           [ h   2r    0]
        [ −h  vr   r]           [−h    0  −2r].

The coordinate measurement reporting −E,W,−W has scaled score 6r for every v. Form Y by taking the corresponding rows of these matrices. It has diagonal 2r and off-diagonals Y12=Y13=h, Y23=0 in one-based indexing. Its trace is 6r. The three active slacks have a zero row and column at their assigned coordinate. Their remaining blocks have positive diagonal and determinants 27−3v² for −E and 24−8v² for ±W. For the unused label E the antisymmetric direction on the last two coordinates has eigenvalue r(1+v). On the first coordinate and the normalized symmetric direction the slack is

    [4r       4v]
    [4v   r(1−v)].

Its determinant 12(1−v)−16v² is nonnegative exactly through v₀. Thus Y bounds every measurement through that point. The [check](checks/crossing.py) brackets the root.

For v>v₀ choose the unit vector u proportional to (−v/r,1) in this two-dimensional plane. Its slack is negative by the Schur complement. Give the unused label effect t uuᵀ, 0<t<1, and sandwich each former projector by (I−t uuᵀ)^(1/2). These effects sum to identity. The derivative of the scaled score at zero is uᵀ(E−Y)u>0 since the square root is I+(√(1−t)−1)uuᵀ and the selected rows form a symmetric matrix. This constructs strict gain with no extra storage across the cut.

## FRO2 · PROVED · Consequence for unrestricted paired angles

The DPH1 optimization includes this basis and these four labels. Therefore

    0.01 ≤ v_c ≤ (√57−3)/8 < 0.5687293045.

The endpoint is an upper bound for the global threshold, even though it is exact for FRO1. The same Y cannot simply be used for all directions. Already at v=0 the second diagonal of a suitably rotated payoff reaches √(r²+4r²)>2r. An antipodal alphabet must be treated jointly. This obstruction does not prove gain at zero.

## OPEN

Can coordinated changes of the estimate angles and encoder beat this onset? The [exploratory search](experiments/) motivated the basis but supplies no upper bound. The result does not establish the optimum for the original Fourier encoder or the global transition.
