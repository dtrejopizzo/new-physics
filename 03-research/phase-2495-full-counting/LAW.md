# Full orbital counting still loses phase information
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CB2494](../phase-2494-counter-budget/LAW.md) and [SP2492](../phase-2492-shared-phase/LAW.md). Replace the finite rank budget by a constraint on the entire measurement.

## FC2495A · CONDITIONAL · Experiment
Retain CB2494A with 0<η<1. Allow any passive one-particle isometry into a separable space and full occupation readout in a countable orthonormal basis, including arbitrarily many vacuum modes. Discarding outputs cannot increase Fisher information by conditional Jensen. No occupied ancilla or within-bundle feedback. Fix a real unit contrast h. Choose i,j maximizing |h_i−h_j| and write g=z|h_i−h_j|>0. Use l=2Q+2 and w=1/(2d+2).

## FC2495B · PROVED · Support at finite loss
Restrict the unnormalized signal density σ to total l and call its support projection S. Its only phase-dependent pairs have the form in CB2494C, with vacuum on every other rail. In fact any surviving off-diagonal requires complete transitions. An A exchange in opposite directions costs 2Q particles but has no phase derivative. Mixing that exchange with opposite B transitions costs at least 2Q+l. Critical terms require k>l. Thus the directional SLD L acts by a phase quadrature of modulus g on each selected i,j pair and vanishes on all strings outside informative pairs. The vacuum probability on other rails multiplies the entire pair and cancels in the score.

Every supported diagonal string has an originating product of determinants with weight w^R. Independent thinning gives diagonal mass at least w^R η^l (1−η)^(2QR−l). The single-rail off-diagonal in each disjoint pair is at most 1/4 of the geometric mean of its diagonals, so tensoring the diagonal lower comparison and pinching by number gives
    σ ≥ λ S,   λ=(3w/4)^R η^l (1−η)^(2QR−l).
In particular all partially occupied strings used below belong to S. No inverse outside S is needed.

## FC2495C · PROVED · A first occupation test
Let E_y be the effects on S for full l-click patterns, b_y their directional scores and δ the sector SLD information minus measured information, using unnormalized weights. The sector trace is phase independent. Expanding the square gives
    δ=Σ_y tr σ (L−b_y) E_y (L−b_y) ≥ λ Σ_y ‖√E_y (L−b_y)‖²_HS.
Zero effects can be dropped. For each output u let N_u=Σ_{y containing u} E_y. Equivalently N_u is the compression to S of the second quantization of the one-body rank-one effect of the output row, meaning the sum of that effect over particles. This follows by pulling back output occupation through the exterior power of the isometry. For any fixed unit vectors a,b in S,
    Σ_u |⟨a,[N_u,L]b⟩| ≤ 2l √(δ/λ) = H.
Indeed each y occurs l times. In [E_y,L] subtract b_y from L on both sides, then use Cauchy on the pattern sum and Σ E_y=Id. Absolute convergence permits countably many rows. This bounds a necessary moment of the full record without claiming that the first click alone retains its information.

## FC2495D · PROVED · Three rails force a deficit
Use distinct rails r,s,t (R≥3). For a row u let c_ri and b_ri denote squared row norms on the C_i and B_i orbitals of rail r, and x_ri=c_ri−b_ri. Define the analogous quantities for all rails. For X=C_ri B_sj and Y=B_ri C_sj, the XY commutator entry has modulus g |x_ri−x_sj| by B and the diagonal occupation formula. Therefore Σ_u |x_ri−x_sj|≤H/g.

Now use X'=C_ri B_tj and its partner Y'. Replace one orbital α in C_ri of X' by any orbital β in C_sj on the empty rail s. The resulting string Z lies in S by thinning and has no informative partner (three nonempty rails). The Z,Y' commutator has modulus g |u_α u_β| by the one-body substitution rule: annihilation removes the unique missing orbital and creation inserts the unique added one up to sign. Summing C's estimate for all (2Q)² choices yields
    Σ_u √(c_ri c_sj) ≤ (2Q)² H/g.
The same construction starting at Y' and replacing one B_ri orbital by a B_sj orbital yields Σ_u √(b_ri b_sj)≤4H/g. These substitutions require partial survival, which is why perfect capture is excluded.

Pointwise |x_ri|≤|x_ri−x_sj|+√(c_ri c_sj)+√(b_ri b_sj): opposite signs need just the difference, equal signs leave at most the smaller absolute value. Completeness of the rows gives Σ_u x_ri=2Q−2. Consequently
    δ ≥ λ [g(2Q−2)/(2l(4Q²+5))]².
This holds for each basis independently of output dimension.

## FC2495E · PROVED · Implication for the full experiment
The readout resolves particle number and SLD information adds over sectors. Each other deficit is nonnegative by the same square identity. Hence the displayed deficit holds also for full information J[h]−I[h]. Since Σ_{i≠j}(h_i−h_j)²=2d, g²≥2z²/(d−1). Dividing by CB2494C gives
    limsup I[h]/J[h] ≤ 1 − (3w/4)^R · 2/((d−1) 4d w² binom(R,2)) · [(2Q−2)/(2l(4Q²+5))]² < 1.
The estimate is conservative. It persists under randomized settings and classical adaptation across bundles by conditional score additivity. In contrast, an unrestricted measurement can measure the directional SLD at the local point. For simultaneous contrasts BG2493 gives subleading fractional loss at low survival with unrestricted bundle effects.

## FC2495F · NO-GO · Unlimited outputs as a remedy
Adding vacuum outputs cannot restore the leading coefficient even for two species. The argument ceases to certify a gap at η=1 because the substituted strings can lose all mass. It also cannot be applied to adaptive destructive counting inside a bundle, where a common output basis for every branch need not exist. Neither exception implies equality.

## FC2495G · NUMERICAL · Checks
[Controls](checks/control.py) check the scalar inequality, counting and coefficient on rational grids. They do not certify sharpness, priority or an interacting source.
