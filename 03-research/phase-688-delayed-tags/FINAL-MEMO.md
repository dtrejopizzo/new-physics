# CLOSED · Delayed comparison with physical spectator pointers

## Record check

[687-1](../phase-687-spectator-ready/FINAL-MEMO.md) waited for remote equality before settings. [Search limits](bibliography/README.md). Pointer error family, timing layout and contraction grid chosen during analysis. [Exact check](checks/late.py), [receipt](experiments/late.txt) adapt the 687 transfer checker. A trial contraction of 130 parts per million failed at s=.8 and matched-link floor .96. The final check uses 120 there. No general postselection or priority claim.

## DTC1 · PROVED · Delaying comparison but not commitment

Use SPR1's fixed trial IDs, mode transitions and skip rule. In every candidate round each station commits a tag or erasure to a write-once record before either setting is drawn. Draw fresh independent inputs on every candidate, even when the tag will not match. Record an output, assigning a fair sign on logical loss. Only afterwards compare the committed tags by ID. Apply the SPR3 multiplier on valid equal tags and one otherwise. Exchange the resulting mode and routing decisions before the next round. Do not pair by detection times.

Condition on the entire pre-choice history, including both tags and hidden variables. The hit indicator is already fixed in this conditioning even if no station yet knows it. Therefore the conditional capital bound is unchanged under the same independence and isolation assumptions. For power on ignored outcomes the model assumes local instruments with all unused systems discarded and no feedback into the source. Summing over ignored results of a trace-preserving instrument leaves any future reduced state unchanged. Thus delayed comparison has the same hit and scored-win kernel as advance comparison with the same physical noise.

If a station can instead select a tag after its setting, take constant positive outcomes, Alice tagging valid zero only on input zero and Bob always tagging zero. Every accepted trial wins CHSH locally. This is why irreversible pre-choice registration is a physical assumption. No integrity protocol is established here.

## DTC2 · CONDITIONAL · Controlled pointer readout and cancellation

Represent the one-electron rail label as (logical bit l, spectator bits b₁,b₂). For each spectator independently use a fresh one-electron dual-rail pointer initialized at zero. In the occupied signal rail sector apply exp(−i θ Y) to that pointer with

    θ = b_j π/2 + (−1)^l ε_j.

This models equal and opposite logical crosstalk angles, which may differ across stations and bits. For b_j=0 the correct amplitude is cos ε_j and the wrong amplitude is (−1)^l sin ε_j. For b_j=1 the wrong amplitude gains one further minus sign while the correct amplitude remains cos ε_j. Thus the error probability is sin² ε_j independent of the logical value. A wrong reading applies logical Z up to a spectator-dependent phase. Ideal classical copying of the pointer label is assumed, apart from independent pre-choice erasure as in 687.

On an intact aligned link the true spectator strings agree. Conditional on a reported match both flip masks must agree. Their logical Z corrections therefore cancel on the logical Bell vector, including after computational dephasing. The spectator-dependent signs are harmless because the remaining spectator rails are traced out and the logical state factors on each matching branch. With flip probabilities e_Aj,e_Bj the intact-link match probability before erasures is

    m = product over j of [(1−e_Aj)(1−e_Bj)+e_Aj e_Bj].

For |ε_j|≤.10 radians the bound sin² ε_j≤.01 gives m≥.98²>.96. For .05 radians m≥.995²>.99. These are model-specific tolerances. They do not cover arbitrary coherent overrotations, leakage of the logical bit into readout circuitry, or independent classical bit flips after the coupling.

A noninternal pair has an independent uniform endpoint even given earlier controller history as in SPR2. Its reported spectator remains uniform and the logical state stays maximally mixed conditional on that tag, because each mask applies only a phase. Hence the unlinked match probability remains 1/4 and its win probability remains 1/2. Full-rail pilots are as in 687 and bypass the imperfect pointer circuit.

In the CPI2 controlled-hopping model the nominal generator for bit j is the sum of the four signal rail occupations with that bit set times pointer Y. It is quartic in fermionic operators and has norm one in the fixed charge sector. The four mutually exclusive rail terms can be driven in parallel if independent. Include the small signed errors by bounding each integrated angle by A=π/2+.10. A triangular pulse of duration max(2A/g₀,2√(A/s₀)) suffices for peak angular rate g₀ and slew s₀. Two serialized pulses plus sensing and latching determine the tag time. These controls require separate experimental justification.

## DTC3 · PROVED · Modified finite power certificate

In SPR2 write l for the surviving internal-link probability conditional on the controller path, τ for joint preliminary read success, η_A η_B for the product of logical efficiencies and C=(4+3v)/20. For candidate rounds

    H=τ[l m+(1−l)/4],     W=H/2+τ l m η_A η_B C.

An intact mismatched link is lost, not reclassified as a uniform pair. Pilot H remains τ[l+(1−l)/8]. The same four-state transfer proof applies. In particular the candidate hit branch has weight W/r+(H−W)/t and the miss branch still consumes an extra slot. The matrix is separately affine in m and the previous clock and channel variables. The checker verifies both endpoints of the extra interval and all previous corners. It bounds the span times the threshold square root times the contraction to power 33333, using exact rational arithmetic. Each receipt row gives s, bet, contraction in parts per million, threshold square root, reciprocal miss bound and integer vector.

| Toggle range | Minimum m | Bet | Contraction ppm | False alarm ≤ | Miss < |
|---|---|---|---|---|---|
| .8000–.8001 | .99 | 3.06 | 150 | .01 | 1/12 |
| .8000–.8001 | .96 | 3.06 | 120 | .01 | 1/5 |
| .8400–.8401 | .99 | 3.10 | 400 | .0001 | .001 |
| .9200–.9201 | .99 | 3.17 | 1600 | .000001 | 10^(-16) |
| .9200–.9201 | .96 | 3.17 | 1550 | .000001 | 10^(-15) |

The source, efficiency and visibility ranges of SPR3 remain required. The new protocol needs logical choices and readouts even on candidate misses. The maximum remains 99999 emissions, not 99999 accepted tests.

## DTC4 · CONDITIONAL · A causal timing budget

Let Δ be the arrival spacing, with site one routed to Alice at time zero and site two to Bob at Δ. Use synchronized clocks and pad both local tag operations to duration T. Choose settings simultaneously at Δ+T+g where g covers timing uncertainty and ensures both tags have latched. Let R bound setting generation through final logical output, L be station separation, c the signal speed limit and J a worst relative synchronization and localization time allowance. Require R+J<L/c. Let D include complete post-readout classical exchange and next routing setup, with D≥L/c for point-to-point communication. For local switching at the receiving stations a sufficient no-skip cadence is T+g+R+D≤Δ, padding pilots to the same schedule. This assumes access to the next site at the receiving network without upstream feedback and a source capable of this spacing.

If independent logical dephasing at rate γ acts from arrival to the end of readout and commutes with the modeled operations up to the final instantaneous basis projection, the joint transverse visibility is exp(−γ[Δ+2(T+g+R)]). The certificate requires γ[Δ+2(T+g+R)]≤log(25/24). An advance comparison taking an extra C_time at both stations before choices adds 2γ C_time to that exposure at fixed Δ. The delayed design removes that contribution. It does not remove D from the cadence or permit unbounded separation: D≥L/c>R+J forces Δ>T+g+2R+J. Source survival over Δ must independently meet w≥.98. Noncommuting readout noise needs a channel calculation instead.

## OPEN

Test generic detector backaction that records some logical information even on correct tags, and price the full timing region against independently measured device parameters. No laboratory feasibility or novelty verdict follows.
