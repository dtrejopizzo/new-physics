# CLOSED · A single optimal constant answer controls an entire cone

## Record check

[964-2](../phase-964-polarized-flag-recovery/FINAL-MEMO.md) forced suboptimal signs. Here optimality itself is the constraint. [Design](DESIGN.md), [sources](bibliography/). All results are analytic. Priority open.

## OSC1 · PROVED · Hemisphere obstruction for arbitrary memory

Let n_j=c e+s v_j, with c²+s²=1, c>0, 0<s≤1/3, unit v_j perpendicular to e and weighted mean zero. The positive weights sum to one. On any normal joint state of a spin and any visible von Neumann memory, write f_j(H)=ρ((n_j·σ) tensor H) and t=Σ w_j ||f_j||. The spin may be polarized. Suppose a deterministic answer is optimal for even one j, including a tie. Then t≤c. No lower bound on that question's probability is needed.

Proof. A constant answer is optimal exactly when the signed functional is positive or negative, by the Jordan decomposition. Reverse every question if needed so f_0≥0, changing e and the transverse vectors by a common sign. For any memory effect H of positive probability p, its normalized conditional spin has Bloch vector r with z=e·r and n_0·r≥0. Hence z≥−s by c z≥−s√(1−z²) when z<0. For every j,

    −n_j·r ≤ −c z+s√(1−z²) ≤ c(1−z)/2.

Indeed 2s√((1−z)/(1+z))≤2s√((1+s)/(1−s))≤c is equivalent at the worst endpoint to 2s≤1−s. Multiplying by p shows −f_j(H)≤c ρ(P_minus tensor H), where P_minus is the spin projection opposite e. Zero probability effects contribute zero. Taking the supremum over H gives the same upper bound with H=I on the right for the negative Jordan mass. Consequently

    t ≤ Σ w_j f_j(I) + 2c ρ(P_minus tensor I) = c,

by centering. The maximizing effects need not be jointly measurable. Only their individual domination by the same longitudinal population was used.

The cutoff 1/3 is sharp for this pointwise comparison only. Choose opposite transverse directions v_0 and −v_0, and pure r=−s e+c v_0. It has n_0·r=0. The opposite question gives −n_j·r=2cs, greater than c(1+s)/2 when s>1/3. This is not a violation of the averaged assertion.

## OSC2 · PROVED · Quantitative obstruction at imperfect optimality

Let s<1/3. Orient the chosen question so f_0(I)≥0 and let ε=||f_0||−f_0(I), the bias sacrificed by the best constant. For a unit-ball r we bound −n_j·r−c(1−z)/2 by (−n_0·r)_+. Indeed when z≥−s the left side is nonpositive by OSC1. For z<−s, use

    −n_j·r+n_0·r ≤ 2s√(1−z²) ≤ c(1−z)/2,

since 4s√((1−s)/(1+s))≤c is equivalent to 4s≤1+s. Also n_0·r<0. Thus integrating over a single effect and bounding −f_0(H) by ε/2 yields

    t ≤ c+ε.

This also holds at s=1/3. Equivalently, above the junction every individual question benefits from using memory by at least (t−c)/2 in success probability, however small its query weight. This comparison is against a deterministic answer, not against an arbitrary early classical record.

## OSC3 · PROVED · Weight-free polarized flagged frontier

Now impose s/c≤1/3, which implies s≤1/√10<1/3. Keep the [964](../phase-964-polarized-flag-recovery/FINAL-MEMO.md) fixed faithful full memory, tracial trusted average and finite direct sum of visible qubit flags, allowing arbitrary conditional polarization. For every centered cone in this range with any positive weights the complete two-branch law of [961](../phase-961-paired-cone-frontier/FINAL-MEMO.md) holds.

For clarity, let t_l be the conditional optimal bias in branch l, p_l its common mass. The GMR1 sandwiched moment lower bound separates as the sum with weights p_l of half the conditional moments. Indeed restricted signal and reference have the same branch masses. In r=d^(1/6) T d^(1/6), each T block thus carries p_l^(2/3), giving p_l after taking the 3/2 power. No branch needs its own recovery channel.

For t_l≤c use [ZTC2–3](../phase-962-centered-cone-recovery/FINAL-MEMO.md) on the conditional moment. Its Young inequality and transverse absorption require only the product reference with tracial spin, actual score and memory density. They do not require that the conditional signal spin be tracial: the factor 1/2 came from global Pauli domination before splitting. This gives the low root branch [(1+t_l/c)^(3/2)+(1−t_l/c)^(3/2)]/4.

For t_l>c, OSC1 excludes every deterministic optimizer. All optimal qubit sign symmetries must then be traceless. The correlation lengths give the conditional bias exactly and the Bell test argument of PFR3 gives the high root branch (1−q)^(3/2)+q^(3/2), q=(1−√((t_l²−c²)/s²))/2, via the synthetic pair in VSS3. Convexity across the flags and PCF4 adversaries finish the proof. By data processing before the split this extends as a lower bound to any state-specific normal memory readout into such flags retaining the bias.

## Scope

The scalar obstruction applies to arbitrary memory. The exact upper-branch recovery proof still requires a flagged-qubit witness or equivalent structure. For general memory the unresolved cases above c must have no deterministic optimizer even locally on the high-scoring branches. Next test irreducible triples of noncommuting guess symmetries without a qubit compression. No device or priority claim.
