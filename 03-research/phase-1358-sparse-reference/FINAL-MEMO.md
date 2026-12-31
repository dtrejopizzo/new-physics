# CLOSED · The shape of the reference and finite local separation

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the ideal independent common-angle twirls and the full stationary unknown reference family of [FA1357](../phase-1357-finite-access-gap/FINAL-MEMO.md). Give the reference-first comparator the actual reference density and N=100000 unknown signals. The coherent protocol still spends m=16000 of the same number of launches on oriented pilots. All intervals and cutoffs below are post-analysis choices.

## SR1358A · PROVED · Sharp range of the local information ratio

For a known reference σ with diagonal I/3, put A≥B≥0 for the magnitudes of the two adjacent entries, reversing the naming of the outer levels if needed. Write x=A²+B²>0 and F=16/37. At zero covariance parameter the optimal coherent information per copy is 3Fx by [RA1356B](../phase-1356-reference-access/FINAL-MEMO.md). The optimal information with a classical record between the reference and signal stages lies between 3Fx/2 and 2Fx. Both endpoints occur, so the coherent ratio ranges from 3/2 to 2.

For the lower bound on the classical-record optimum construct a reference POVM as follows. Choose the strong outer, middle and weak outer components of a vector to have magnitudes 1,1,√s. Align the two edge terms in its expectation of the strictly upper gap-two matrix Z by choosing the two independent relative phases. Take the three outer products after rotations by angles 0,π/3,2π/3 with weight 1/3 each. Their sum is diagonal (1,1,s) in this order by the root sum, so add the missing weak diagonal effect. The three effects each occur with probability (2+s)/9. Their normalized edge expectations have absolute value (A+B√s)/(2+s); the remaining effect has zero expectation. The conditional score formula RA1356C gives attainable information

3F (A+B√s)²/(2+s).

For 2B≤A choose √s=2B/A to get 3F(A²/2+B²). Otherwise s=1 yields F(A+B)² ≥ 3Fx/2 because 4AB≥A²+B² in that range. Each construction is independent across copies with signal score measurement chosen from the classical outcomes.

For B=0 the collective first-stage bound of RA1356C improves: for the trace-one reduced effect T, |tr(TZ)|²≤x p₀p₁≤x(p₀+p₁)/4 where p₀,p₁ are the occupied edge diagonals. Their average sum is 2/3. Multiplying by 9F gives 3Fx/2, including entangled measurements of all references since the reduction argument applies to each site. Thus the sparse bound is exact. For A=B the s=1 construction saturates the universal 2Fx ceiling. Varying the ratio continuously interpolates between the endpoints: for one copy the supremum over reference POVMs of the normalized score expression is continuous because each integrand 9|tr(TZ)|² is uniformly Lipschitz on the compact family and the effect weights are independent of σ. The collective first-stage optimum is additive since the reduced trace-one effects with their outcome probabilities have barycenter I/3, hence themselves specify an allowed single-copy POVM after multiplying by three. Off-diagonal gap-four coherence does not enter this tangent.

## SR1358B · PROVED · Improved finite comparator

Choose the sparse reference at x₀=1/256 for a minimax lower bound. Its other gap-two entry vanishes and the gap-four entry remains h=1/32. This choice is allowed by diagonal dominance. The upper bound for the coherent receiver must still cover all shapes. The local information of every informed reference-first protocol at this point is at most 3NFx₀/2.

Use the scalar likelihoods from FA1357B–C for the endpoints ±a and t=a². The displacement oracle likelihood kernel there is the angular average of

(1+6x₀ cos(2θ)+6h² cos(4θ)) (1−2y cos(2θ)+y²)^(−1/2),    y=16t/25.

Its second coefficient is 1/4+9h²/4, since the inverse root has second coefficient 1/4+(3/4)cos(4θ). Higher coefficients have magnitude at most one by the normalized positive weight and binomial convolution. For both tested a set b=3x₀y, r=0.26 y², u=N(b+r). Here r bounds the absolute sum starting at degree two, as checked explicitly. The product-kernel argument of FA1357B gives the following squared L² bounds under the zero outcome law:

