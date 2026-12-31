# CLOSED · A coherent rank test for an unobserved environment

## Record check

[595-1](../phase-595-sector-loop-witness/FINAL-MEMO.md) reopens for hidden multiplicity. [Search limits](bibliography/README.md). A direct projection replaces a possible two-copy purity test. Constants chosen after design before data. A range-only power estimate gave 59371 ppm, so the benchmark calculation below uses its actual sector score variance. No priority claim.

## CRT1 · PROVED · Unknown analyzer rays bound the common-mode defect

Retain the algebra of CFN2 with arbitrary hidden spaces K_s. Write ξ_i^s in R_s ⊗ K_s for the two sector components of three normalized branch vectors. R_s is the retained internal space. The branch superposition is prepared with equal amplitudes on three orthogonal path labels. Conditional on sector s its unnormalized vector is

    Ψ_s = Σ_i |i⟩ ξ_i^s / √3.

Measure a projection onto any one normalized ray in path ⊗ R_s, tensored with identity on K_s. Sum the two sector successes. Denote total failure probability by q. For each sector choose a unit vector u_s parallel to the projection coefficient in K_s, arbitrary for a zero coefficient. Resolve

    ξ_i^s = a_i^s ⊗ u_s + b_i^s,    b_i^s ∈ R_s ⊗ u_s^⊥.

The projection onto the whole path-record space times u_s dominates the successful component in norm: after projecting onto u_s the same successful amplitude remains. Thus H=Σ_{i,s} ‖b_i^s‖² ≤3q. The apparatus need not know u_s or implement the inverse of a specified source rotation. A classical mixture over paths does not implement this test.

One realization in [CFN1](../phase-594-chiral-fringe-network/FINAL-MEMO.md) uses a static unitary per sector on nine path-rail modes followed by counting one designated rail in each sector. Pulling the port back gives a ray regardless of unknown unitary misalignment. This requires energy-independent action on those modes and one accepted port per sector. In the ideal CFN2 example the target ray is the normalized path sum of the sector vectors including their known label amplitudes. It can be set after drawing the triangle and before testing. In the SLW3 swapped example at equal sector populations the reduced path matrix per normalized sector is G_s/3, so even its best ray has success at most 2/3 or 1/2 respectively, averaging 7/12. It cannot pass by an unknown rotation of the retained rails.

## CRT2 · PROVED · Loop inequality stable to hidden amplitudes

Use the [SLW1](../phase-595-sector-loop-witness/FINAL-MEMO.md) edge orientation and overlaps c_e^s, with r_e^s their moduli. Assume r_e^s≥r>0. Let Δ be the circular distance between the two sector sums of arguments. For any common repair its restriction in each sector acts by an isometry V_i^s on K_s, including any blank memory. Define u_i^s=V_i^s u_s and d_e^s as the distance between u_i^s and u_j^s rephased by arg c_e^s minus the phase of the **actual** repaired edge overlap (choose any phase at zero). Put X=Σ r_e^s (d_e^s)². The telescoping argument of SLW1 gives

    X ≥ x = 4 sin²(Δ/2) r/6.

Indeed both loops contain the same actual edge phases, and the sum of all six distances dominates their endpoint chord.

With b_i denoting the omitted vector for one sector, put t_i=‖b_i‖. Compare its repaired edge contribution to c_e^s ⟨u_i^s,u_j^s⟩. The two omitted-omitted terms cost at most 2t_i t_j. The mixed terms cost at most (t_i+t_j)d_e^s since the repaired omitted vector at j is orthogonal in its hidden coordinate to u_j^s, so u_i^s can be replaced by its difference from the rephased u_j^s. The converse term uses the reverse difference. All retained a norms are ≤1. Thus the sum L of deficits from the true individual maxima satisfies

    L ≥ X/2 − √(4H X/r) − 2H.

Here the individual maxima are at least Σ_s r_e^s by sector phases alone, the leading loss is X/2 by expansion, and Σ(t_i+t_j)²≤4H over triangle edges and sectors. This bounds even arbitrary-dimensional hidden memory. The right side increases for X>4H/r.

In particular require q≤0.00015, all six Re(s c_e^s)≥0.169 and Σ |Im c_e^s|≤0.186. Then Δ≥π−0.186/0.169>2 by the arctangent bound and the three negative signs. The chord exceeds 1.65 by sin(1)≥1−1/6. The [rational calculation](checks/rank.py) yields L>0.007.

## CRT3 · CONDITIONAL · A 98000-preparation declaration

Draw **one** random triangle with independent labels from the three quarter-mass groups as in SLW2. No redraws. Require independent stable repetitions conditional on these labels and the same conditional branch states across the triple and all pairs. Use 50000 triple trials requiring zero rank failures. Use 8000 launches per oriented pair and quadrature (48000 total), retaining the sector signs and ports as in SLW2. Require all six empirical signed real scores ≥0.210 and the sum of the six absolute empirical imaginary scores ≤0.100.

Assume absolute bias ≤0.001 on each coordinate, and rank failure bias ≤0.00001 relative to the actual fixed but possibly unknown retained rays. Loss is not postselected. The monitor cannot act on K_s. The assumptions include stable phase references and a common sector decomposition across tests. No assumption of a known ray orientation or common hidden state is made.

If the sampled triangle violates CRT2's sufficient conditions, fix one violated condition before evaluating the random data. In the failure case the zero-count probability is ≤exp(−50000·0.00014). For a deficient real coordinate the tail is ≤exp(−8000·0.040²/2). For the imaginary sum select the true signs. Each of the three independent pair batches gives one signed score per launch in [−1,1] since only one sector fires. Thus the lower tail is ≤exp(−8000·0.080²/6) by bounded exponential moments. The maximum is below 0.001662. This is a test of a union null, so no search over empirical signs is used for soundness.

If the population fraction of good triangles exceeds 0.002 then J>0.002·0.007/8=0.00000175 by the six cross rectangles in SLW2. Otherwise declaration probability is at most 0.002+0.001662. This weak population scale is the cost of sampling only one triangle. The deterministic bound for a good sampled triangle is much larger.

For benchmark power assume CFN2 ideal rays and zero observed rank failures almost surely, and real signed score variance ≤0.46 (ideal second moment ≤0.51 and mean ≥0.245). A downward deviation of at least 0.034 is required to miss a real threshold. For centered variables bounded by two with variance v, the exponential series gives log mgf ≤vλ²/[2(1−2λ/3)] for 0≤λ<3/2, since absolute moments of order j≥2 are ≤v 2^(j−2) and j!≥2·3^(j−2). Taking λ=t/(v+2t/3) gives the exponent in the check. Union over six real scores and 64 imaginary sign patterns with deviation 0.094 gives the [ideal miss bound](experiments/rank.txt) below 0.001. The ideal power claim does not extend to a nonzero rank failure rate without repricing the zero-count rule.

## OPEN

A frequency-dependent analyzer could transfer hidden information back into the detected port. Price a finite-bandwidth departure from retained-only action and a nonzero dark or loss rate. No hardware validation, trusted sector certification or priority clearance is implied.
