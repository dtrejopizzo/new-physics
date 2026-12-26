# Reversing phase noise on the same electron pulse

## Record check

13 December 2026. [Specification](../03-research/phase-039-training-cost/DESIGN.md#crossed-pulse-with-reversed-random-phases), [search](../03-research/phase-039-training-cost/bibliography/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) 039-485–486. [GOI](CYCLES.md) allowed arbitrary binary inputs. Here the inputs are the [GNZ crossed pulse](SHIFT-GAMES.md) with literal shifts (.008,.065,2,.25). This is a shared test of the phase reference in the two measurement tasks. It does not alter the separate calibration minimum or the Paper 02 optimum.

## GOJ1 · NUMERICAL · The same noise data permit different answers

Choose a uniform axis and fair sign. Use aligned coordinates from GNZ, zero-based paths 0 through 7. Explicitly, if U is the rounded column array in physical units and H the exact bright Gram, use columns $U(U^\dagger U)^{-1/2}\sqrt H$. Mix paths 0 and 2 by the fixed unitary
$$
 B_{02}=\frac15\begin{pmatrix}3&4i\\4i&3\end{pmatrix}
$$
and leave all others alone. Before disclosure apply identity with probability 3/4 or $D_s=\mathrm{diag}((si)^j)_{j=0}^7$ with probability 1/4. Discard the coin. Orientation s is fixed for the run and known to the reader. Use one electron, retaining the loss flag. The environment Gram entries are $(3+(si)^{j-k})/4$. Both orientations have the same path populations, all pair visibilities and identical sets of attainable classical path tests by conjugation of the tags. Yet the 01,12,20 product is $(3-si)^2/32$.

An early reader knows which pair before reporting, a common reader knows neither pair nor axis until after reporting. Each learns the axis before guessing its sign. Optimize only the final POVMs, independently in each cell. The column E averages the two equal-prior pair games. All entries are unconditional probabilities.

| s | Early E | Common C | E minus C |
|---|---|---|---|
| + | .621077890–.621085925 | .603467154–.603475285 | .017602606–.017618770 |
| − | .620828518–.620836552 | .601973802–.601981933 | .018846586–.018862750 |

Both absolute scores favor plus. The value of learning the pair early favors minus. The latter comparison would be missed by observing only one reporting schedule.

### Certificate and selection

Run `python3 -I -S -B 02-foundations/phase-mask.py` from the root. The [integer check](phase-mask.py) reuses the [integral enclosure](shift-games.py) and [input data](shift-games.json). The [certificate](phase-mask.json) is ordered by plus then minus, then energy–delay, momentum–position, common. Each has one dual price then all effects in GNZ order and scale. For each GNZ bright reward R the corresponding reward is
$$
 (3BRB^\dagger+D_sBRB^\dagger D_s^\dagger)/4.
$$
In realification the integer columns V and W carry factors $5\cdot10^{14}$ from the mixer and data. Thus the reward denominator for n axes is $2n\cdot100\cdot10^{28}$. Multiplication by i exchanges real and imaginary rows with the first negated. Each trace is halved to undo doubling. Check strict positivity of all adjusted effects, completeness residual and price differences by exact leading minors, as in [GNZ](SHIFT-GAMES.md#rational-prices-and-alignment). The reader assigns leftover probability to the first answer. Blank guesses follow GNZ. Pulling every effect back through the mixture retains the $4\cdot10^{-6}$ input allowance. [Receipt](phase-mask.txt) endpoints use $10^{-9}$ units.

Selection after inspection. A deterministic NumPy log determinant pilot used the GNZ rewards, barrier weights $10^{-k}$ for k from 0 to 9 and up to 60 Newton iterations per weight, normalizing inverse slacks by their sum via inverse square root on both sides. A local variable shadowing the mask prevented the first pilot run. With mask probability 1/3 the 01 and 12 mixers gave only small contrasts of gains, and 02 gave an early contrast near .0002195, insufficient after allowances. For 02, probability 2/5 reduced that early contrast further. Probability 1/4 passed all three tests. Only that choice is certified. There is no claim of optimizing the mixer or coin.

## GOJ2 · PROVED · When the contrast must vanish

For this mask, path reversal $j\mapsto -j\bmod 8$ conjugates the two channels into one another. Apply that permutation after B and undo it before the reader in the opposite orientation. Every conditional law then agrees, even on arbitrary signals. Consequently any encoder and reader classes closed under these permutations give identical optimal scores.

More generally, for **any** conjugate pair of Schur matrices the full-aperture GNZ region of simultaneously attainable early and common scores is identical if all isometric encoders and POVMs of the given sizes are allowed. In the energy representation remove the common phase of K by multiplication with its inverse phase. Complex conjugation J in this gauge fixes the energy and momentum shifts and exchanges each delay and position sign pair. Blank masses respect the same permutation. For encoder A let L be coordinate conjugation on paths. The new encoder $LAJ$ is a linear isometry. Its output on each relabelled input is the conjugate of the original output. Entrywise conjugate noise and conjugated effects preserve every probability after the sign relabelling, which is allowed for both schedules. This operation on designs is involutive. No antiunitary device is required. This argument needs closure under the indicated encoder transformation, which may fail for constrained drives. The permutation control above avoids even that assumption for these particular masks.

## GOJ3 · CONDITIONAL · A falsifiable comparison

Assume the [finite gate and interface of GOG4](SPLIT.md), the stated aligned sorter, the four certified readers and independent launches. Include the masks, phase and reader errors in a validated .0001 total variation budget per incident law, additional to the .00001024 gate allowance. Each score moves by at most .00011024 in either direction. The plus early and common advantages remain above .000019 and .00126 respectively. The reversed contrast $(E_- - C_-)-(E_+ - C_+)$ remains above .00078. These are predictions for the prescribed strategies. No calibrated optimum on a physical device is assumed.

For the last test use 400 million independent launches per cell, retaining every blank. Each of four sample means is within .00019 except with joint probability at most $8\exp(-2\cdot400000000\cdot.00019^2)<.001$ by Hoeffding and a union bound. Thus a nonpositive observed contrast challenges the specified model and calibration together. This count does not resolve the smallest early contrast alone. The reversal control should give zero ideal contrast under matched wiring. Calibration, drift checks and controls cost extra. No hardware feasibility or experiment is claimed.

**OPEN.** Is there an orientation-independent difference between freely optimized readers and encoders for environments with identical classical path decisions that are not related by one global conjugation or a permutation?