E₂=Nr+u²/(2(1−u/3)),

E₃=Ny³/(1−y)+N²(br+r²/2)+u³/(6(1−u/4)).

Indeed the two-active-factor contribution above degree two requires at least one higher-order factor. In the sum starting with j active factors, the successive exponential majorant ratio is at most u/(j+1). E₂ bounds the even endpoint mean likelihood H minus one in squared norm. E₃ bounds the odd half-difference G after removing a times the restricted physical derivative, also in squared norm. The measured likelihood is a contraction of the oracle as proved in FA1357B.

Set Z₀=√(3NFx₀t/2)+√E₃. Then ‖G‖₂≤Z₀. A sharper denominator control follows directly from |G|≤H:

G²/H ≤ G² + |G| |1−H|,

with zero convention at H=0. By Cauchy–Schwarz the endpoint posterior mean-square reduction fraction is at most Z₀²+Z₀√E₂. The worst risk is at least t times one minus that fraction. This bound is for all estimators, with or without bias, and gives no hidden reference quantum memory to the second stage.

## SR1358C · PROVED · Truncation and certified intervals

Use FA1357A's learned invariant score with the same pilot procedure. In each signal oscillator, including pilot orbitals, first project onto number levels 0 through K=220 and abort to estimate zero on any overflow. On success compress all effects of the original adaptive protocol to the retained support. This requires finite excitation support but the pilot POVM may have continuous outcomes.

The orbital before twirling is a mixture of coherent states with α=(q+ip)/√2, where the displacement coordinates have covariance eigenvalues 5/2±2c. In a coherent state the number generating function is exp((s−1)|α|²). Thus for s=6/5 and |c|≤1 including pilots, Gaussian integration bounds the average generating function by (1−(s−1)4.5)⁻¹=10. Twirling leaves number probabilities invariant. The probability of any overflow is at most p=10N(5/6)^(K+1). Comparing a purification with its normalized success projection gives pure-state trace distance ≤√p. More directly one can compare the ideal outcomes to the subnormalized projected outcomes: the positive part of the difference has trace at most √p+p, but the protocol also returns zero on overflow. To bound the total change by √p for general abort rules, one must account for that branch explicitly.

For the squared loss used here the abort loss is at most t. Conditional success risk differs from ideal by at most 4t√p, so a simple unconditional upper increment is 4t√p+t p. We charge both terms in the certificate. No truncation of the actual source distribution is assumed.

With x in [x₀,9/1024], D=3F, P=57/(4m), n=N−m, R=(1+t)/(nD), and λ=t x₀/((x₀+P)(R+t x₀)), the untruncated worst risk is bounded by t−2λt x₀+λ²(x₀+P)(R+t x₀) from FA1357A; the endpoint monotonicity inequalities are rechecked. Subtracting the resulting upper risk including truncation from the lower in SR1358B gives the [certified comparisons](experiments/local.txt). The earlier K=160 trial failed to certify separation at a=0.006 because the conservative overflow penalty dominated. It was not an impossibility theorem.

For a=0.006 the certified reduction relative to the comparator risk exceeds 0.089 percent. For a=0.007 it exceeds 0.048 percent. Indeed if risks satisfy U_joint≤U<L≤R_first then the reduction is at least (L−U)/L. The latter interval is fourteen times as wide as phase 1357. The numerical margin is a guaranteed minimum, not the actual optimum or an empirical effect.

## SR1358D · NO-GO · Global extrapolation from the local ratio

The factor of two is attained at a sparse known reference at zero and concerns Fisher information. It cannot imply a uniform factor of two in finite minimax risk on every interval containing zero: the informed coherent lower bound of FA1357D and the zero estimator already contradict that implication on its narrower interval. At a=1 the present product majorant fails u<1. No full-range ordering is inferred.

## OPEN

Replace the likelihood comparison about zero by an experiment-dependent bound controlling the symmetric endpoint mixture at nonlocal scales. Price measurement errors and compare calibrated strategies over the entire physical range. The four gates and independent priority review remain open.
