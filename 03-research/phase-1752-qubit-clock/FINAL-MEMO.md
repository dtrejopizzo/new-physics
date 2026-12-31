# CLOSED · Forward and backward contraction of a qubit clock
## Record check
[Screen](bibliography/). Reopen [1751 A](../phase-1751-triple-frontier/FINAL-MEMO.md) with memory lasting throughout an arbitrarily long batch. The biased-axis minimax obstruction and full-disk pilot estimator were added during analysis. Priority OPEN.

## QC1752A · PROVED · Exact controlled-axis ceiling
Use n copies of the disk qubit (I+xX+yY)/2. A single initially independent qubit persists. At each step use a unitary controlled by the input X eigenvalue, with any two unitaries on the carry, then read the input in Y and remove it. All rotations may depend on previous classical signs and independent seeds. Allow history-dependent carry unitaries, but no intermediate meter instrument leaking the X string. Read the final carry arbitrarily. At the center the maximum classical Fisher information for x is
    B_n=n(1−1/n)^(n−1),   B₁=1.
The supremal joint Fisher trace per input tends to 1+1/e, with e Euler's number, strictly below two. Both refer to one shared classical record. This is a theorem for this control architecture, not all one-qubit instruments.

On y=0 the X labels are independent signs of mean x. Given their entire string, each Y report is a fresh fair sign independent of the carry. Condition on the full sign transcript and seeds. This leaves a specified sequence of rotation pairs and the unchanged label law. The best scalar readout of the final qubit can be taken projective: the half-anticommutator score diagonalization in [1711 B](../phase-1711-joint-charge-code/FINAL-MEMO.md) attains its variational energy by reading the eigenbasis. At interior x the support of the conditional state is fixed since all strings have positive weight. A constant pure output has zero derivative.

## QC1752B · PROVED · Two-sided contraction
Let C_i,D_i be half the sum and half the difference of the two real Bloch rotations. Write T_i=C_i+xD_i. Forward vectors obey a_i=T_i a_{i−1} from the initial Bloch vector. Backward vectors obey b_{i−1}=T_iᵀ b_i from the terminal measurement unit axis. Their pairing m=a_i·b_i is constant along the chain. Define d_i=b_i·D_i a_{i−1}. With controls and final axis fixed, m'=Σ d_i and binary Fisher information is m'²/(1−m²).

At x=0 let A=‖a_{i−1}‖², B=‖b_i‖². The vectors C_i a and D_i a are perpendicular with squared lengths summing to A. The same identities hold for the transposes. By orthogonal projection,
    d_i² ≤ (A−‖a_i‖²) B (1−m²),
    d_i² ≤ (B−‖b_{i−1}‖²) A (1−m²).
Indeed for the first inequality the remaining squared projection budget is ≤B−m²/‖a_i‖²≤B(1−m²), using contraction. If a_i=0 then m=0 and ordinary Cauchy suffices. Reverse the roles for the second.

Put z_i=d_i²/[AB(1−m²)] with zero convention when AB=0, excluding deterministic final answers which give no information. Both squared norms contract by a factor at most 1−z_i in their respective directions. Multiplying the preceding forward and subsequent backward inequalities gives
    |m'|/√(1−m²) ≤ Σ_i √z_i Π_{j≠i}√(1−z_j).
The square of the right side is ≤B_n. For completeness, a coordinate one gives at most one and a zero deletes a site. The B_n increase: B₂=B₁ and the derivative of log[x(1−1/x)^(x−1)] is 2/x+log(1−1/x)>0 for x≥2 by integrating 1/(1−t) up to 1/x. At an interior maximum write t_i=√(z_i/(1−z_i)), S=Σ t_i. Differentiate S/√Π(1+t_i²) to get S=t_i+1/t_i for all i. Two distinct roots are reciprocal and already sum to S, impossible for n>2. For n=2 the expression is at most one by Cauchy. Otherwise all z_i=1/n, proving the bound.

