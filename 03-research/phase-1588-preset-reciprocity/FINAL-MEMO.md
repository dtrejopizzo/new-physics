# CLOSED · Where feedback acts and what fixes the phase
## Record check
[Screen](bibliography/). Reopen [1587 D](../phase-1587-capture-converse/FINAL-MEMO.md) under preset rotations. Use [1586](../phase-1586-filled-parity/FINAL-MEMO.md) with a selectable lossless output rail mixer before its two identical dots, common fixed q≥.81 and offset, fresh trials. The detector can select any real two-plane by [1581 A](../phase-1581-orbital-visibility/FINAL-MEMO.md). Only this output selection uses feedback. Tilt choices and the extra 360 trials are post-design. Priority OPEN.

## PR1588A · PROVED · Reciprocity with finite feedback
Let E be the six-by-two real orthonormal frame of the source block after the unknown mixer, P=EEᵀ, and W the selected detector frame. Cycle the source internally through angles θ/2 with θ=0,π/2,π,3π/2. For C=EᵀW the even probability in 1586 has a constant part plus

    q tr(CCᵀ R(θ/2) Z(z) R(θ/2)ᵀ)/4,

where Z(z) has diagonal x,−x and both off-diagonals y. This follows by compressing the detector projector into the source coordinates. The constant part is a common offset plus ⟨A,L⟩/8 with A=q(P−I/3), L=WWᵀ−I/3. Over the four angles the modulation has zero mean and mean square q²r² times the squared eigenvalue gap of CCᵀ divided by 32, r=||z||. The gap is unchanged for CᵀC=WᵀPW since traces and determinants agree. In particular its square dominates the squared diagonal difference in this detector frame.

Take the 360 ordered frames of [1583 A](../phase-1583-blind-frame/FINAL-MEMO.md) as W, with 15 repetitions per angle, totaling 21600. The 120L even pilot has exactly the bias and variance bounds of 1586 C by centering. Averaging the squared gap times q² gives a²/5, a=||A||: the diagonal difference and twice the off-diagonal are the contractions against D,F whose summed second moment is I/5. Thus pilot modulation energy per r² is q²/120. Draw one detector pair by [1585 A](../phase-1585-feedback-divergence/FINAL-MEMO.md) using that pilot. Its expected squared diagonal difference times q² exceeds .458 by 1586 C. Keep this pair for 78040 shots, 19510 per preset angle. Reserve 360 shots for C below. The source sequence is independent of pilot outcomes.

The mean squared ideal modulation per r² over the full budget, ignoring the reserve, is at least

    .216·.81²/120 + .7804·.458/32 = .012350455 > .111².

Every center model is constant within each phase cycle. Applying the conditional KL and score arguments of 1586 C–D to the first 99640 shots (zero padding their contrast for the bound) gives at least 2N(.111r−.002)² nats for .5≤r≤1 under stationary word TV errors ≤.001 and directional efficient information at least 4N·.111² at the ideal center, N=100000. The reserve cannot reduce information. These are the same certified lower bounds, not equality of experiments. They retain the 1587 C comparisons to preassigned two-row captures. There are at most 1440 pilot blocks, four exploitation blocks and 360 reserve blocks. With stored sources and static output presets per aperture, charge separately up to 1804 changes per mixer using the logarithm budget of 1582 C. This changes control hardware relative to 1586.

## PR1588B · NO-GO · Two fixed preparations
Cycling only within the source block leaves the disk angle unidentifiable: any rotation of z can be undone by changing the mixer by the inverse block rotation, commuting with the entire cycle. Even adaptive downstream operations see identical inputs. The pointwise score bound in A concerns directions at a given mixer. It does not itself fix a global phase convention.

More generally no two fixed passive source rotations R₁,R₂ suffice uniformly. In real coordinates at r=1/2 the input is I/8 plus one quarter times a rank-one projector on a unit line vector u in the first block. As the phase traverses the circle, u traverses all unoriented lines there. The two prepared projectors modulo common SO(6) are classified by |uᵀR₁ᵀR₂u|: sign lifts can match the Gram matrices and the resulting span isometry extends with positive determinant in the unused complement. This scalar is the absolute value of a constant plus a first harmonic in the disk angle, by expanding u=(cos(φ/2),sin(φ/2)). Either it is constant or reflection around a harmonic extremum gives distinct equal values. The unknown mixer can therefore match both preparations simultaneously. This holds for all downstream measurements, on identical independent outputs with invariant spectators, for each fixed pair of settings. It does not cover general source redesign.

## PR1588C · PROVED · Three settings suffice for the entire disk
Use the identity plus two rotations that leave respectively the lines a₁=(1,0), a₂=(1,1)/√2 fixed in the source block and rotate their in-block perpendicular by π/2 into an outside axis. These are SO(6) rotations. For each setting measure the 180 distinct detector planes of 1583 A (outer sign omitted). For the identity use the pilot angle zero. The two tilts use the reserve, one shot per plane and setting. This specifies a population experiment, with probabilities defined even for a single draw per setting.

Let ρ_i denote the rotated and mixed real six-dimensional density. Even probabilities are a common scalar plus q tr(WWᵀρ_i) by 1586 A and the decomposable projector formula. Since L is centered with second moment I/15, averaging 15L times these probabilities gives T_i=q(ρ_i−I/6) exactly. The outer sign never affects L. The eigenvalue −q/24 occurs at least four times and is unique with this multiplicity, so q is identified. The largest eigenvalue is q(1/12+r/4), fixing r. At zero stop. Otherwise the leading eigenline is simple, including at r=1/2. Write its projector as H_i. In the initial block let u=(cos(φ/2),sin(φ/2)) with z=r(cos φ,sin φ). The unknown mixer cancels from overlaps:

    √tr(H₀ H_j)=|uᵀR_j u|=(u·a_j)²,  j=1,2.

Twice these values minus one give cos φ and sin φ respectively. Together with B this proves the minimum of three deterministic preset rotations for exact global identification under noiseless probabilities. The combined design uses six source settings, not three. It pays for identifiability inside N but gives no small angular error guarantee from one shot per tilt plane.

## PR1588D · NUMERICAL · Checks
[Certificate](checks/local.py) checks the counts, energy, rational line overlaps and the reciprocal gap identity on a grid. [Output](experiments/local.txt). Next bound joint phase and radius risk under repeated tilts and common mixer drift. All gates OPEN.
