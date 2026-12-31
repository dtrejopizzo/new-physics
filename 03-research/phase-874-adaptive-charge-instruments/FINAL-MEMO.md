# CLOSED · Information forces depletion without a prescribed readout

## Record check

[873](../phase-873-coherence-contraction/FINAL-MEMO.md) ACCX2 requires a Fourier sum instrument. Remove it entirely. [872](../phase-872-stationary-ladder/FINAL-MEMO.md) SCRL3 still gives a matching construction. [870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) supplies shift refinement. [Search limits](bibliography/). Analytic proof only. The weighted positive-part argument below replaces a direct unweighted path estimate, which would incorrectly charge controllers that do not read the signal.

## Model

At each classical history the incoming quantum memory has at most P consecutive available integer charges with no degeneracy. Missing levels may be padded. All retained quantum degrees of freedom count. Each fresh phase θ is independently uniform for the converse and encoded as amplitudes √r_j exp(i j θ) on a finite nondegenerate charge ladder, with sum r=1. The instrument may jointly process memory and signal in any charge-covariant way, output an invariant classical record and return a nondegenerate ladder for the next use. It may depend on all previous classical data. Reports are due before the next signal. No fresh asymmetry is free. As in 870, the common kinetic packet is inaccessible as a phase resource. The result is about internal charge span, not the unrestricted energy of arbitrary quantum memories.

## ACIL1 · PROVED · One-step information cost

For a normalized conditional memory use q_n, e_n, g_n and L from ACCX1: populations, absolute adjacent entries, geometric neighbor means and L=sum x_n²≤1 with x_n=e_n/√g_n. Zero denominators give zero. Put H=ceil((P−1)/2) and λ=1−cos(π/(H+1)) for P≥2. Write Δ for L minus the expected L of the returned memory after averaging the fresh unknown phase, retaining the actual classical outcomes. For any disk report with conditional prior squared risk R,

    λ (1−R)_+² ≤ 18 √Δ.

The same bound holds with (1−R)_+ replaced by the mean modulus of the posterior first harmonic. For P=1 the harmonic is zero by invariance.

### Shift refinement and the score

Refine each output operation by Kraus index and integer shift as in SRMC2, without changing the report. Denote this refined index by t, suppressing sums over it when working inside one branch. A Kraus operator maps |n,j> to a scalar times |n+j+s_t>. Denote the modulus of that scalar times √r_j by u_n(j,t). For each n the array u_n over j,t has norm one by trace preservation. For continuous records read all t sums as integrals of Kraus densities against a common dominating measure. Such densities are obtained by taking the finite input Choi trace measure on each finite output block. Classical relabeling of charge origins is harmless. Forgotten refinements can only lower L by ACCX1.

Define h_n=sum_(j,t) u_(n+1)(j,t) u_n(j+1,t), so 0≤h_n≤1. For each outcome the first Fourier coefficient of its likelihood pairs only signal indices j,j+1 with equal output charge and thus memory indices n+1,n. The triangle inequality gives the following bound on the mean posterior modulus B, also for coarsened records:

    (1−R)_+ ≤ B ≤ sum_n e_n h_n ≤ √(sum_n x_n² h_n²).

The first inequality uses posterior mean optimality and modulus squared at most modulus. The last uses sum g_n≤1.

### Two sources of contraction

Let d_n=‖u_(n+1)−u_n‖. In branch t identify output rows by l=n+j before applying the shift. The output populations are p_l=sum_j q_(l−j) u_(l−j)(j,t)². Use vectors over j with n=l−j and t fixed,

    a_l(j) = √q_n u_n(j,t) / √p_l,
    V_l(j) = x_n u_n(j,t),     W_l(j) = x_n u_(n+1)(j,t),
    Z_l(j) = x_n √(u_n(j,t) u_(n+1)(j,t)).

Set a_l=0 for a zero row and use zero padding for x outside the input edges. The fresh phase average removes different j. By expanding the output adjacent entry its absolute value divided by (p_l p_(l+1))^(1/4) is at most the inner product of Z_l with the componentwise geometric mean of a_l and a_(l+1). For zero populations the output quotient is zero. The squared inner product is at most the mean of the squared projections of Z_l onto these two lines by Cauchy–Schwarz and arithmetic-geometric mean. A zero vector defines the zero subspace. Write dist for Euclidean distance to a span.

