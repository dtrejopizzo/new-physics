# CLOSED · Adaptive parity tracking without a source herald

## Record check

[682-1](../phase-682-blind-bell-clock/FINAL-MEMO.md) reserved long blocks with almost no controller slips. Here the next action depends on past comparison bits, including past Bell wins. [Search limits](bibliography/README.md). A floating exploratory sweep of level caps, penalties and tilts motivated the four levels and three reported bets. It is not evidence. The certificate uses rational inequalities only. [Program](checks/track.py), [receipt](experiments/track.txt). Priority open.

## PTR1 · CONDITIONAL · Fixed-round binary rule

Use 33333 rounds, each consuming two consecutive emissions and at most one extra skipped emission. Thus at most 99999 emissions are charged. No source herald or quantum memory across rounds is used. The public level starts at zero.

* At levels 0,1,2 use the Z,Z pilot of BBC2. Agreement raises the level by one. Disagreement resets to zero and consumes one unmeasured emission.
* At level 3 perform a CHSH trial with fresh independent fair inputs. A win stays at 3. A loss resets to zero without skipping. Every test counts.

The decision for a round is fixed before its settings. Stations must exchange past outcomes and agree on routing before the next trial, with no communication between current setting choice and current output at opposite stations. Charge one fair local sign on every missed detection. The count does not price latency or the rate required to maintain visibility during communication.

For the power model take the aligned single-label source of 679 with equal, fixed start and close probabilities s. The RNS1 link survival is at least .98, receiver visibility at least .96, and each independent setting-neutral detector efficiency at least .98. Assume the fresh noise and no-feedback conditions of BBC2. The first logical qubit is read with Alice's Z,X and Bob's (4Z±3X)/5 for CHSH. Pilot and test outcomes are reduced to agreement or win respectively. Stationarity of the initial controller is unnecessary.

Condition on current controller state and its two transitions. With 0 empty and 1 pending, only path 010 gives an internal link. On that path the agreement and win probabilities are respectively

    1/2 + η_A η_B w /2,
    1/2 + η_A η_B w (4+3v)/20.

This follows from the ZZ and XX correlations in RWT3. The respective excesses lie between .98³/2 and 1/2, and between .98³·.344 and .35. On every other path at least one of the two sites is fresh maximally mixed and independent of the other on this pair. For example if an old pending half closes second, the first was an idle emission. If it closes first, the second is idle or starts a fresh link. Thus conditional comparison probability is half even if a pending electron was steered by previous measurements. This justifies evolving only the controller and level for the comparison law. No assertion of independence of the full electronic records is required.

## PTR2 · PROVED · Local false alarm control

Choose one row of the table below before collecting data. For bet parameter b>3 define x=2(b−3)/(3+b²), r=1+x and t=1−bx. Both are positive here and 3r²+t²=4. Initialize capital at one, multiply by r² on a test win, t² on a test loss, and one on pilots. Reject locality at the end when capital ≥H². Every local model with independent inputs and isolated current settings wins conditionally with probability at most 3/4 by CHSH parity. Hence capital has conditional expected multiplier at most one regardless of past memory or pilot behavior. Markov's inequality gives false alarm probability ≤1/H². No detector or transition model is needed for this bound. Selecting the best bet after seeing the data is not covered.

## PTR3 · PROVED · Uniform power certificate in the PTR1 model

For the eight states (level, controller), construct a nonnegative matrix M whose entries sum transition probabilities times the inverse square root of the capital multiplier. Specifically for controller path a→b'→c multiply the two toggle or hold probabilities. Split by the PTR1 comparison probability. Weight test wins by 1/r and losses by 1/t. A pilot disagreement additionally propagates c through one more controller step. Route to the new level from PTR1. Iterated conditioning gives the terminal inverse-square-root moment from each initial state as the corresponding entry of M^33333 applied to the all-ones vector.

The certificate constructs a positive rational vector z on each subinterval of width .0005 by 130 iterations at its lower endpoint, normalizing and truncating to integers. The proof only uses the subsequent exact checks

    max z < 2 min z,     M z ≤ (1−δ) z.

Each row is separately affine in each of the three time-ordered transition probabilities when treated as distinct variables. The program checks all eight endpoint combinations of each subinterval. Each row depends on at most one comparison excess, so checking the joint low and joint high excesses suffices. Convex interpolation covers the full box, including every fixed s in the interval. Vectors can differ between cells; arbitrary drift across cells is not certified. Positivity and Markov's inequality give miss probability below 2H(1−δ)^33333. The program verifies the final powers by integer arithmetic.

| Fixed s range | b | H | δ | False alarm at most | Miss below |
|---|---:|---:|---:|---:|---:|
| .970 to 1 | 3.07 | 32 | .000295 | 1/1024 | 1/200 |
| .975 to 1 | 3.09 | 1000 | .000510 | 1/1000000 | 1/10000 |
| .980 to 1 | 3.11 | 1000 | .000780 | 1/1000000 | 1/10000000 |

The power gain over unconditional pairing uses the changing conditional probability of an internal link, so it does not contradict BBC1's symmetric extension. These are sufficient operating ranges, not critical probabilities. The comparison to 682 changes both the controller policy and the error bounds.

## OPEN

Bound the best possible past-only scheduler between the BBC1 obstruction and these achievable rates. Price the communication delay, actual waiting visibility and source synthesis. No experimental Bell violation or priority verdict follows.
