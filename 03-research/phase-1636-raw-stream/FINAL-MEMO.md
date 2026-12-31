# CLOSED · Raw thermal comparison
## Record check
[Screen](bibliography/). Reopen [1629 B–C](../phase-1629-storage-information/FINAL-MEMO.md) with centered count statistics and [1634 A](../phase-1634-compensation-memory/FINAL-MEMO.md) with vacuum dots throughout. Numerical grid post-design. Priority OPEN.

## RS1636A · PROVED · Unbiased centering
Use the four independent stationary lines of 1634 A at spacing D=4, thermal scale at most 2, zero chemical potential, carrier 256/T and known equal power t. Keep the source-only affine average and n=25000 independent four-slot source trains of [1627 A](../phase-1627-stored-quartets/FINAL-MEMO.md). Estimate its symmetric fourth moment M in squared Frobenius loss. Both receivers store one quartet with no quantum carryover except the untouched bath correlations.

Let T be the unprojected report of 1627 A. Its first-moment operator is a linear combination of complementary matrix units and adjoints from [1628 A](../phase-1628-passive-storage/FINAL-MEMO.md). Each is up to sign a normal product of eight creators and eight annihilators, each of the sixteen modes used exactly once, since only the complementary input word survives. Expand the passive rows. No nonempty source subset contributes on diagonal source entries because it changes every selected occupation. Off diagonal the signed slot differences in units of one sign flip belong to {−1,0,1} and must sum to zero with zero first moment. A single positive and negative cannot work. Two of each require equal index sums, hence the outer versus inner partition. Labels are incoherent. Thus every surviving source coherence flips all sixteen modes. Its coefficient is t⁸ before report normalization, exactly as in vacuum.

Consequently E T=M+C with C the source-free term, constant by stationarity and computable by inserting just the noise rows and evaluating their Wick determinants. The average minus known C is unbiased. Alternatively invert one source rail in slot one on alternating trains and sign the whole report accordingly. Every signal term changes sign and the offset cancels over even n. This variant requires deterministic source control. The main comparison uses subtraction alone.

## RS1636B · PROVED · Fixed counter deficit
Use the conditional vacuum survival notation of 1629 A–B. Allow a fixed passive network per train, full terminal counts, empty ports and up to K−8 extra Slater electrons. Reveal settings, allowing history dependence between trains. For each setting choose neighboring strings y,y' with D=D_y+D_y', E=E_y+E_y' and D+E≤G as there. Write x,z for the changed rail columns.

For diagonal U with entries u of modulus at most one, the count sum L=Σ u_j n_j has variance tr(P U* (1−P) U)≤K on any such Slater projector P. Indeed the count covariance by determinant expansion is δ_ij P_ii−|P_ij|². Infinite sums converge by finite particle number.

Take real signs of |x_j|²−|z_j|². Let Δ_y be the difference of means on A_y and B_y. Center at their midpoint. Positivity gives (a−b)²≤4w²(1−r²), so weighted Cauchy gives
    |Δ_y| ≤ 2√D_y √(K+Δ_y²/4).
Assume G<1/2 or the desired bound is immediate. Then |Δ_y|≤2√(2K D_y). Subtract the neighboring equation for the means and halve. Common orbitals cancel, giving Σ ||x_j|²−|z_j|²|≤2√(K D).

Now align u with the conjugate phases of the single replacement products. The absolute transition element of L between neighboring A words is Σ|x_j z_j| by determinant expansion. Subtract the midpoint of their means without changing this element by orthogonality. Their means differ by at most two by single replacement, so both centered second moments are at most K+1. Split on decoding to the cell of y and its complement. On the former the A_y' probability is at most 2E_y', on the latter the A_y probability is at most 2E_y. Applying Cauchy on each part yields Σ|x_j z_j|≤2√((K+1)E). Column normalization now gives
    2 ≤ 2√(KD)+4√((K+1)E) ≤ √((20K+16)G).
Hence G≥1/(5K+4), also under mixtures by revealing the seed. This rate does not cover within-train feedback.

## RS1636C · PROVED · Whole-stream transfer
For absolute detuning u≥96 the normalized pulse transform has modulus at most (u−2)^−5. Indeed expanding sin⁴ gives numerator bounded by 3√(256/70)/(2π)<1 over the product of u+j for j from −2 through 2 in absolute value. Integrating its square below frequency 160 and bounding thermal occupation above by exp(−80) gives a full line-register nonvacuum probability at most
    ε=16n(1/(9·94⁹)+2⁻⁸⁰).
This uses expected number and gauge invariance, which makes vacuum a classical block even across trains.

The report norm is at most √32768/t⁸ by the cell weights. Subtracting the true bias reduces mean square error by its squared norm. For the uncentered average, vacuum gives the independent cost of 1627 A and the remaining block costs at most (182/t⁸+4)² since ||M||≤4. Thus joint worst risk is at most
    U=1920/(nt⁸)+ε(182/t⁸+4)².
For passive records reveal the same global flag. In vacuum use B and conditional score additivity across trains. On the other block use the collective tracial source bound of 1629 C with tr(W²)=27. Weighted null information is at most
    H=n[(15−1/(5K+4))t⁸+27ε]/128.
The unbiased score pairing of 1629 A gives worst risk at least 225/H. This argument assumes known channel parameters and ideal joint charge-sector projections. It requires no independent reset of thermal modes.

## RS1636D · NUMERICAL · Scope
[Exact rational output](experiments/local.txt). At t=.95 and K=8 the upper is 0.115763701 and lower 0.115939359, with separately rounded difference at least 0.000175659. This certifies a small separation in bounds, not a measured gain. Next test arbitrary bias on the same stored input. Neither adaptive optimality nor a realistic macroscopic frontier follows.
