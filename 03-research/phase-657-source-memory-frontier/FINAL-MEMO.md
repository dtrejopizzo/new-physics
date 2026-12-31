# CLOSED · One run and the ensemble it came from

## Record check

[656-1](../phase-656-correlated-input-audit/FINAL-MEMO.md) reopens without a fixed conditional code marginal. [Search limits](bibliography/README.md). Private reversals, the second schedule and the shrinkage argument were added during analysis. [Rational bounds](checks/source.py), [receipt](experiments/source.txt). Priority open.

## SMF1 · PROVED · The estimand and the original intervention

Use the two-block continuum code of [650](../phase-650-complete-compatible-record/FINAL-MEMO.md), PBR1 balanced settings, the static frame, and the joint-extension and control budgets of CIA2–3. In each of n unknown slots let ρ_t be the reduced code state conditional on the recorded past immediately before current axes are drawn. It may vary arbitrarily, with causal dependence on past interventions and outputs. The apparatus may learn the axes, and the joint extension can vary with them provided the committed code marginal does not. The exterior residual and setting-independent gain assumptions remain. Define

    R_n = (1/n) Σ ρ_t,       μ_n = E R_n.

Both are defined for the actual experiment including its policy. R_n is a random average of conditional states, not the hidden pure-state decomposition of the source, the final state, or a counterfactual unmeasured history. μ_n is an across-run target. The norm below is Hilbert–Schmidt.

First retain CIA3's 81000 unknown slots and two 9500-slot reference blocks, but draw both unknown axes independently uniformly after commitment each slot. For each word of weight j multiply the CIA2 score by 3^j on a match, zero otherwise. Conditional expectation in the nominal model now gives exactly the attenuated word of ρ_t by iterated expectation. The second moment is at most 3^j 4^j. Gain scores are likewise multiplied by three on a local Z match, giving second moment ≤6. The conditional mean perturbations are unchanged since inverse matching cancels the match probability. Thus the variance terms for singles, products and gains are 12/81000, 144/81000 and 6/81000, exactly those of CIA3. Subtract predictable means before averaging; no conditioning on the final R_n is needed. Applying the same deterministic clipping, denominator and rotation bounds gives E||Rhat−R_n||²<.334, with no additional input controls.

## SMF2 · PROVED · A stronger schedule using trusted rotations

Instead allow independent private logical unitary reversals after axes are selected. For an X or Y readout apply logical Z on a fair negative coin, otherwise identity. For Z use logical X on the negative coin. These act within each charge-one block, without transferring labels to the detector. They require active access to the code at preparation, with its physical cost not priced here. They reverse the intended sign even in the presence of the common static logical Z frame rotation: transverse reversals commute with that rotation, and Z readout is invariant under it.

Write L_i for the coin signs and Y_i for electronic output signs. The nominal score for subset J is Π_{i in J} L_i Y_i. Expand using PBR1's conditional affine response. The joint code–bath state need not factor. Any term omitting an incident factor at i is independent of L_i after the local subsystem trace, even if the bath steers the other subsystem. In the full term, the balanced projected sign operator changes by L_i, so averaging leaves precisely the product of gains and visibilities times the word of the committed state. CIA2's number-diagonality argument still applies after local rotations. Only the score weight has changed. The interference cancellation requires the independent residual modes and the private choices; arbitrary instantaneous feedback is excluded.

Use 10000 calibration copies with both incident Z occupations privately drawn as fair signs, and estimate q_i by averaging input sign times output sign, clipping to [.897,1]. Their RMS errors are bounded by g=1/√10000+2τ. Use two 10000-copy coherent reference blocks with the same private reversals for XX and YY respectively. Use n=70000 unknown slots with fresh uniform axes. The same martingale reasoning now bounds the attenuated single and product RMS errors by

    m=√(3/n)+2τ,      d=√(9/n)+4τ,

where τ=.002 is the row tolerance from PBR2. For axis factors v=(.59,.59,1) and q=.897 the squared risk in the rotated frame is bounded by

    B = [2 Σ_i ((m+g)/(q v_i))² + Σ_ij ((d+2g v_i v_j)/(q² v_i v_j))²]/4.

Here the denominator correction is bounded using the actual visibility before substituting its lower bound; the gain-only term cancels that visibility. This is Pauli inversion with density projection, as in CIA3. Normalizing the reference vectors as in FCC4 costs an additional RMS ≤4(1/√10000+2τ)/(.59q). Adding to √B gives **E||Rhat−R_n||²<.061**. This is not a same-intervention improvement over SMF1. It uses a different policy and more demanding source access.

## SMF3 · PROVED · A sharp ensemble floor

For either policy, consider the subclass of sources drawing one classical label J from a distribution p on the four orthogonal code words, then emitting that same word in every unknown slot of the run. The reference devices, auxiliary states and calibrations are independent of p. By total expectation μ_n=diag(p), regardless of how much the history reveals about J. The entire transcript is a stochastic processing of one draw J. Even direct knowledge of J cannot remove this uncertainty.

Put prior mass 1/2 at the uniform p and 1/8 at each of the four vertices. Given J=j the posterior has equal probabilities on uniform and vertex j. Their midpoint has conditional squared risk 3/16. Conditional expectation minimizes squared error even among arbitrary matrix estimates. Thus every such protocol has worst ensemble risk at least 3/16, for any run length. The example uses classical source memory only.

Conversely, for any four-dimensional random density R with μ=E R, set A=(R+I/4)/2. Then

    E||A−μ||² = (E tr R²−1/4)/4 ≤ 3/16.

The cross term vanishes on centering. Hence using (Rhat+I/4)/2 gives ensemble RMS ≤√(3/16)+√(E||Rhat−R_n||²)/2. The SMF2 certificate gives squared error <.310 at 100000 attempts. For either schedule with nominal controls (τ=0), fixed positive budget fractions and increasing run length, the uniform R_n risk tends to zero. Thus the **asymptotic minimax ensemble risk is exactly 3/16** in that model, even though the run-average target is consistent. At fixed nonzero perturbation budget we have bounds only. Multiple independently restarted runs are outside this lower bound.

## SMF4 · NO-GO · Late source choice

Without commitment, even the run average can be hidden. For the uniform Pauli schedule use maximally mixed two-bit states when the first axis is X and (I±X⊗I)/4 when it is Y or Z. Take independent ideal auxiliaries and the same calibration and reference inputs. Both signs give identical selected count laws, including after private flips or replacements, since the X contrast is never read on a biased copy. The frame can be zero. The realized post-axis average states differ by f X⊗I/2 where f is the observed fraction of non-X first axes. Their squared distance is f², so the common-transcript midpoint lower bound is E f²/4≥1/9. Here the target is the average of actually supplied post-axis states, not the pre-axis conditional average in SMF1. The apparatus must enforce the order of preparation and setting choice to use the positive result.

## OPEN

Price the source-side interventions, verify commitment with a physical delay and estimate the number of independent restarts needed under partial memory decay. The fixed perturbation minimax floor and arbitrary interacting phase-space families remain unresolved.
