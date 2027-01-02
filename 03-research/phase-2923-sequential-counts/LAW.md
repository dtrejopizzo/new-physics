# Three adaptive counts including arbitrary passive taps
## Record check
[Design](DESIGN.md), [screen](bibliography/), [one tap](../phase-2922-partial-port/LAW.md), [attaining tree](../phase-2920-adaptive-triple/LAW.md), [phase budget](../phase-2921-phase-budget/LAW.md). Reopen 2922-7. Use a different upper bound for each terminal path, not a common no-click plane.

## SC2923A · CONDITIONAL · Access
Keep the single pair and uniform loss of SF2918. Use at most three binary destructive occupation counts. Before each count the receiver can mix all surviving modes with fresh independent vacuum by an arbitrary number-preserving one-particle isometry chosen from earlier results. No occupied helpers, photon or particle replacement, nonlinear measurement, loss flag or residual measurement after the third count. Early stopping can be padded by vacuum counts. On a fixed path pull the three counted modes back through the unitaries, extending later operations by identity on already counted slots. They form an orthonormal triple in the enlarged space, so its leaf probability equals that of the corresponding simultaneous number pattern on the input. Different leaves need not use the same triple.

## SC2923B · PROVED · Background accompanying each leaf
Assume 0<η≤1 and write w=η²/2, β=(1−η)/η, k=1/(1+2β). In units of w the premeasurement state consists of twice the logical pair density, β times the one-particle identity on the four signal modes, and vacuum mass 2β². For a leaf starting in zero let E be the effect on the unattenuated logical pair, m=tr E and g=(tr EX,tr EY) in logical Pauli axes. Its scaled probability is m+g·θ plus parameter-independent nonnegative mass.

* For 010 and 001 let L be the squared length of the clicked orbital's projection into the four input modes. The singleton part adds exactly βL since the path orbitals are orthogonal. The pair event is bounded by occupation of that orbital. Every equatorial disk density has one-body matrix I/2, hence the scaled mass on the pair is bounded by L everywhere on the full unit disk.
* For 000 let L be four minus the sum of the three squared projection lengths. The singleton adds βL and vacuum adds 2β². The pair event is bounded by half the total number outside the measured triple, since both particles must be outside. Its scaled mass is bounded by L/2 on the disk by the same one-body identity.
* For 011 take L=1. Occupancy of either clicked orbital bounds the scaled pair mass by one. There is no noise mass.

In every case testing antipodal disk points gives ||g||≤min(m,L−m). This uses the transverse disk, not an assumption of a fixed one-body matrix for arbitrary changes of logical populations.

## SC2923C · PROVED · Noise bound
For r=||θ||<1 put K=k/(1−kr), A=1/(1−r). Divide by L when positive. Write z=m/L and u=||g||/L. A noisy leaf contributes to the Fisher trace in units w at most

    L u²/(z+β−ru) ≤ K m.

For z≤1/2 use u≤z and z/(z+β−rz)≤K. For z≥1/2 use u≤1−z: the numerator decreases and denominator increases from the midpoint. Zero-mass cases are read directly. The no-noise leaf 011 contributes at most K m+(A−K)/2: for m≤1/2 use the bound A m, and above that point its bound decreases by the same argument. In particular the excess is paid only once.

## SC2923D · PROVED · Entire tree
Let t be the first squared projection length. The four no-click pair masses at center sum to 2−t by probability conservation. For the first-click subtree grant the entire remaining output. Its informative part has mass tw, with a qubit as in PP2922C. By PB2921B its trace is bounded by tw/(1−r²). The other outcomes cannot increase this even if subsequent counts depend on the preceding result. Thus the per-emitted-pair trace divided by w is at most

    t/(1−r²)+(2−t)K+(A−K)/2.

At r=0 the maximum is at t=1, giving exactly η²(3+k)/4 after restoring units. The AT2920D tree attains this, so **neither auxiliary vacuum nor second-step feedback raises the center optimum**. At η=0 all records are independent of the input.

## SC2923E · PROVED · Full unknown angle
Use PB2921 with the same estimator, oracle emission flag and prior. In the lower submodel η=.5, k=1/3, r≤R=.12, K<1. Thus t=1 maximizes the displayed bound. In units η² the radial envelope is

    H(r)=1/[2(1−r²)]+1/[4(1−r)]+k/[4(1−kr)].

It exceeds α² for the prior multiplier α=.91, so both reference and target are covered. Its prior mean is bounded by H(0)+R²/[8(1−R²)]+(16R/35)[1/(1−R)+k²/(1−kR)]/4 by the first two radial moments. Substitute this into PB2921C. This uses the looser all-tree envelope rather than assuming PP2922 applies after a second branching decision.

## SC2923F · NUMERICAL · Check and decision
[Exact replay](checks/control.py) checks terminal envelopes on a grid and sums all eight paths of the attaining tree, then reproduces the full-phase bounds. [Output](experiments/control.txt) gives three-count minimax risk above .000201123571 and four-mode worst-case risk below .000200524337 for 100000 attempts. The guaranteed gap is below 0.3 percent of the lower bound. This is not a robustness claim about unmodeled errors.

## SC2923G · OPEN · What the comparison buys
Independent output loss before passive measurement is crucial. Missing particles are not identified by a flag. A matched same-count comparison would allow a fourth count to the rival, at which point the four-mode protocol is itself admissible. Test the resource interpretation and quantify any surviving gain at matched count or time budget. Source preparation remains conditional.
