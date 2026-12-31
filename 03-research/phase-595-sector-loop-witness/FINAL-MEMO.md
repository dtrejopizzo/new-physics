# CLOSED · A sector-resolved loop test without inverse preparation

## Record check

[594-1](../phase-594-chiral-fringe-network/FINAL-MEMO.md) reopens for shared calibration. [Search limits](bibliography/README.md). The wedge, random triangle design, margins and shot counts were chosen after design and before observations. No experimental or priority claim.

## SLW1 · PROVED · Deficit from six complex sector amplitudes

Take the pure branch model of CFN2. Require that each sector vector lies in a retained factor with a fixed common multiplicity vector within that sector. This holds for the six internal rails with a common envelope and no variable hidden memory, or if the entire sector Hilbert space is retained as B(H₊) ⊕ B(H₋). The input vectors themselves are unknown. Allow arbitrary fresh memory and all controlled isometries preserving the block algebra. Intertwining the matrix units forces each repaired sector vector to keep its internal component and acquire a unit multiplicity vector u_i^s depending on branch i and sector s. This follows also for infinite factors by taking matrix entries in a basis.

Orient the three edges e=01,12,20. Put c_e^s=⟨ξ_i,P_s ξ_j⟩ with P_s the two sector projections. Pair optimum F_e=Σ_s |c_e^s| follows by the triangle inequality and independent sector phases. For a common repair the actual overlap is Σ_s c_e^s ⟨u_i^s,u_j^s⟩. Suppose each of the six numbers satisfies

    Re(s c_e^s) − (7/4)|Im(s c_e^s)| ≥ h > 0.

Write r_e^s=|c_e^s|, θ_e^s=arg c_e^s and W=Σ_{e,s}1/r_e^s. Choose β_e so rotating the actual overlap by exp(−iβ_e) makes it real nonnegative. Then the sum of absolute visibility deficits is exactly

    L = (1/2) Σ_{e,s} r_e^s ‖u_i^s − exp(i(θ_e^s−β_e)) u_j^s‖².

In each sector telescoping the three vector differences bounds the chord from 1 to exp(i Σ_e(θ_e^s−β_e)) by the sum of its three norms. The distance between the two sector endpoints is therefore at most √(2LW) by Cauchy–Schwarz. Their relative phase cancels the unknown β_e.

For α=arg(s c_e^s) the wedge forces |α|<π/6 and h≤2r_e^s sin(π/6−|α|), since 7/4>√3. The relative phase is π plus a signed sum of six such angles modulo 2π. Its circular distance from zero is at least π−Σ|α|≥hW/2. The chord is therefore at least hW/π by concavity of sine. Since Σ r_e^s≤3 by sector Cauchy–Schwarz, W≥12. In conclusion

    L ≥ h² W/(2π²) ≥ 6h²/π².

This estimates all competing repairs using only the unrepaired fringes. No tomography of the optimal operations, record vectors or inverse source rotations enters.

## SLW2 · CONDITIONAL · Independent random triangles within the shot cap

Use three groups of mass 1/4 under the original label law μ. Draw one independent conditional label per group to make a triangle. Draw three independent triangles, with no retries. For each triangle use 5500 fresh equal path superpositions per edge and quadrature, keeping its chosen labels fixed. Total 99000 electron preparations. Use the CFN1 matched path splitter with phases 0 and −π/2 on the second path and resolve both sector and output sign. Score ±1 on a port in sector s and zero in the other sector. The expectations are Re c_e^s and Im c_e^s by the balanced splitter formula. This is the joint port-sector score per launch, without conditioning on successful clicks. Missing events scored zero must fit the bias contract.

Use independent trials given labels with a fixed common source model. Require both signed linear combinations s Re c ± (7/4) Im c to have absolute systematic score bias ≤0.002, including drift, phase references, branch imbalance, preparation consistency and counter errors. The same three branch vectors must apply across all pair choices, with phases factorizable into single-branch phases. A single measured pair phase need not be physically meaningful by itself. The loop cannot tolerate arbitrary unaccounted phase shifts specific to the chosen edge.

Declare only if all 36 empirical linear combinations are ≥0.125. For a fixed combination the one-sided deviation bound at t is exp(−5500 t²/(2(1+(7/4)²))) by multiplying centered exponential moments of independent bounded quadrature samples, as in BPM2. Let p be the probability a random triangle satisfies SLW1 with h=0.033. A bad triangle has at least one fixed violating combination, so it passes with probability at most the bound at 0.090. No union over scores is needed in this direction. If p≤0.15 the probability all three pass is at most (0.15+exp(−5500·0.090²/(2(1+(7/4)²))))³ <0.004.

For any measurable joint repair the μ² mean deficit J before taking the infimum is at least (2/16) E[L] by the six ordered cross rectangles and nonnegativity elsewhere. Thus p>0.15 implies J>0.000012 even after taking the infimum. This conclusion concerns the whole distribution of labels, without assuming continuity or within-group constancy. For CFN2 every signed real sector amplitude is at least 0.98/4=0.245 and imaginary parts vanish. Even allowing the bias above, the probability of missing declaration is bounded by 36 times the one-sided tail at 0.118. The [rational check](checks/sector.py) and [receipt](experiments/sector.txt) bound this below 0.003. These are predicted error ceilings. No calibration samples or auxiliary tolerances have been inferred from the unused 1000 launches.

## SLW3 · NO-GO · Hidden multiplicity can duplicate every fringe

Take the very same internal algebra on two three-dimensional factors but allow an unobserved three-dimensional multiplicity. The CFN2 model with a fixed blank multiplicity is indistinguishable by these tests from preparing in each sector a fixed internal unit vector and placing the entire original sector vector including its norm in the multiplicity. This preserves all c_e^s for every pair and therefore all probabilities at every path phase. It can be implemented by a sectorwise swap after preparation. In the second model branch-dependent commutant rotations align all nonzero multiplicity directions to one common vector per sector, attaining all pair optima simultaneously. Thus J=0 there. No increase in sample count for these settings alone can remove this ambiguity. Energy or timing modes can supply such a multiplicity if the record excludes them.

## OPEN

Can extra record-only tests bound the leakage into variable multiplicities cheaply enough to preserve a finite-sample certificate? Identify a physically enforceable record boundary or certify preparation purity and common mode occupancy independently of the preparation rotations.
