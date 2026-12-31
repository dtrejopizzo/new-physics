# CLOSED · Limits of radial calibration bounds

## Record check

Reopen [1179-2](../phase-1179-critical-annulus/FINAL-MEMO.md) with an integrated square and a variable trial amplitude. Use exactly its independent vacuum experiment, risks, scaling B=√(NP), Λ=lim B(1−v_min), k=3/4 and admissibility assumptions. Let H be the right side of 1179B (1), h=Λ−d, g=d′. Exploratory finite differences varying ramp, radius and plateau guided parameter selection only. The [exact check](checks/radial.py) and [receipt](experiments/radial.txt) replace all floating estimates. [Priority screen](bibliography/) incomplete.

## RDB1180A · NO-GO · H cannot be positive for Λ≤210

Set α=k/√2 and V=(α−f(h))y. Integrating the nonnegative square of the prior score plus V gives Iπ≥E(2 div V−|V|²). Since h′=−g, substitution gives

    H ≤ E[−v−Cr²+2(1/6−s/k)rg−g²/27],
    v=4h/3−4f/k, C=f(2α−f)/k, s=f′(h).

Lipschitz f suffices by weak differentiation, since g vanishes almost everywhere on the preimage of each kink. With v,C≥0 and g²≤9(210−h)/2, completion of the square makes the integrand nonpositive if

    (1/6−s/k)² ≤ C (1/27+2v/[9(210−h)]).

Construct f from zero on cells of length 1/10. Choose the least slope in {0,...,1250}/10000 satisfying this inequality with the following lower bounds. Use the left value of v and left h in the denominator since v is increasing for these slopes. Replace α by 5303/10000 and take the minimum of the concave C at the left f and that value plus 1/80, enclosing every possible increment. The check verifies each cell by monotone bisection. At h=30.7 the slope reaches zero with f=8653/12500. Keep f constant thereafter as the right side increases. This limits the certificate alone. It gives no upper bound on the cost itself.

## RDB1180B · PROVED · liminf B(R_N/O_N−1) ≥ 1/100 for finite Λ>259.21

Take R=14.5, A=16.1, b=1.06, x=A+b min(r−R,0) on [R−3,R+2]. Set d=Λ−η−A²+x² with 0<η<Λ−A². Then g=2bx on the left and zero on the right. We have g≤18r and g²≤4b²x²<4.5d. Smooth as in 1179C, extending slightly at both ends. Jensen preserves the squared slope bound. Take the asymptotic limit before removing smoothing and sending η to zero.

Use uniform angle and radial density u²/∫u² for a real continuous piecewise linear amplitude vanishing at endpoints. Expanding the planar score and integrating the cross term gives Iπ=(4∫u′²−∫u²/r²)/∫u². One can first approximate |u| in H¹ by smooth nonnegative amplitudes via zero extension and mollification on a slightly enlarged annulus, adding a vanishing positive interior bump. All integrated terms converge. Dropping the favorable inverse square contribution and lowering √8 to 2.828 reduces sufficiency to positivity of

    ∫ W u² − (4/k)∫u′²,
    W=2.828+4(x²−A²)/3+gr/3−kr²/2−g²/27−0.01.

Use 100 equal cells. The code integrates the degree ≤4 local products by Boole quadrature (weights 7,32,12,32,7 divided by 90), taking one-sided derivatives at the aligned corner. The derivative penalty subtracts 80/k times each squared nodal difference. On interior nodes symmetric elimination replaces each diagonal by its value minus the preceding squared off-diagonal divided by the preceding pivot. Each step is an invertible completion of squares. The first 65 pivots are negative and pivot 66 positive, proving existence by congruence even with all later nodes fixed to zero. This is an exact continuum trial, with no assumption of mesh optimality.

## Next decision · OPEN

Return to Pillar III. Test the transfer of the calibration cost to fixed physical supplies with an explicit nuisance model before refining constants. The zero result below 6√2 from 1178 and this sufficient positive region leave the intervening physical behavior undecided. No device or priority claim.
