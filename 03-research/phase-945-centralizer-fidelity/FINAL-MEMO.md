# CLOSED · Exact common recovery under a reference expectation

## Record check

[944-2](../phase-944-fixed-memory-entropy/FINAL-MEMO.md) left intermediate scores unresolved. [Design](DESIGN.md), [search](bibliography/). Here the control is a cubic variational inequality independent of the entropy theorem. Priority open.

## CRF1 · PROVED · Sharp minimax law

Use 944 with equal X,Z queries, and write ω=τ tensor σ. Require a normal σ-preserving conditional expectation E from M onto N (also denote its qubit amplification by E). For each family member suppose the restriction has bounded density D≥0 in the centralizer of the restricted ω, meaning ρ(n)=ω(Dn) and ω(Dn)=ω(nD) for all accessible n including the qubit. D may vary. No commutation of distinct densities is required.

For t in [0,1] let

    B(t) = min Σ p_i^(3/2),    Σ p_i=1,   p_i≥0,   p_1−p_4=t.

There are four entries. Among all such instances with every optimal delayed bias at least t, the infimum of the best common worst-case squared fidelity is B(t)². The recovery given by precomposition with E works simultaneously, without learning the bias. Without these two extra hypotheses the construction gives only an upper bound on the unrestricted infimum.

To evaluate B take z=(1,0,0,−1), w_i=(1+r z_i)_+², p_i=w_i/Σw for 0≤r≤1. The resulting bias 4r/(4+2r²) runs from zero to 2/3. For 2/3≤t≤1 use weights ( (1+r)²,1,1,0 ) with r≥1 giving t=(1+r)²/((1+r)²+2), by limit at one. Thus √p_i=(a+b z_i)_+ with a,b≥0 (a=0,b=1 at one). The scalar inequality

    u^(3/2) ≥ (3/2) u v − (1/2)(v_+)³

for u≥0 follows by maximizing in v, with equality for u=(v_+)². Summing at v=a+bz_i proves minimality and also handles larger biases since b≥0.

## CRF2 · PROVED · Noncommuting lower certificate

For any outcome effect H, X=√D/2 satisfies ρ(X H X)≤4ω(X H X)=ρ(E(H)) by Pauli domination from 944, bimodularity, reference preservation and centralizer functional calculus. Hence the classical root affinity for any finite POVM is at least Σ|ρ(H X)|≥ρ(X) by state Cauchy–Schwarz. Taking the infimum gives root fidelity ≥ω(D^(3/2))/2.

Let S be the optimal score operator from [942](../phase-942-two-axis-recovery-frontier/FINAL-MEMO.md). The scalar inequality applies under ω to u=D/4 and v=a+bS even without commutation. Indeed for finite spectral partitions of D and S the numbers ω(P_i Q_j) are probabilities since P_i is in the centralizer and ω(P_i Q_j)=ω(P_i Q_j P_i). Uniform step approximation gives the asserted integrated inequality. Multiplying by four gives

    ω(D^(3/2))/2 ≥ (3/2)(a+bρ(S)) − 2ω((a+bS)_+³).

The normalized qubit trace of the last cubic is pointwise [g(x²)+g(y²)]/4 by TQRF2 with x²+y²=1 and g(u)=(a+b√u)_+³+(a−b√u)_+³. This function is convex. Below b√u=a it equals 2a³+6ab²u. Above, its second derivative is 3b(b²u−a²)/(4u^(3/2)) and first derivatives match. Constant and zero intercept cases follow directly. Thus the sum is at most g(1)+g(0), giving exactly B(t) by scalar equality. No traciality of the ambient algebra was used.

## CRF3 · PROVED · Sharpness against arbitrary channels

Take a visible memory qubit and a hidden uniform classical label among m slots. Each slot holds a Bell state on trusted and visible qubits, with proportions p_i for the four joint sign pairs of XX and ZZ ordered ++,+−,−+,−−. Include every permutation of the slots in the family. Memory is tracial and constant, E averages slots, and all restrictions are the same Bell mixture. Both sign biases equal p_1−p_4 because p_2=p_3 and the signed conditional matrices are proportional to the corresponding Pauli. First take rational proportions.

Any common channel produces a fixed output with subnormalized slot blocks R_j. Its root fidelity for assignment i(j) is at most Σ_j √(〈Bell_i(j)|R_j|Bell_i(j)〉/m) by measuring each slot and its target projection. Average over permutations and use Cauchy–Schwarz over slots to bound the worst root fidelity by Σ_i p_i √q_i, where q is the Bell diagonal of Σ_j R_j. This q is a doubly stochastic image of p. Indeed the channel after forgetting slots maps each Bell input to a probability column, and the sum of outputs on all four Bell projectors is I tensor Λ(I) for the resulting trace preserving qubit channel Λ. Each Bell diagonal of this sum is one. Hence Σ_i √p_i q_i ≤ Σ_i p_i^(3/2) by rearrangement (each largest k sum of q is bounded by the largest k sum of p by column and row sums, then sum by parts). Cauchy–Schwarz now gives

    Σ p_i √q_i ≤ √[(Σ p_i^(3/2))(Σ √p_i q_i)] ≤ B(t).

For irrational proportions take rational r approaching from above in the formula, preserving the threshold. Continuity suffices for the infimum. Endpoints already have rational weights. A fixed faithful type III product spectator can be appended to both algebras. Averaging slots still works and discarding the spectator after any channel yields the same upper test by simulating its fixed input.

## Consequences and limits

At t=2/3 the minimizing distribution is (4,1,1,0)/6 and squared fidelity is 25/54. The entropy guarantee from 944 is strictly smaller there since its cube is (5/6)^5/6 whereas (25/54)^3 is larger by direct multiplication. At zero and one the answers are 1/4 and 1. These are guarantees on a family, not estimates of experimental device fidelity.

Next remove the centralizer hypothesis. The probability weights ω(P_i Q_j) and the dominated functional XρX need independent replacements when no reference expectation exists. All four global gates remain open.
