# A change in the leading cost of simultaneous reconstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1949](../phase-1949-reversal-robustness/LAW.md), [1948](../phase-1948-calibration-price/LAW.md). Reopen 1949-2,4 by pricing independent mixed references. The shrinking leakage regimes and split estimator are post-design refinements.

Use the ten-label doublet receiver, disk x, l=1/15, h=1/12 and e=1/5 from 1948. Count every preparation and miss. Let M_N be optimal worst **squared** trace-distance risk. A policy can adaptively choose fresh signal or trusted maximally mixed reference and setting B=+1 (identity) or −1 (physical reversal). No extra rotations or probes. The complete raw record and choices are available to the estimator. The detector's pre-outcome table may depend on history and a message about B with conditional total variation at most d_N as in 1949, but has no other information about the current source label. The flip may have any error angle bounded by Θ_N as there. Identity is trusted. Bounds on setting leakage are upper bounds, with the worst admissible channel allowed. Neither bit source nor detector is assumed to provide reference copies for free.

## RT1950A · PROVED · Hidden preparation protocol
Always use identity. Toss an independent fair private coin each trial to choose signal or reference. Each of four signed groups g has conditional probabilities b_g r_g/2 for a signal click and b_g/2 for a reference click, where r_g=1±x_i, l≤b_g≤h. These are joint probabilities with the source choice, conditional on past history. The cancellation holds even if coefficients vary predictably, precisely because the current source choice is concealed from the response. Given a group arrival, its reference probability is 1/(1+r_g).

Continue conceptually to infinitely many trials. The sequences of source labels at arrivals in the four groups are independent Bernoulli streams, although arrival times need not be independent. To prove this, generate the group (including an outside category) first according to its conditional marginal. Upon a group hit consume its next unused independent Bernoulli mark with the stated parameter. Generate remaining details conditionally, using ordinary conditional probabilities on finite records. The transition kernel is unchanged, so this realizes the same joint history by induction. Each stream is consumed infinitely often since its conditional hit probability is ≥l/2. This argument concerns the unconditional streams, not their laws conditional on a deadline.

Within a group count signals preceding each successive reference. The counts are iid geometric on nonnegative integers with mean r_g and variance r_g(1+r_g), by differentiating the geometric series, including zero by continuity. Stop using each stream at its Kth reference, K even. If any group is short at N, return the origin. The probability of shortage is at most 4 exp(−(μ−K)²/(2μ)), μ=Nl/2>K, by the conditional exponential bound of 1948 C. The physical number of reference preparations is binomial with mean N/2. K counts reference clicks per group, not preparations.

## RT1950B · PROVED · Finite risk and asymptotic upper bound
Use two halves of k=K/2 geometric counts per group. For each axis in each half j write W_j=(R₊−R₋)/2 and Z_j=(R₊+R₋)/2−1 for the two group sample means R. At coordinate x_i=t the expectations are t,0, both variances A/k with A=1+t²/2, and covariance C/k with C=3t/2. Estimate the coordinate by

    (W₁+W₂−W₂Z₁−W₁Z₂)/2.

It is unbiased before deadline truncation and disk projection. Subtract t and write W_j=t+U_j. The linear part averages U_j−tZ_j. Its variance is (1−t²)(1−t²/2)/K. The remaining products of centered variables from independent halves are uncorrelated with that part, with variance (A²+C²)/(2k²)≤9/K². Thus projection onto the disk and the origin fallback give

    M_N ≤ (1/K+9/K²)/2 + exp(−(μ−K)²/(2μ)).

The good-branch contribution is bounded by the unconditional squared error on the extended streams. This works at every allowed d_N and Θ_N. For N=100000, K=3000 it gives RMS <0.013. Choosing the largest even K below μ−N^(2/3) for sufficiently large N gives limsup N M_N≤1/l=15.

## RT1950C · PROVED · Matching lower bound with adaptive choices
Suppose √N d_N→∞. Set a=√(d_N/√N), so a→0, a/d_N→0 and Na²→∞. On [−a,a]² for large N take b₀=l/(1−a/2) and prescribe effective coefficients

    b_{ij}^B=b₀(1−j B x_i/2),   j=±1.