Now sum over l,t. Each of V and W has total squared norm L. Z has total squared norm L−sum_n x_n² d_n²/2. Thus

    sum_n x_n² d_n² + sum_(l,t) [dist(Z_l,a_l)² + dist(Z_l,a_(l+1))²] ≤ 2Δ.

In particular Δ≥0. Each of V and W differs from Z in total squared norm by at most 2Δ since the geometric mean lies between the two entries. Consequently each of the two arrays dist(W_l,a_(l+1)) and dist(V_(l+1),a_(l+1)) has squared norm at most 8Δ.

### A weighted curvature estimate

The adjacent minors of W_l and V_(l+1) have a shared coefficient. Explicitly, at columns j,j+1 the determinant is

    u_(n+1)(j,t) u_n(j+1,t) [x_n² − x_(n−1) x_(n+1)].

For vectors w,v, the sum of absolute adjacent minors is at most 2‖w‖‖v‖ by two Cauchy–Schwarz bounds. Project w onto a common line, expand in its residual, and in the projected term subtract the projection of v since collinear minors vanish. The result is bounded by twice the sum of each residual norm times the other vector norm. Applying this to the two arrays and summing gives

    sum_n h_n |x_n² − x_(n−1)x_(n+1)| ≤ 4√(8Δ) < 12√Δ

with the last comparison understood as non-strict at zero. Boundary minors with a zero x use the same formula when n is an input edge. Other terms can be discarded.

Set y_n=h_n x_n, zero outside the edges. The parity path bound gives λ sum y_n² ≤ sum (y_n²−y_(n−1)y_(n+1)). To compare with the preceding display put A=x_n², B'=x_(n−1)x_(n+1), c=h_n² and f=h_(n−1)h_(n+1). Then

    cA−fB' ≤ h_n |A−B'| + |c−f| min(A,B').

This follows by separating the common minimum. The second term vanishes at boundaries. Else |c−f|≤2d_n+d_(n−1)+d_(n+1), by subtracting neighboring inner products and using unit norms. Charge the d_n term against A and each other term against B'. Their total is at most 4√(2Δ) by Cauchy–Schwarz, the first contraction term and sum x_n²≤1. This use of the minimum avoids dividing by a small population. Together the estimates give λ sum y_n² ≤18√Δ, proving the claim.

## ACIL2 · PROVED · Adaptive lifetime law

Let R_i be the unconditional risk under the independent uniform phase prior. Average ACIL1 after squaring and use convexity of the fourth power of the positive part over histories. Expected L telescopes even when the next instrument is chosen using the full record. For a common P,

    sum_(i=1 to N) (1−R_i)_+^4 ≤ 324 L_initial / λ².

A terminal measurement can return a trivial memory. Likewise one may weight each summand by its own deterministic λ_i² and bound the total by 324 L_initial. In particular, if average risk is at most ρ<1 then N(1−ρ)^4 λ²≤324, even without a per-question guarantee. Since λ≥2/(H+1)² this forces H+1≥N^(1/4)(1−ρ)/3. The constant is loose.

For the fixed D,M sine inputs and any fixed tolerance 1−(C_D C_M)²<ρ<1 in 873, SCRL3 therefore gives matching Θ(N^(1/4)) capacity for arbitrary adaptive covariant instruments in this nondegenerate model. The upper bound works for every phase vector. The lower bound already holds for the independent uniform prior. No claim of an exact finite resource constant follows.

## ACIL3 · PROVED · Scope controls

Discard the signal and preserve the memory. Then Δ=0 and the score B vanishes. Thus unconditional strict contraction for every instrument would be false. Conversely the bound charges only informative outcomes. An arbitrarily large invariant classical history is already included. A spectrally degenerate quantum memory invalidates the scalar Kraus factorization used in the shared minor. If future quantum data may revise earlier reports, the one-step posterior bound need not control final performance. Neither extension is resolved here.

## OPEN

Test degeneracies, retained kinetic modes and delayed decisions, and compare the lifetime inequality with prior fourth-power coherence bounds. All four gates and priority remain open.
