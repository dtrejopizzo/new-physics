# Blind consistency with preassigned electron settings
## Record check
[Design](DESIGN.md), [screen](bibliography/). Remove the supplied product test and scale of [PS2454](../phase-2454-product-shift/LAW.md). The equal-determinant argument extends the initial fixed-angle design to all angles.

## BS2455A · CONDITIONAL · Access
Keep PS2454 with no knowledge of the stationary channel, optimal rays or information floor. Keep trusted path rotations, qubit measurements and the separate pilot and signal efficiencies bounded below by η₀. Electronic settings are preassigned. Output qubits may be read sequentially using earlier calibration results. Write I for PS2454's maximum squared root difference, R for squared pairing norm. The same three conditions Nb², Mb², NI tending to infinity are necessary and sufficient for consistency along each sequence, with a single procedure. Uniformity holds over classes on which all three products diverge uniformly.

## BS2455B · PROVED · Six path rays
For each unit output ray y compress B_t onto y to obtain a path matrix M_t. Put M=M₀+M₁, D=M₁−M₀ and σ=tr_path(B₀+B₁)/2, so T=tr M=2⟨y,σy⟩. The two M_t have equal determinant: up to transpose each is the Gram compression of the same pulled ray effect on columns q_t,q_(t+1), divided by two. The two column matrices differ by left multiplication by diag(1,z). In an eigenbasis of M with eigenvalues l≥k, expanding det(M+D)=det(M−D) gives kD₁₁+lD₂₂=0.

For a unit path ray x with first modulus r and second modulus s', this gives
    |x*Dx| ≤ ‖D‖_F (r²+2r s'+(k/l)s'²).
Squaring and dividing by x*Mx bounds the ratio by C‖D‖_F²/T since r²+(k/l)s'²=(x*Mx)/l and l≥T/2. Null denominators mean zero throughout. The squared root difference is between half this ratio and the ratio itself (using the actual quotient before bounding). Conversely one of the six Pauli eigenrays has |x*Dx|≥c‖D‖_F, by recovering diagonal entries and real and imaginary off-diagonals from their expectations. Thus
    I ≍ max_y ‖D(y)‖_F²/⟨y,σy⟩.
No angle conditioning or spectral floor was used.

## BS2455C · PROVED · A single additional output ray
Let A=max over the six output Pauli eigenrays of ‖D(y)‖_F. The map from the output projector to D is linear, hence its norm on any Hermitian input is ≤C A times input Frobenius norm by the same Pauli expansion. Let e be a least eigenray of σ, with eigenvalue λ. For any y at sine distance t from e the denominator is λ+(1−2λ)t², comparable to λ+t² (use λ≤1/4 and λ>1/4 separately). The numerator norm is ≤‖D(e)‖_F+C A t. Therefore
    I ≍ max(A², ‖D(e)‖_F²/λ).
At λ=0 both compressed matrices on e vanish. Since ‖D(e)‖_F≤2λ, if A² is below a sufficiently small constant times I then λ≥c I, λ≤1/4 (by the uniform CA bound), and ‖D(e)‖_F≥c√(λ I). Any estimated ray at distance o(√λ) retains a constant fraction of I by the Lipschitz estimate and denominator formula.

## BS2455D · PROVED · Learning from double hits
Choose pair index i≥1 with probability 1/(i(i+1)), using fresh draws in every calibration trial, and use ST2452C's two routes. This law sums to one. For any fixed R≥ε>0 the mean pair occupation P is bounded below by a constant depending only on ε,s: take L with L^(−2s)≤ε/2, then P≥ε/(2L(L+1)) by the vacuum minor. A finite implementation can move all index mass above N to index one, preserving this bound eventually.

In a fixed fraction of trials randomize the route fairly and keep the output qubit when both electrons click, ignoring the path outcome. Hits have probability η²P independent of route and conditional state σ by ST2452C. Split into three batches for ordinary Pauli tomography. For R≥ε the empirical Bloch matrix differs from σ by O in probability of N^(−1/2) uniformly, by count concentration and conditional variances (assign arbitrary rays on empty batches). For λ≤1/4 its least eigenray has sine error of this same order: project the perturbed eigenvector equation on the upper eigenline and use the gap ≥1/2 minus the operator error, by the Rayleigh bound. Thus NI→∞ supplies the accuracy in C when needed. The six fixed output rays cover the other case.

## BS2455E · PROVED · Selecting a contrast without a scale
On fresh constant-size fractions of the budget test all six path rays against all seven output rays in both routes. The seventh output direction is set by D after storing the qubits. For each pair let y_t be the probability of the path and qubit event requiring the first click, and z_t the probability also requiring the second. Then z₁−z₀=η(y₁−y₀) and z_t≤y_t. Write Y=y₁−y₀ and V=y₀+y₁. For the good pair from B–D,
    Y²/V ≥ c η² P² I
since Y=ηP(a₁−a₀) and V≤2(a₀+a₁). Select the largest empirical |Ŷ|/√(V̂+1/N) and take the clipped ratio of empirical differences, arbitrary in range at zero.

Here are details for stability. Conditional on the learned ray, all estimation errors in the two differences and V are simultaneously O in probability of √(V/N) by Bernoulli variances and finite union. For NV large the relative denominator error is small. Uniformly over all cells the ratios (V̂+1/N)/(V+1/N) and their inverses are bounded in probability: on the event of error ≤K√(V/N), split at NV=4K², using the additive floor below it. Consequently the maximal empirical score times √N diverges in probability for R≥ε. The selected true |Y|/√(V+1/N) times √N also diverges, since numerator errors on this scale are bounded in probability and the denominators are comparable in probability. Both difference errors divided by selected |Y| thus vanish. Clipping gives uniform mean squared consistency for η on R≥ε. On R<ε its contribution R times squared error is at most ε. Let ε decrease after taking the limit.

## BS2455F · PROVED · Collective threshold
Use independent passive ηx estimation and separate pilot normalization as in PS2454B, then divide by the selected efficiency. The extra squared loss is bounded by a constant times the weighted error in E. This proves A's sufficiency without any channel parameter or supplied lower scale. PS2454C–D already grant the channel and collective decoding for necessity. All counts are charged, and no electronic decision uses the learned ray. This establishes consistency only. The design still assumes trusted output measurements and independent stationary thinning. Optimal rates for unknown shrinking information remain open.

## BS2455G · NUMERICAL · Checks
[Checks](checks/control.py) test equal determinants, path bounds and sampling mass with rational arithmetic. No simulation is used for the asymptotic selection argument.