Use perfect reversal. A blank message occurs with probability 1−d_N and its table sets all active coefficients to l. Otherwise reveal B and use l+(b_{ij}^B−l)/d_N. This lies in [l,h] once b₀a≤(h−l)d_N. Groupwise equal scalar thinning realizes these tables within the operator budget, with inactive labels untouched. The same table applies to references and signals. This constructs a least-favorable family indexed by x, not an apparatus that observes the unknown state. Every member is a legal fixed response for all policy choices.

Conditional on each setting the reference groups have coefficients as displayed. Signal probabilities are b₀(1+j B x_i/2−x_i²/2). The Fisher trace bounds J_s,J_c from 1948 B apply unchanged by sign permutation, including the miss and repeated labels. Each tends to l. Any randomized choice depending on past observations contributes zero conditional score itself. The prior integration-by-parts bound there gives

    M_N ≥ 1/[N max(J_s,J_c)+2π²/a²].

Hence N M_N→15. In particular the limit is 15 for every fixed positive leakage allowance, however small, even when reversal itself is exact. At d_N=2/5, N=100000, a=19/200 the same table is feasible and the lower bound exceeds 0.01².

## RT1950D · PROVED · Private regime, crossover and failure of concealment
If √N d_N→0 and √N sin(Θ_N/2)→0, the signal-only fair reversal estimator of 1949 C with L=floor(2lN−N^(2/3)) yields limsup N M_N≤1/(4l). The matching lower bound in 1948 D uses perfect reversal and uniform deletion, both allowed here. Thus N M_N→15/4. The large-leakage constant is four times as large in squared risk, twice as large in RMS. This is an asymptotic comparison across sequences of experiments. It does not predict a discontinuity at fixed finite N.

More generally if √N d_N→D and √N sin(Θ_N/2)→T with finite limits, then

    15/4 ≤ liminf N M_N ≤ limsup N M_N
          ≤ min{15, (√(15/4)+(D/8+5T/4)/√2)²}.

This follows by substituting into 1949 C and taking the better upper design. Sharpness in this transition regime is open.

If the current source label is also disclosed to the apparatus, apply the four-corner construction of 1949 B to signals and a common fixed response to references. All conditional laws given each action are identical across the four worlds, so induction covers adaptive policies as well. For fixed d>0 the worst RMS is at least d/[√2(8+d)] even with unlimited mixed references in that enlarged adversary model. Hiding the source choice is therefore a substantive resource.

## RT1950E · NUMERICAL · Scope
[Checks](checks/control.py), [output](experiments/control.txt). Rational enclosures use π<22/7 and the positive Taylor series of exp. No pulse generator, physical source concealment, angular metrology or switching bandwidth was validated. Only the specified real disk and receiver are covered. Calibration trials remove the ambiguity by bypassing the faulty reversal, not by estimating its angle.

## RT1950F · PROVED · Strict cost at every positive critical scale
Post-design strengthening of D. For 0<D<∞ with √N d_N→D the lower bound in D is strictly improvable. Take independent nuisance coordinates z_i in [−u,u], u=d_N/(8+d_N), and signal coordinates in [−N^(−1/4),N^(−1/4)], each with the cosine-squared prior of 1948 B at its own width. Use effective coefficients l(1−j B z_i)/(1−u). Their range is exactly [l,l+d_N(h−l)], so the same revelation construction as C works. The apparatus can be fixed at z independently of x.

For 0≤c≤1/2 apply integration by parts in the two directions ∂_{x_i}+c∂_{z_i}. The target derivative remains the identity. The prior directional trace is 2π²(√N+c²/u²) by independence. Uniformly on these shrinking boxes the conditional directional Fisher trace tends to 4l(1−c)² for a signal and 4lc² for a reference: each of the four group derivatives in its own direction tends to j B l(1−c) or −j B lc respectively, the other derivative is zero, probabilities tend to l and the miss derivatives vanish. Uniformity follows by continuity at zero with denominators bounded away from zero, independently of all choices. The signal trace is the larger in the limit. Thus

    liminf N M_N ≥ 1 / min_{0≤c≤1/2} [4l(1−c)²+128π²c²/D²] > 15/4.

The minimum occurs at c=min(1/2,4l/(4l+128π²/D²)). Strictness follows from the negative derivative at zero. This identifies the exact vanishing-leakage scale for the private constant when angular error is negligible, without asserting the exact transition function. Indeed a sequence with √N d_N bounded away from zero along a subsequence allows a smaller fixed positive critical allowance there. Monotonicity gives the strict obstruction on that subsequence.
