# Overlapping local contacts without narrow seams
## Record check
[Design](DESIGN.md), [screen](bibliography/), [disjoint array](../phase-2987-spatial-array/LAW.md), [even-sector bound](../phase-2986-oracle-gap/LAW.md). Reopen 2987-7 by increasing the capture duration. The profile examples were chosen to compare a matched statistical target and a slower alternative. Retain the conditional bath pulse and its separate costs.

## OA2988A · CONDITIONAL · Geometry
Use SA2987A with eight empty levels per line at equal pitch l=1/8. Across the middle half-pitch centered at each internal boundary interpolate adjacent weights from (1,0) to (0,1) by (1−q,q) with q(s)=3s²−2s³ in the fractional transition coordinate. Elsewhere use the corresponding unit weight. The nonnegative weights p_j sum to one. Each support has length at most 3/16, with at most two active contacts at a point. The contact span is therefore up to three times the previous disjoint cell width. This prices the memory reduction. Assume coherent simultaneous hopping with independent spatial amplitudes. Use SA2987B's normalized flat profile f with two outer ramps of width h. The bath kinetic operator and time units are unchanged.

## OA2988B · PROVED · Exact collective channel
Choose c_j=(∫p_j |f|²)^(1/2) and V_j=p_j f/c_j. These columns have norms at most one. Implement their actual strengths without separately normalizing them. For every memory vector z,

    ‖Vz‖² = ∫|f|² |Σ p_j z_j/c_j|² ≤ ∫|f|² Σ p_j |z_j/c_j|² = ‖z‖².

Moreover Vc=f and V*f=c, so the coupling has norm exactly one. During the drift-free trial evolution the memory direction c and field direction f give a closed two-dimensional system even though the columns overlap. Internal transitions have width 1/16. Every column has matched first derivatives at the joins and is in H² after zero extension. There is no internal seam error.

## OA2988C · PROVED · Mismatch and motion
The even leading sinc mode p decreases from the center on the right half by the positive cosine representation in OG2986B. Both p and f are nonnegative and nonincreasing in absolute position. Integrating (p(x)−p(y))(f(x)−f(y))≥0 over two independent uniform positions gives ⟨p,f⟩≥⟨p,1⟩⟨1,f⟩. Thus the squared projective sine distance is bounded by

    1−(1−.05²)(1−26h/35)

using SA2987B. This sharpens the triangle estimate without assuming the bandwidth known.
Use g(t)=(π/τ)sin²(πt/τ) during capture. Propagate the measured memory c backwards as in SA2987C. Its trial field norm is sin of the remaining pulse area, which becomes the cosine at the reflected time since g is symmetric with total area π/2. The mean square is exactly 1/2. By Duhamel and Cauchy–Schwarz the loaded vector error from motion is at most τ K/√2, K²=24/[h³(1−44h/35)]. The tag loss is at most twice this error. Drift into other directions is included by unitarity of the full propagator. This argument uses the bounded self-adjoint off-diagonal extension of V, not an independent swap approximation for each contact.

## OA2988D · PROVED · Routing and controls
Repeat the sequential SA2987D rotations with the weights c. Their squared sum is one, and seven adjacent rotations per line map the cumulative normalized vector to the final memory. Both lines operate in parallel. The architecture needs 16 auxiliary levels and 14 routing pulses total. Latency after the bath drive is (7+τ)ℏ/E₀ with E₀=ℏ²/(2mT²), retaining one time unit per rotation and ignoring reset. Two final memory occupations and one signal counter are read. The capture peak in E₀ units is π/τ and peak temporal derivative in E₀²/ℏ units is π²/τ², since ‖V‖=1. These ratios compare capture controls only, not total experiment duration or peak of the preceding conditional pulse.

## OA2988E · NUMERICAL · Matched record
[Rational replay](checks/control.py), [output](experiments/control.txt). Subtract 2d²+2bd+2τK/√2 from the PM2984E floors using OG2986D, with d the rounded-up sine bound in C. LT2985D with one mode and both tolerances .016 gives the following radius bounds at above .95 coverage with 45000 reference and 55000 target attempts for each design.

| Capture | Outer h | Duration τ | Narrow | Intermediate | Slow |
|---|---:|---:|---:|---:|---:|
| Disjoint baseline | .001 | 10⁻⁸ | .189 | .251 | .369 |
| Overlap, matched | .004 | 3·10⁻⁷ | .188 | .248 | .363 |
| Overlap, relaxed | .025 | 10⁻⁵ | .209 | .309 | .525 |

Relative to the baseline, peak coupling drops by factors 30 and 1000 and slew by 900 and 10⁶ respectively. The matched design has dimensionless peak below 10476191 and slew below 109750566893425. The relaxed bounds are 314286 and 98775510205. This compares sufficient certificates with different spatial footprints. It does not show the earlier design could not achieve similar performance. The width T, temperature conditions, prescribed coupling shapes, memory coherence and signal readout still matter for implementation.

## OA2988F · NO-GO · Independent normalization
If adjacent overlapping columns are each normalized and retain the same positive shapes, the Gram matrix has a two-column principal block with diagonal ones and positive off-diagonal overlap r. Testing the equal superposition gives squared norm 1+r>1. Therefore the unit peak budget cannot be inferred by treating these contacts as disjoint swaps. The collective normalization in B is material.

## OA2988G · OPEN · Remaining comparison
The controlled parity drive can now dominate the capture budget. Compare both controls in common units against a matched, explicitly priced signal-only receiver and separate any strictly local information gain from access to extra stored modes. Detector material feasibility and priority remain open.
