# CLOSED · An extensive information deficit under local mode restriction
## Record check
[Coverage](bibliography/). DERIVED. Fix the [CA1413](../phase-1413-common-attenuation/FINAL-MEMO.md) channel and stationary train at x=y=0. Let F be the sum of the two separately optimized symmetric logarithmic derivative informations for the full n-slot state and G the same for a reduced state retaining any predetermined complex two-plane per returned triple and the success flags. Both allow collective decoding. The input orientations may have known coordinate signs. No access to the original occupation string except in upper bounds. No independent-slot approximation.

**Theorem.** For every n≥1 and −0.91≤r≤−0.89,

    F − G ≥ 0.000002747 n.

The same holds for any recorded random design independent of the train and signal. At least one directional loss is at least half this amount. This is not a lower bound on a joint decision loss.

## ED1415A · PROVED · A visible product component inside a correlated state
Let d_i be the discarded unit vector, t_i=1−|⟨c,d_i⟩|². Grant to the reduced receiver the total returned charge at each slot before discarding. This cannot exceed the full information because the full state is already block diagonal in these labels. Forgetting the labels gives exactly the reduced experiment. All local charge block manipulations use even maps on the charge diagonal family, so the tensor computations also give the CAR restrictions. Monotonicity follows by pulling back measurements and using the spectral score measurement to attain the directional bound.

Conditional on any charge pattern, each charge-one slot contains the same signed input qubit in a,b, independently of the remaining state. Indeed both the vacuum and the lost-c branches return that same normalized state, irrespective of string. Conditional products before mixing therefore have a common factor that pulls outside the mixture. Charge probabilities do not depend on the signal. Information adds on these product factors by summing the centered scores. The other factors cannot gain information by restriction. The marginal probability of this label is p₁=P+(1−η)C in [RS1401](../phase-1401-retained-spectator/FINAL-MEMO.md) notation.

On a charge-one qubit the restriction is a filter with singular values 1 and √(1−t_i) and a vacuum flag for the missing component. Indeed its contraction squared is I minus the outer product of the projection of d_i onto a,b. In that eigenbasis the longitudinal directional information stays one because the two populations are distinguishable even on the flag. Each transverse direction retains 2(1−t_i)/(2−t_i): the surviving block has trace (2−t_i)/2, off-diagonal derivative √(1−t_i)/2 and a diagonal null. Longitudinal and transverse scores are orthogonal by their diagonal and off-diagonal forms. Of the two orthogonal input directions the sum of squared transverse projections is at least one. Endpoints follow directly from an unchanged qubit or a population measurement. Thus

    F−G ≥ p₁ Σ_i t_i/(2−t_i) ≥ n p₁ T/2,    T=Σ_i t_i/n.

## ED1415B · PROVED · Near the spectator line
Write Q=P+C. For either direction, the full information is ≥n(Q+g), with

    g=(γD)²/(4H11−(γD)²/Q)

from [RP1414A](../phase-1414-rotated-pair/FINAL-MEMO.md). Use its optimal real local line at the true r as a variational test. Each local transverse test is centered even conditional on the string, since the conditional null contains no coherence between a and the retained h in the active block. Thus cross covariances vanish exactly, the signed slopes add and the ratio of squared slope to variance for the sum is n times the marginal value. The test may depend on r in this pointwise information statement.

For an upper bound on G additionally grant the original string. Given it and local charges, products remain. At d_i=c this oracle gives Q per slot and direction after averaging, by [SA1412A](../phase-1412-spectator-access/FINAL-MEMO.md): charge one contributes p₁ and charge two contributes ηC. Charge one cannot improve under any tilt. Charge three, failure and all signal-independent branches contribute zero.

On charge two, retaining a pair is equivalent given the charge to pinching between the line with d_i empty and its orthogonal complement. The pair identifies both sectors and the two-dimensional complement maps unitarily to the one-particle pair. Let E be this line projection and E₀ the ab line projection. Then ||E−E₀||=√t_i by the complementary minor identity (the overlap of two unit exterior products equals the determinant of the overlap matrix, here of modulus |⟨c,d_i⟩|).

For each conditional unnormalized block ρ and directional derivative R one has −ρ≤R≤ρ by input positivity at the two axis endpoints. Evaluate the information after E pinching by maximizing 2 tr RT−tr ρT² over Hermitian T commuting with E (T here denotes a test only). An optimizer satisfies ||T||≤1: for pinched matrices solve by integrating twice exp(−sρ) R exp(−sρ) from zero to infinity on the support, bounded above and below by the support identity using domination. Extend by zero. The same objective evaluated on the E₀-pinched matrices with that test is at most their information by the unrestricted score variational identity. Hence the increase is bounded by contributions of the E₀ off-diagonal blocks alone.

The test off-diagonal norm there equals ||[E₀,T]||≤2√t_i. For T² it is ≤√t_i by subtracting I/2 before bounding the commutator. For initial b or c the only off-diagonal entries from ab are to ac for ρ and to bc for R, each of absolute value γ√3/8 by the rotated orbital amplitudes and the channel. The increase is therefore at most (4·2+2)γ√3 √t_i/8. All other strings have no signal in this block. Averaging over b,c and using Cauchy gives

    G ≤ 2n(Q+L√T),    L=5γ√3(B+A)/4.

Combining bounds gives (F−G)/n ≥ max{p₁T/2, 2(g−L√T)}. In particular no sequence can approach zero deficit per slot at fixed nonzero g and p₁. The argument uses separate fixed lines but never requires identical lines. For a recorded independent random design condition on its value and average the resulting uniform bound.

## ED1415C · CONDITIONAL · Uniform certificate
The [rational check](checks/local.py) bounds g below using the minimum squared D, maximum H11 and maximum Q over the box by separate probability endpoints. It bounds p₁ below and L above. Split on √T at 0.9999 times the ratio of the gain lower bound to the Lipschitz upper bound. The [output](experiments/local.txt) yields the stated constant. The constant is conservative and depends on the assumed channel. At zero mixing g vanishes and the argument gives no strict conclusion.

This is a loss relative to full directional information on the actual train, not merely a comparison of labelled surrogates. It does not prove a finite minimax advantage over optimized planes, exclude adaptive selection from previous outcomes or address passive rotations across different slots. Next test whether the charge-one obstruction survives nonlocal passive mode compression across the train. All gates OPEN.
