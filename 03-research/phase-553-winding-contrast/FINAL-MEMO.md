# CLOSED · Integer exposure contrasts

## Record check

[552-2](../phase-552-reciprocal-delay-pairs/FINAL-MEMO.md) reopens by adding a control with a different winding per bias exposure. [Search limits](bibliography/README.md). Neutral-path construction and cost allocation selected after design. Priority OPEN.

## WCT1 · PROVED · Exact alias criterion

Write all angles in T=R/(2πZ). Suppose a finite control family provides exact slopes y_i=γ+w_i θ+n_i β, with arbitrary common preparation phase γ and integer signed winding and bias counts. Then θ is identifiable for all parameters precisely when the integer span H of (w_i−w_0,n_i−n_0) contains (1,0). Sufficiency follows by adding integer multiples of differences. This criterion is about ideal slopes. A zero-contrast input need not reveal them.

For necessity, if e=(1,0) is outside H, define a circle character on H+Ze vanishing on H and taking e to 2π/m when e has finite order m in the quotient by H, or π for infinite order. It is well defined by the order relation. Extend it to Z² by adjoining the other basis vector. If a least positive multiple p of that vector belongs to the current group, choose any p-th root in T of its assigned value. Otherwise choose zero. Every relation is then respected by division with remainder. The resulting character evaluates as wΔθ+nΔβ with Δθ nonzero. Offset γ by minus the change of the base slope. Every slope is unchanged. The same argument works with more integer nuisance coordinates by adjoining generators successively. Without an unknown offset use the raw rows instead.

## WCT2 · NO-GO · Reversal alone

With only positive and negative unit winding per elementary exposure, every path has w congruent to n modulo two. Simultaneously adding π to θ and β leaves each path amplitude unchanged even before recombination, including any coherent superposition, arbitrary adaptive repetitions and any common preparation. Hence reversal reveals at best 2θ from the two elementary slopes. This is an exact ambiguity even with known γ. The [RDP3](../phase-552-reciprocal-delay-pairs/FINAL-MEMO.md) disjoint-target argument caps availability at 0.01 for uniform 0.005 safety and target radius below π/2. A branch carrying an independent phase reference outside this model can change the conclusion.

## WCT3 · CONDITIONAL · Neutral and linked paths in the continuum

Use rows (0,1) and (1,1). In each slot, at the [SLR2](../phase-548-serial-label-routing/FINAL-MEMO.md) label plane, reserve length 20π on every path. Split it into 255 equal segments. On path j expose the first j segments to bias holonomy β_s each, with signal holonomy cθ per exposed segment on tag c=0,1. Remaining segments are plain padding. This models a second, independent connection traversed equally on neutral and linked paths. One geometric prescription is equal-length windings around a bias flux with only the linked path also surrounding a signal flux. It requires independently localized fluxes, equal bias circulation and reflectionless guides. A bias intrinsic to the signal interaction and absent on the neutral path fails this prescription.

Explicitly on each segment of length l use a real smooth compactly supported vector potential A with integral β_s+cθ on exposed segments and zero otherwise, in units absorbing charge and Planck's constant. Use (−i∂−A)²/64 with the [FGF1](../phase-544-finite-graph-flight/FINAL-MEMO.md) unitary vertex matching. Multiplication by exp(i∫₀ˣ A) conjugates free momentum to covariant momentum and is constant near each end. Thus the domain is edgewise H² with the same value and derivative matching, unitarily equivalent to the self-adjoint unfolded graph with constant exit phase mixers. There is no reflection or momentum-dependent bias. The path multiplier is exactly

    exp(i20πk) exp(ij(β_s+cθ)).

No planar chip embedding or finite-field fabrication estimate follows from this metric graph. The gauge-invariant phases are path differences with common endpoints. A removable common gauge cannot supply those differences.

Recover the reserved length by shifting the matched signal filter exponents 1 through 50000 down by one before lossless completion, using the [MCR3](../phase-547-momentum-cell-router/FINAL-MEMO.md) spacing 20π. This multiplies the desired filter by exp(−i20πk), preserves contractivity and permits the same spectral completion at degree at most 49999. The inserted common length restores the exact matched response even for leakage between labels. Dumps remain failures. The maximum path length bound is unchanged. With RDP2 the serial segment count is at most 5999992+49999+255=6050246 per signal. Each slot installs 130560 segment positions across tags including padding. At most 66300 phase-plane serial positions are traversed over 130 attempted pairs, counting the two slots and excluding router and filter delays. This is not a bound on total device area.

## WCT4 · CONDITIONAL · Actual decisions

Use neutral-neutral for null pairs and randomly order neutral-linked for informative pairs. The old r=1,2 formula applies with r=1+c and preparation phase shifted by β_s−θ. This is an identity for each fixed parameter, independent of the assignment. Absorb the shift in the ladder by diagonal conjugation. The SLR2 error bound uses only unit modulus of path coefficients and holds directly on each occupied cell even though the preparation reparametrization applies only to the ideal comparison. Keep assignment-independent RDP2 delays, [DCL2](../phase-551-drifted-click-law/FINAL-MEMO.md) timing and DAQ1 assumptions. The same ≤0.005 unconditional wrong-report bound follows. For DCL3 power require the combined slot slope difference including β₂−β₁ within 0.0001 radians and all other DCL3 benchmark assumptions. A common arbitrary bias then cancels and availability exceeds 0.5370. No estimate of β separate from unknown preparation is claimed.

## OPEN

A linked-only residual proportional to j is again indistinguishable from θ. Next test which spatially distributed nuisance fields admit bias cancellation by geometry, and which have the same circulation signature as the target.
