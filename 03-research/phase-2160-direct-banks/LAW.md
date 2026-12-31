# Direct calibration of a finite generating set
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PG2159](../phase-2159-paid-gain/LAW.md), [PL2158](../phase-2158-positive-loops/LAW.md), [CT2157](../phase-2157-complementary-turns/LAW.md). No external priority claim.

## DB2160A · CONDITIONAL · Physical alphabet
Use two positive quarter turns around x and y per orbital register for all four frame commands. Use four independently calibrated register-axis combinations over one stable epoch, or two shared commands over two epochs if the same controls act identically on both registers. The first schedule avoids any inter-register transfer assumption. Each command's fractional error is an unknown baseline b in [−.04,.04] minus an additive programmed trim plus a perturbation ≤10⁻⁵ per slot. The trim response is assumed linear and stable. Allow arbitrary fixed exogenous perturbations. Retain PG2159 independent trials conditional on pilots and paths, known .98 capture, the same reference with all 40000 signals, and the downstream fault model. This trades the earlier command mismatch assumption for longer stability and tighter coherence requirements.

## DB2160B · PROVED · Interval contraction
For each bank start at center c=0 and radius a=.04. Use successive repetition counts

    36, 48, 64, 88, 116, 156, 208, 276, 368.

At each stage prepare a known perpendicular Bloch state and measure the transverse component along its positive tangent after k copies of the actual command trimmed by c. Since 4 divides k, the expectation is C sin(kπ(b−c+u)/2), C≥.90, where u is the average slot perturbation. This assumes unbiased readout apart from contrast and counts losses as zero. Use n independent readings in [−1,1]. Move c by a/4 in the direction of their sum (fixed tie rule), and replace a by 3a/4.

If |b−c|≤a/2 either choice works. Otherwise a correct sign suffices. At every stage .72≤ka/2≤.75. The absolute angle divided by π lies between .36−.00184 and .75+.00184 in the latter case. In particular the signed mean exceeds .63 since sin(.75184π)≥sin(.752π)≥(1−.002π−(.002π)²/2)/√2, by angle addition and elementary sine and cosine bounds. The lower endpoint gives a larger sine by reflection. The final good radius is g=.04(3/4)^9. This resolves, for example, the old alias ±1/48 to disjoint final intervals on success. It is a probabilistic resolution within the given interval.

## DB2160C · PROVED · Adaptive failure
For signed readings Y of mean ≥m=.63, convexity on [−1,1] gives E exp(−sY)≤cosh s−m sinh s for s positive. Choose tanh s=m to obtain √(1−m²). Conditioning on all earlier successful stages and applying the exponential bound to the sum gives total failure probability ≤β=36(1−m²)^(n/2) by the union bound on first failures. No independence across adaptive stages is needed.

## DB2160D · PROVED · Compile actual commands
Use the cube uniformly for each independent private input frame. The inverse correction including flag and common final rotation is also marginally uniform by independent uniform final rotation. Each maps to a positive word by breadth-first expansion of the ordered Cartesian basis, applying x or y quarter turns to each column. The layer sizes and shortest lengths can be checked by [enumeration](checks/control.py), which retains first discovery and reaches all 24 signed permutations of determinant one by depth five. The mean length is K=37/12. No independence between the four lengths is required.

For each generator use PL2158B with m=4. Implement each auxiliary half turn by two positive quarter turns on its own axis. Under frozen errors the pair is exactly a half turn with that same fractional error. The entire loop plus target costs at most 13 quarter turns. The operator bound D₄ of PL2158C applies with g above. Slot perturbations increase it by at most 6.5π times 10⁻⁵ by telescoping. Condition on nominal choices and flags, average the independent loop coins and telescope through the word. All intermediate maps preserve the radius bound as in CT2157C. Averaging lengths gives double-survivor variation

    D=2 R K (D₄ + 6.5π × 10⁻⁵).

This uses fixed padded slots so a branch never changes later command timing.

## DB2160E · PROVED · Paid comparison
Use PG2159E with M=40000−36n, the above β,D and the unchanged a (upper signal slope in that formula), c (estimator center there), w=.018, z=.009. Each successful calibration bounds all subsequent frame errors, and the projection loss on failure is still ≤4R². Thus the bound is unconditional on pilot success. No uncalibrated bank enters these frames. Downstream gates and reference state preparation remain separately assumed.

## DB2160F · CONDITIONAL · Timing cost
At n=64 charge 2304 pilot electrons and 37696 signal electrons plus at most 37696 spectators, total 77696. Pilots require 348160 command slots. Each signal pair reserves 4×65+10=270 unitary slots including padding and downstream gates. With one ns slots the first electron may wait 90 ns including the second input frame, and both may spend 180 ns in joint processing including 130 correction slots and ten downstream gates. This permits w=.018 at .0002 per ns and z=.009 at .00005 per ns. The longest pilot at 380 ns including overhead has contrast at least .98(1−.0002×380)>.90 under exponential dephasing about its commanded axis and ideal analysis apart from efficiency. Reserve 380 ns per pilot or data pair including preparation and reset, with empty idle time outside storage. This requires baseline stability over approximately 8 ms for the one-epoch schedule plus any interstage computation delays. Use quarter-turn pulses with headroom for at least .081 fractional change since both baseline and trim have magnitude ≤.04. No device certification is implied.

## DB2160G · NUMERICAL · Decision
[Exact checks](checks/control.py), [output](experiments/control.txt). Columns after group checks are readings per stage, density pulse tolerance in mrad, signals, pilot slots, failure upper bound in parts per trillion and floored risk savings ppm. For n=64 and 20 mrad, savings are at least 2.8386 percent. At 10 mrad the bound is 4.1240 percent. The 20 mrad floor rounds to 2.84 percent. These results use more stringent storage rates than PG2159 and a different baseline class.

## DB2160H · OPEN · Remaining exposure
The schedule resolves the single-length ambiguity but assumes transfer across time. A baseline shift confined to data after the last reference leaves every pilot distribution unchanged. Next derive an interleaved test against such drift, counting its switching and calibration burden. Hardware, priority and global gates remain open.
