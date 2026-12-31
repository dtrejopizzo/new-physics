# CLOSED · Auditing recovery in the science run
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1534-4 with an integrated hopping constraint and explicitly allow a failed audit. Constants, hexagon orientation and RMS condition chosen after design. Keep the [1534](../phase-1534-thermal-risk/FINAL-MEMO.md) mixed disk, trusted private controls, charge conservation and spectator isolation, fresh independent inputs and the 1471 collection model. Use exactly N=100000 trials. No certificate for corrupted private controls or a different future run.

## PA1535A · PROVED · A score with no gain denominator in its null law bound
Randomize independently and privately with probability 1/4 each over balanced real and imaginary settings (each with an additional fair sign), same-plane pilot and split pilot, using the assignments and private F of [1524 D](../phase-1524-transfer-budget/FINAL-MEMO.md). Use the same unknown input for all four. For collected parity X (zero outside charge two), let U_i=50 X sign times the chosen unit axis on balanced shots, zero otherwise. Set V_i=50 X on same-plane pilots, −50 X on split pilots and zero otherwise. Write U,V for averages.

Condition on the entire earlier classical record. Memory may depend on it but is independent of the fresh private choice. Tracing the memory gives the same conditional channel on the four possible preparations. Conditional on either spectator occupation the input parity means are −1/4 ± z_j/2 for quadrature j and 0, −1/2 for the two pilots. Spectator weights are equal. Thus the collected means have a common intercept and slope 4H g_i with H=1/25 and g_i the spectator average of 1 minus the two transition probabilities summed. The uniform collection second moment bound is C=572/1250. This uses 1524 D pointwise, without its iid noise assumption. Consequently

    E_i U_i=g_i z,    E_i V_i=g_i,    E_i V_i²≤572,

where E_i conditions on that past. W_i=U_i−V_i z is a martingale difference. Disjoint support gives

    E_i W_i W_iᵀ ≤ 286 I + 572 zzᵀ,    |W_i|≤50.

This cancellation also works for unknown, negative or history-dependent slopes. The input average need not be maximally mixed. No entropy argument requiring that average is invoked.

## PA1535B · PROVED · False certification control
Accept if V≥.78. Report the projection of U/V onto the disk on acceptance. For any allowed hidden dynamics the probability of accepting with Euclidean error above .4 is below .031.

Indeed for centered scalar increments bounded above by M with conditional second moment ≤v, the probability of an average ≥t is at most

    B(t,v,M)=exp(−N t²/[2(v+Mt/3)]).

For 0<s<3/M, expand the exponential to first order and bound the remainder by s² times the squared increment divided by 2(1−sM/3), using the integral remainder for negative arguments and k!≥2·3^(k−2) for k≥2 otherwise. Iterate conditional expectations with 1+x≤exp(x), apply Markov and set s=t/(v+Mt/3).

Projection cannot increase distance to z. The bad event forces the norm of the average W above .78 times .4. Take six directions spaced by π/3, the first parallel to the true z (arbitrary at zero). This is only a proof net. Some projection exceeds .27 by the cosine of π/6. Two directions have variance bound 858 and four have bound 429. Hence the probability is at most 2B(.27,858,50)+4B(.27,429,50). This controls the joint event, not conditional coverage after rare acceptance.

## PA1535C · PROVED · Action, loss and rejection
Write G for the average predictable g_i. If G≥.98 almost surely then rejection has probability at most B(.20,572,51)<.031 by the increments g_i−V_i. Sufficient physical control is a hopping action at most .1 per trial in units of ℏ, or a predetermined sequence of caps τ_i with mean square ≤.01. Indeed [1524 A](../phase-1524-transfer-budget/FINAL-MEMO.md) bounds each transition by τ_i², including large caps by triviality. This is an integrated operator-norm condition on coupling across the b occupation sectors, not a bandwidth specification. For caps on amplitudes h_i and durations d_i one may take τ_i=h_i d_i/ℏ. The bounds also permit arbitrary block-preserving processing.

Returning zero on rejection gives unconditional squared risk at most

    B(.20,572,51) + 1144/(N·.78²) < .05

by martingale orthogonality and the trace bound in A. Conditional on acceptance the squared risk is at most 1144/(N·.78²·.969)<.020 under this power condition. The record tests contrast, without identifying a microscopic action. For instance a hopping rotation followed by its inverse has zero net transfer despite arbitrary total action.

For the [1533 E](../phase-1533-thermal-clock/FINAL-MEMO.md) eraser the conditional gain is b/2, with b the 17-cell majority error at excitation 1/8. Thus acceptance probability is at most B(.78−b/2,572,51)<10^(−21). Rejection does not uniquely diagnose a thermal device.

## PA1535D · NUMERICAL · Arithmetic
[Exact rational bounds](experiments/local.txt) use reciprocals of degree-160 positive Taylor sums for exp at nonnegative arguments. The reported millionths round upwards. No empirical observations or fitted rates.

## Decision
This connects a physical sufficient condition to an observable audit with calibration included. Neither the settings nor spectator isolation have been validated on hardware. Next quantify how much leakage of private settings into the hidden controller can counterfeit the audit, and determine a physically testable isolation tolerance. All gates and priority OPEN.