## QC1752C · PROVED · Saturation and the remaining coordinate
Initialize the carry on its positive X axis. Rotate around its Z axis by ±h according to the electron X value, with sin² h=1/n and h in [0,π/2]. The equatorial complex mean is (cos h+i x sin h)^n. Its imaginary part at zero has derivative n sin h cos^(n−1) h and zero baseline, attaining B_n. This conditional rotation is exp(−ih X⊗Z/2). For the Y marginal, tracing out the carry is equivalent to averaging a fixed choice of ±h spin rotation about X for the entire batch, since Z populations are conserved. Both choices give identical Y means y cos h because the input Z coordinate vanishes. Thus the Y signs alone are iid with central information n−1. By input score contraction Y information cannot exceed n. Adding the marginal lower bounds for their respective coordinates on the same record proves the trace limit.

## QC1752D · PROVED · A biased neighborhood and fixed-axis minimax obstruction
A central information gap alone need not bound minimax risk. For |x|≤1/2, y=0, the forward loss is now (1−x²)‖D_i a_{i−1}‖² and likewise backward. The orthogonal projection uses C_i, whose pairing is m−x d_i. Hence the two inequalities in B hold with 1−m² replaced by
    F=(1−m²+2|x|)/(1−x²),
since |d_i|≤1. The same product argument bounds the information by B_n F/(1−m²).

This estimate is uniform near zero after separating nearly deterministic answers. If 1−m²<δ, the rarer answer has probability p≤δ/2. Conditional on the transcript the string score L=Σ (X_i−x)/(1−x²) is centered with fourth moment ≤64 n² by expanding independent summands bounded by two. Hölder bounds the absolute derivative of p by (64 n²)^(1/4) p^(3/4), hence its binary information by 16n√p. Take δ small enough that 16√(δ/2)<1/e. On the complement use the preceding F bound. Thus for any shrinking interval |x|≤l_n the supremal information per input has limsup ≤1/e, uniformly in the feedback controls and transcript.

Consequently for a fixed X control axis throughout, even concatenating batches of minimum length tending to infinity, with classical adaptation between batches and o(N) additional pilot inputs, the liminf of N times worst disk squared error is at least e. Batch sizes must be fixed before the batch and any pilot stages use fresh copies and pass only classical data. Restrict to y=0 and use the scalar cosine-squared prior of half-width N^(−1/4). Conditional scores add by zero conditional means. Pilot information is at most the pilot count divided by 1−x² by the independent X-label law. The prior adds π²√N, so integration by parts and Cauchy as in [1750 B](../phase-1750-disk-frontier/FINAL-MEMO.md) give the claim for the x error alone. This argument does not cover varying the control axis between batches.

## QC1752E · PROVED · Achievable disk bound with role exchange
Use O(N^(4/5)) individual pilots split equally between X and Y and clip their means to [−1,1]. For either coordinate the fourth moment of pilot error is O(N^(−8/5)) uniformly by independent centered expansion. Use the remaining copies in equal numbers of b=ceil(log N) batches in the sense that each batch has b copies and half the batches use each control axis. Discard fewer than 2b unused copies. All quantum memory fits in one qubit at each boundary.

For an X-controlled batch let x₀ be the pilot estimate, w(x)=(cos h+i x sin h)^b with sin² h=1/b. Read the final carry along the unit vector w'(x₀)/|w'(x₀)| in complex plane notation. From the sign subtract the predicted projection of w(x₀), divide by |w'(x₀)|, then add x₀. The conditional variance is ≤1/B_b since |w'|≥√B_b. Conditional absolute bias is ≤b|x−x₀|²/(2√B_b) since |w''|≤b. Thus common pilot bias costs O(b N^(−8/5))=o(1/N) in squared error after averaging. The simultaneous Y mean divided by cos h has variance ≤1/(b−1) with zero bias. Swap X and Y for the other batches. Combine per-coordinate batch averages from the two independent groups conditional on pilots with weights proportional to B_b and b−1. Project to the disk. Uniformly,
    limsup N R ≤ 4/(1+1/e) < 2.9243.
This beats the exact disjoint-pair constant three using the same persistent dimension but longer coherent lifetime. It is not an optimality claim for adaptive role exchange.

## QC1752F · NUMERICAL · Decision
[Exact replay](experiments/local.txt) checks 256 noncommuting four-site schedules, the saturation expression through 100 and rational brackets for the risk constant. OPEN — can general immediate joint instruments leaking classical information about the controlled string close the gap to two? A blind-history restriction cannot be silently imposed on a general transmitter. No hardware or priority claim. All gates open.
