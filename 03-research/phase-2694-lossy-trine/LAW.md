# Readout loss and reference cost
## Record check
[Sources](bibliography/), [QB2693A–G](../phase-2693-quadratic-boundary/LAW.md). Reopen with noisy bits and a finite reference. All derivations have priority pending.

## LT2694A · CONDITIONAL · Contract
Use QB2693's normalized linear decision score and bounded-window implementation. Each fresh target is an independent uniform disk draw of radius b=0.1. A fixed unknown rotation R acts on input coordinates including trusted pilots. Assume selectable inverse planar rotation through the triple input column phases, uniformly within QB2693E error ε=.000521, fixed for each setting. After all gates independently retain each occupied output with probability η, no dark counts. Two final bits, no recycling. Award zero on pilot slots and average over every slot. Grant quadratic controls the true R and all slots for targets.

## LT2694B · PROVED · Quadratic contraction
Before loss the four word slopes in order 00,10,01,11 equal (s,−s,−s,s) by constant marginals. Thinning maps this vector to η² times itself by direct multiplication. Thus every decision rule's score scales by η² including randomized decoding. QB2693B gives sharp full-line ceiling η²√3/2. Conditioning on earlier data leaves each fresh prior unchanged, so adaptation cannot help. This argument needs independent final losses.

## LT2694C · PROVED · Trine contraction
The ideal words 10,00,01 implement the three directions n_j. Loss replaces the action by the 00 direction with probability 1−η independently (including when already 00). Assign 11 to 00. Thus for vector output Y=n_j and residual rotation U,
E Y=(1−η)n_00+ηUv/2
by the trine second moment. The normalized score is η cos(angle U). Actual vector mean error is at most ε by trace duality in every direction. Actual score error is at most 3ε/2 by QB2693E after stochastic processing. Even without pilots at known orientation the ideal separation holds for every 0<η≤1.

## LT2694D · PROVED · Finite pilots
At zero feedback use m/2 independent pilots at each ±b e₁. Average 2 sign Y over m to obtain z. Its expectation differs from ηb R e₁ by at most 2ε and total variance is at most 4/m by independence and unit length. Use the inverse direction of z for feedback (arbitrary at zero). For a=ηb>0 and u=R e₁, triangle and reverse triangle give |z/|z|−u|≤2|z−au|/a, also valid with the zero convention. Hence expected residual cosine is at least
1−2(4/m+4ε²)/a².
This bounds expected performance uniformly in R, not a confidence guarantee on every run.

## LT2694E · PROVED · Budget
At η=.8, m=20000, N=100000 the normalized per-slot score is at least
(1−m/N)[η(1−2(4/m+4ε²)/(ηb)²)−3ε/2] > .599
versus < .555 even for the oracle quadratic arm. These are expected rewards, not success frequencies. This prices pilot copies but assumes a stable phase reference, known loss model and trusted preparation. It does not certify device feasibility or separate all classical models.

## LT2694F · NO-GO · Missing reference
Without any reference, averaging the unknown common rotation uniformly makes the conditional mean of each target given all records zero by joint rotation symmetry of the independent priors (change variables to Rv in every slot). Thus worst-orientation expected reward cannot exceed zero even with collective readout. A constant action attains zero. The same obstruction holds with independently uniform unobserved rotations on fresh targets despite earlier pilots. This concerns absolute directions only.

## LT2694G · NUMERICAL · Controls
[Exact arithmetic](checks/control.py), [output](experiments/control.txt). No sampling or hardware measurements.
