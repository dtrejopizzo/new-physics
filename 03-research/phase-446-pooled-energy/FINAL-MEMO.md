# CLOSED · The timing labels matter for precision

## Record check

[445-1](../phase-445-quota-calibration/FINAL-MEMO.md) reopens with the identical prepared train. [423](../phase-423-train-blindness/FINAL-MEMO.md) treats repeated signals and [428](../phase-428-energy-exchange-reference/FINAL-MEMO.md) resolves pairs. [Search](bibliography/). Priority OPEN. The finite alphabet and variance obstruction were added after the moment analysis.

## PEN1 · PROVED · A restricted minimax comparison

In the three translated NYX bands use pure coefficients (1,±i√2,1)/2. These are orthogonal. The energy populations agree and the time intensity agrees since after removing the common center carrier the modulation is cos(2πt)±i/√2. At every integer slot time the same modulation factors out of each time evaluation row up to a common carrier. Energy rows likewise have a common coefficient per band. Thus the two Slater determinant densities for any ordered mixture of plain time and energy coordinates agree by row phases. This holds for a full train of 99990 repeated signals spaced by 315T, an integer multiple of d=9/2 ensuring orthogonality. Any adaptive classical coarse graining preserves equality. The parallelogram identity gives minimax squared Hilbert–Schmidt loss at least 1/2 since the projectors have squared distance two. This comparator spends the same particle count but lacks the prepared reference resource.

## PEN2 · PROVED · Exact identification from pooled energies with the references

Use the actual [HFO](../phase-444-heterogeneous-fanout/FINAL-MEMO.md) input schedule at period 630T or 1800T with ideal preparations. N=49995 independent signal slots of common mean ρ and N known reference slots with rank-one densities σ_j. Condition on their recorded private commands. Use the original complex frame and orthogonal translated slots with delay factor exp(iθ), θ=2πde at energy e. Give the comparator the unordered joint energy measurement of the whole wedge on the full line. No particle-to-slot assignment, timing, efficiency uncertainty or loss. This is richer than a one-body energy histogram averaged over repetitions.

Let B_i count energies in band i and Z_i sum exp(iθ) in that band. Set S=Σ_j σ_j. Then for i≠k

    E B_i = Nρ_ii + S_ii,
    E Z_i conjugate(Z_k) = −ρ_ik S_ki.

To verify, condition on pure columns with coefficients a_j,b_j. A band multiplier exp(imθ) between slots u,v in delay units has matrix element conjugate(c_ui)c_vi times the indicator m+v−u=0, by [NYX1](../phase-438-nyquist-exchange/FINAL-MEMO.md). For any two multipliers F,G the product of their sums has expectation tr(PFG)+tr(PF)tr(PG)−tr(PFPG) for occupied projector P. This follows by expanding the squared normalized determinant and integrating all but one or two rows, leaving the direct and exchanged permutations. The first two terms vanish for the distinct-band opposite harmonics. Only bra reference and ket signal of the same pair survive for F, giving the negative sum of conjugate(b_ji)a_ji conjugate(a_jk)b_jk. Averaging yields the formula.

Each band pair has 5555 real and 5555 imaginary comparison commands. Thus S_ki has real and imaginary parts equal up to signs to half of odd integer imbalances. Neither vanishes. Dividing the moments recovers all entries. Even a twelve-label energy record suffices for injectivity. Within each band randomize to one of the four fourth roots u with probability (1+Re(conjugate(u) exp(iθ)))/4. The score 2u has conditional mean exp(iθ), so independent relabeling preserves the cross moment on disjoint bands. This assumes an ideal energy response and known phases. It neither asserts that the labels cost twelve physical counters nor estimates the state exactly in one train.

## PEN3 · PROVED · The direct pooled inverse has large variance

At ρ=I/3 consider −Z_i conjugate(Z_k)/S_ki before projection. For the required moments of degree at most four the pooled band harmonics behave exactly as sums from independent isolated pairs. Indeed for any linear combination f of the band harmonics and their conjugates the generating function E exp(t Σ f(e)) is the determinant of the occupied matrix of multiplication by exp(tf), by expanding both Slater determinants and integrating rowwise. Up to degree four every term has harmonic order at most four. Distinct pairs have slot separation greater than four so all off-pair entries vanish through that order. The determinant factors to that order, also after independent mixing. Polarization gives the mixed moments.

Write X_j,Y_j for the two band sums in independent pair j. Both are centered, E X_j Y_j=0 by the same harmonic rule (a double shift cannot return to the starting slot), and E X_j conjugate(Y_j)=0 by diagonality. Also E|X_j|²=1/3+p−p/3≥1/3 with p the probe population there, by the same trace formula, and likewise for Y. The terms X_j conjugate(Y_l) for j≠l are orthogonal in L² to the within-pair sum and to one another by independence, centering and the vanishing same-sign moment. Hence conditional mean squared complex error is at least

    N(N−1)/(9|S_ki|²).

For n=5555, |S_ki|²≤n²/2. The bound exceeds 17 for every schedule. For independent fair commands, condition on one imbalance and apply Jensen to the other squared imbalance of mean n. Averaging gives a lower bound on E[1/|S_ki|²] of Σ_j 2^(−n) binom(n,j) 4/(1+(2j−n)²). The [exact check](checks/) yields mean squared error above 16 million for this unprojected inverse, see [receipt](experiments/pooled.txt). The finite randomized implementation cannot lower its variance by conditioning on exact energies. Clipping or a different estimator can change the conclusion entirely.

## OPEN

The repeated-signal lower bound cannot be assigned to the reference-assisted energy comparator. Injectivity and failure of one estimator do not decide its minimax risk. Test higher energy correlations or a direct statistical distance bound before claiming a matched advantage. Hardware costs and loss also remain unmatched.
