# CLOSED · Probe calibration inside the emission budget

## Record check

[689-1](../phase-689-pointer-leakage/FINAL-MEMO.md) leaves calibration open. [Index search](bibliography/README.md). Thresholds selected analytically and by exact tail comparisons before any observations. [Checker](checks/budget.py) adapts the 689 transfer test with [receipts](experiments/budget.txt) in upward rounded parts per million for probabilities. The second single-probe threshold of six was discarded for higher false certification.

## CBP1 · PROVED · Product probes with unknown phase

Assume fixed independent population-preserving channels after signed tags, multiplying the logical 01 entry by complex c_A,c_B of modulus at most one. This includes imperfect fixed diagonal corrections. Their action is independent of spectator, mask, past and source. For the aligned logical Bell state with real incoming visibility v0, the outgoing XX correlation on linked matches is v0 Re(c_A c_B), since equal signed masks cancel. ZZ remains one. The unlinked argument of PLK3 survives by unitality. No claim about environmental distance estimation follows.

Choose a fair random station. Send a trusted logical X-positive electron with known spectator string, require correct tag and successful trusted X readout (either sign). Repeat at that same station until valid, then draw the next station independently. Correct tags leave the logical input intact before the channel by [DTC2](../phase-688-delayed-tags/FINAL-MEMO.md). Assume neutral independent erasures, perfect preparation and analysis axes and no further phase accumulation on probes. Each completed sign has negative probability p=(2−Re c_A−Re c_B)/4. Keeping the station fixed on retries avoids efficiency reweighting.

Write a=1−2p. For a≥0 the sharp minimum of Re(c_A c_B) is 2a²−1. Indeed |c_A+conjugate(c_B)|²≥4a² and each squared modulus is at most one. Equal unit phases with real part a attain it. Thus p≤1/392 guarantees at least 1−8p≥48/49, enough at v0≥.98. The weaker linear inequality was chosen for rational arithmetic. Unknown signs of the phases matter even with perfect survival.

## CBP2 · CONDITIONAL · Two predeclared alternatives

Reserve 6800 emissions. For single probes require at least 6000 completions and at most five negatives among the first 6000. Require conditional validity at least .91 per attempt, for example independent .98 tag and logical efficiencies and correct mask probability at least .98 per station. Couple each validity draw by a fresh uniform to dominate Bernoulli .91. Shortage probability is below one part per million. In an indefinitely extended sequence the first 6000 completed signs are iid by independent fresh channels and station draws. Intersecting with completion can only lower false pass probability. Binomial lower tails decrease with negative probability by uniform coupling. Hence false certification of the visibility floor is at most .002236. For p≤1/4000 failure is at most .004451 including shortage. This high-quality regime requires independent justification.

Alternatively use 3400 trusted ideal aligned Bell probes of two electrons each. Keep matched tags with two successful X readings. Validity is at least .98⁴ times .99 under independent efficiencies and mask assumptions. Require 3000 completions with at most 16 parity errors in the first 3000. Error probability is (1−Re(c_A c_B))/2. The same argument gives false certification ≤.002743 at the boundary 1/98 and failure ≤.001932 for error ≤1/400. This alternative consumes entanglement. Choose one protocol in advance.

Run [SPR3](../phase-687-spectator-ready/FINAL-MEMO.md) with delayed comparison for 31066 rounds only on pass. Total cost ≤6800+3×31066=99998 emissions. Assume fresh source initialization with inherited survival, timing, neutral efficiencies, tag thinning, match floor .99 and incoming visibility. The inverse-capital proof uses the same vertex inequalities and H times vector span times contraction to power 31066. For toggle .8400–.8401 and bet 3.10 the miss bound is 1/500 with local false rejection ≤.0001. For .8000–.8001 and 3.06 it is 1/9 with local false rejection ≤.01. Calibration precedes fresh choices so the local bound holds conditional on calibration history. For single probes in the stated good regime at .84 the joint success probability is at least 1−.004451−.002=.993549. The probability of either a false visibility certificate or a false locality rejection is at most .002336 under the respective nulls by union bound. No posterior confidence interpretation is intended.

## CBP3 · NO-GO · Unrestricted drift

Two devices implement identity throughout calibration. One continues unchanged, the other completely dephases the logical bit thereafter by copying it to an inaccessible system. Probe laws coincide exactly and linked XX changes from v0 to zero. Any calibration-only pass rule has identical acceptance in both worlds. Arbitrary source-dependent switching also defeats scheduled interleaving if probes are identifiable.

## OPEN

Price drift with genuinely blinded interleaved probes or bounded changes, including their disturbance of renewal routing. The budget covers emitted probes and tests only. Trusted preparation, mask performance, alignment, source quality and timing are assumptions, not jointly certified device specifications.
