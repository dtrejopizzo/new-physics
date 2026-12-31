# CLOSED · Sharp weak rate for a controlled qubit
## Record check
[Coverage](bibliography/). Reopen [1664 C](../phase-1664-joint-ramsey/FINAL-MEMO.md). The phase split and reported caps were chosen during analysis. Priority OPEN.

## CM1665A · PROVED · Forward and backward loss
Consider a qubit with Bloch vector P and tangent v at the point of interest. Use the tangent norm
    ||v||_P = sup over unit q of |q·v| / sqrt(1−(q·P)²).
At pure points use tangents orthogonal to P and omit zero denominators. This is the square root of the symmetric score information: optimizing the quotient gives the inverse metric of I−PPᵀ, equivalently |v|²+(P·v)²/(1−|P|²) for the squared norm in the interior. The Pauli score equation gives the same expression and effect Cauchy bounds every final measurement. Unitary rotations preserve the norm. Linear contractions D of the ball contract the tangent norm by testing Dᵀq in the quotient.

Fix a path of uniaxial maps D_i preserving axis n_i and multiplying perpendicular components by a_i in [a₀,1] with a₀>0. Rotations between maps are absorbed in moving frames. Write d_i=1−a_i². Starting with zero tangent, propagate by D_i and inject λ_i d_i n_i×P_i at step i, with P_i the preceding central vector. Then the final squared tangent norm is at most
    Σ_i λ_i² d_i / (e a₀²).
Proof. Pull a final unit test back to just after step i, obtaining Q_i. The final pairing m with the central vector equals Q_i·D_i P_i. Put h_i equal to the smaller squared sine of the angles P_i,Q_i make with n_i. For zero vectors use zero sine. The scalar triple product is bounded by
    |Q_i·(n_i×P_i)| ≤ |P_i||Q_i| sqrt(h_i) sqrt(1−m²).
Indeed n_i×P_i is orthogonal to D_i P_i, so projecting Q_i orthogonally to D_i P_i costs the factor sqrt(1−m²/(|Q_i|² |D_i P_i|²)), at most sqrt(1−m²). Interchange P and Q by symmetry of D_i for the other sine. Vanishing vectors give zero directly.

Both forward and backward squared norm ratios across step j are ≤1−d_j h_j. Hence |P_i||Q_i|≤Π_{j≠i}sqrt(1−d_j h_j). Put S=Σ d_i h_i. The product is at most exp(−S/2)/a₀ after restoring the omitted factor. Sum absolute contributions, divide by sqrt(1−m²), and use Cauchy on Σ |λ_i| sqrt(d_i) sqrt(d_i h_i). The result follows from S exp(−S)≤1/e.

## CM1665B · PROVED · Conditioning and feedback
Keep the half-power ideal product Bell source and the departing charge and Ly measurements of 1664. Permit arbitrary initial qubit states, path-mixing unitaries and angles chosen from prior outcomes before each arrival. Couple by controlled exp(±iθ_i Lx) in the chosen qubit basis. Allow arbitrary terminal decoding given the entire history. No other coherent system crosses cuts. Fix k uses. Assume |θ_i|≤τ≤.02 radians.

For the X direction at y=0, each classical outcome has zero derivative independently of the incoming qubit: both path probabilities coincide by the 1664 table. Thus X information can only reside in the conditional terminal state. The normalized step multiplies its off-diagonal by a+i b x from that table for any input. In Bloch coordinates the new tangent is Dv plus b n×P up to a fixed orientation sign absorbed in n. The bound
    1≥a≥a₀=1−(106/25)τ²
follows for flags by cosine and for the two other rows by subtracting numerator from denominator. The deficits before division are respectively 2sin²(.6θ)+2sin²θ and 18sin²(.6θ)+2sin²θ, with denominators at least 2. Also b has the sign of θ across all rows.

Take expectations conditional on the past. Write d=1−a² and λ=E(ab)/E(ad), zero at zero coupling. Then decompose b=λd+ξ. The 1664 projection bound gives (E ab)²≤H E d, H=.6, hence λ² E d≤W=H/a₀². Since b and λ have matching sign, b²≤d and d≤D₀=1−a₀²,
    E ξ² ≤ E b²+λ² E d² ≤ D₀(1+W),     E(aξ)=0.

Split the conditional tangent linearly along each realized history. The λd part has expected squared norm ≤kW/(e a₀²) by A. For the ξ part, at each step the new contribution is perpendicular to the outgoing central vector. Its squared norm is at most ξ². Its metric cross term with the propagated old tangent is twice aξ times the preceding tangent paired with n×P, because the radial correction vanishes. Its conditional expectation is zero even with feedback. By contraction and induction this part has expected squared norm ≤kD₀(1+W). At a pure output the same argument holds on the tangent plane, since purity persists only for zero coupling or axial input. Minkowski in mean square now bounds X. Y information of the entire protocol is ≤kH by the independent input score sum. Thus the joint classical trace per use is bounded by
    H + (sqrt(W/(e a₀²)) + sqrt(D₀(1+W)))².
This proof allows a record-dependent terminal axis. The backwards estimate is pathwise and requires no independence of future controls.

## CM1665C · PROVED · Sharp limiting rate
For τ=.011 the [rational check](experiments/local.txt) gives at most .860937, below the 1662 certificate and the [1663 three-path construction](../phase-1663-ramsey-memory/FINAL-MEMO.md). It uses a lower Taylor sum for e and upward integer square roots. At .012 the bound is inconclusive. The qutrit comparison uses its own larger angles. This is not an equal-strength dimension witness.

The supremum over lengths and admissible controls tends to H(1+1/e) as τ decreases to zero through positive values. For achievability take equal paths, no mixing and θ=1/(2√(kH)). Measure the quadrature of the final qubit and Ly on each arrival. With z=2θ, the X information from the qubit per use is k b(z)² c(z)^(2k−2) in the characteristic function notation of 1663 B. Here b(z)=Hz+O(z³), c(z)=1−Hz²/2+O(z⁴) with absolute remainder bounds |z|³/6 and |z|⁴/24 by the unit spectral bound. Therefore the rate tends to H/e. The Y sum has variance per use H+O(θ²) and slope per use H+O(θ²) by the cosine and sine-square formulas of 1659, with conditional means zero at center. Score Cauchy gives the other H in the limit. Any positive cap admits arbitrarily large such k. The upper follows from B. At exactly zero coupling no X phase is acquired.

The result concerns local information with ideal Bell loads. It does not cover arbitrary qubit instruments, strong pulses, alternative electron readouts, or uniform finite risk. Next test strong interactions without replacing the quantum memory by classical outcomes. All gates OPEN.
