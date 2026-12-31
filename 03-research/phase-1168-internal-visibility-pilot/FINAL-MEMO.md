# CLOSED · Internal visibility pilot and the cost of learning

## Record check

Reopen [1167-2](../phase-1167-full-dephasing-law/FINAL-MEMO.md). Use independent unsigned six-mode disk copies and the same vacuum attenuation and storage model, with known P=p²s>0 and unknown stationary v in [0,1]. No external state standard. Assume the same memory channel on pilot and signal shots, including padded delays, trusted bases and reliable count flags. [Checks](checks/) and [screen](bibliography/).

## IVP1168A · NO-GO and PROVED · Identification

NO-GO. On the separate Pauli-axis rows of [1166C](../phase-1166-dephased-optimal-allocation/FINAL-MEMO.md) at x=0 every conditional Bob state on coincidence is tracial because each Pauli is unitary. Loss records are independent of v as well. Adaptive choices among these rows cannot learn visibility at the center.

PROVED. Instead use m dedicated copies measuring Alice in the head, X and (Y±iZ)/√2 tail basis. On either circular tail outcome the Bob amplitude matrix is (Y±iZ)/√6. Its product with its adjoint is (I±X)/3 by Pauli multiplication. The head amplitude vanishes, so neither the probability nor the conditional state depends on x. Measure X at Bob and multiply its sign by Alice's sign. Given both arrivals and a circular outcome this bit has mean v. The flag probability is π=2bP/3=P/6. This uses passive local bases and no change to the source.

Let K be the number of flags. Clip the average signed bit to [0,1] when K>0, and use zero otherwise, giving u. With K binomial,

    E(u−v)² ≤ B_m(v) = (1−π)^m + 2(1−v²)/[(m+1)π].

Indeed 1/K≤2/(K+1) on positive counts and integrating (1−π+πy)^m from zero to one bounds E[1/(K+1)]. All failures count toward m.

## IVP1168B · PROVED · Uniform adaptation through the threshold

Write F(v)=2/5+(20/27)(v−1/10)_+² and allocate the remaining n=N−m copies according to the 1166C head shares H_i(u). For a fixed allocation the trace divided by 4Pt² is

    G(v,u)=Σ_i H_i(u)c_i(v)²/(3aH_i(u)+b),     c(v)=(v,v,1).

This is affine in v², touches F at u and lies below F by 1167. Its derivative in v agrees at u, including at one by direct substitution and at zero by the plateau. Its quadratic coefficient is nonnegative. Since F has derivative Lipschitz constant 40/27,

    0 ≤ F(v)−G(v,u) ≤ (20/27)(v−u)².

At the center the visibility score is entirely in the pilot and the signal score is conditionally centered given the pilot. Hence nuisance projection costs no additional central Fisher trace for interior v. The achieved trace divided by 4NPt² is at least (n/N)[F(v)−(20/27)B_m(v)]. At boundary points interpret this as signal information at the stated channel, without invoking regular nuisance inference.

For p=1/2, s=1, N=100000 and m=220, uniformly for v≥999/1000, the fraction exceeds 0.996 and therefore the instantaneous fixed no-auxiliary upper 191/192 from [1164](../phase-1164-fixed-array-fisher-gap/FINAL-MEMO.md). This compares central Fisher traces in the vacuum model. The pilot is tailored to the specified axes. The guarantee does not cover arbitrary drift or calibration of the pilot apparatus.

## IVP1168C · PROVED · Local risk, including visibility uncertainty

For each signal coincidence in group i let Z be the phase-corrected unit score (conjugate of the fourth root times Bob's signed eigenvalue as in 1162B). Take zero on failure. With H=H_i(u), w_i=aH+b/3, the probability of group i is P w_i and its unconditional contribution to E Z is P t √(H/3)c_i(v)x by summing four phases. Weight Z by √(H/3)c_i(u)/w_i in that group. The resulting second moment is P F(u). Divide the sample mean by P t F(u) and project to the disk. Before projection its conditional mean is

    x [1 + (v−u)u Σ_{i=X,Y} H_i/(3aH_i+b) / F(u)].

The multiplier of (v−u) is bounded by 3 since F≥2/5 and each summand ≤1/(3a). Therefore risk is at most

    E[1/F(u)]/(nPt²) + 9 |x|² B_m(v).

Since 1/F is Lipschitz with constant at most 9, the first expectation differs from 1/F(v) by at most 9√B_m(v). Taking m→∞, m/N→0, the known-visibility central constant 1/[Pt²F(v)] is attained uniformly in v on |x|≤C/√N for any fixed C as an asymptotic upper bound on N times risk. For the local minimax lower bound use [1162C](../phase-1162-one-way-disk-optimum/FINAL-MEMO.md) with square half-width C/√(2N) and central trace 4Pt²F(v), even granting v. After N→∞ then C→∞ the prior penalty vanishes and gives the same constant. This is not a uniform full-disk efficiency statement. For fixed nonzero x the second term need not be negligible.

## Check correction

The initial grid assertion failed because the zero allocation used integer zero and introduced floating division. Replacing it with rational zero restored exact arithmetic. No analytic threshold changed.

## Next decision · OPEN

Determine the optimal calibration tradeoff away from the center, including whether signal-dependent sensitivity to v can replace dedicated pilots. Physical storage, phase alignment, independent priority and finite-aperture nuisance analysis remain open.
