# Collective parity checks and a shared stopping budget
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2553](../phase-2553-repeated-meters/LAW.md), [2532](../phase-2532-parity-compiler/LAW.md), [2552](../phase-2552-charge-eraser/LAW.md). Distinguish per-block expected savings from pooling peak resources.

## CP2554A · CONDITIONAL · Access
Keep RM2553 independent report and pulse faults. Require the 200000 group preselection processes to use independent inputs and noise, without adaptive changes across groups. Run the preselection schedule even when a quota has been filled, discarding excess events. Allow storage through the longest retry branch. Keep the final bonding meter unchanged.

## CP2554B · PROVED · Redundant masks
For each rail measure its five label bits and one additional XOR of all five. The physical mask consists of the six orbital columns of odd weight. For the bank measure eight adjacent parities and their XOR, the two endpoints. No extra branch observable is resolved: the added projector is a sum of simultaneous label projectors. All masks commute. Measure each bit to absolute margin two with cap eight, using fresh reports. On any timeout or odd total reported parity, redo the original block alone at margin three and cap twelve. Use the original margin-three procedure for the selected species parity.

With ideal couplings let f,c be failure (wrong or timeout) and mean calls at margin two, b,C the analogous margin-three values from RM2553B. Conditional on a joint eigenlabel, the first-pass errors are independent with common bounds. For k original bits, redo probability is at most (k+1)f and an undetected wrong word requires at least two first-pass failures. Thus the block error is bounded by
    choose(k+1,2) f² + (k+1)f k b.
The retry uses fresh reports without further ideal dephasing. Including all four rails, bank and final species check, the probability charge is D=96 f²+(1+120f+72f)b. Expected preselection calls and interaction counts per group are at most
    A=33c+(1+120f+72f)C,
    P=146c+(2+624f+144f)C.
Here the first-pass pulses per single round cost 4(26+6)+16+2. The absolute maxima are 612 calls and 2632 pulses, allowing both passes. The bounds hold across the mixture over true labels.

## CP2554C · PROVED · Physical cap
Put h=.0012²/4. RM2553D's chronological substitution bounds the change of the entire retry transcript, including resource use, in TV by Ph. Thus a count bounded by L with ideal mean ≤M has physical mean ≤M+LPh. In the uncapped experiment apply Hoeffding to the independent group totals. At average limits 75 calls and 325 pulses the union bound is the sum of exp(−400000(limit−M−LPh)²/L²) over the two resources. Stop before exceeding either global limit and declare failure. Coupling to the uncapped experiment costs at most this overflow probability. Such stopping cannot create a false rejection if incomplete runs never reject.

## CP2554D · NUMERICAL · Joint ledger
Physical means are at most 71.957 calls and 310.760 pulses per group. Cap preselection at 15000000 meter electrons and 65000000 density pulses across 100000 bundles, with overflow probability ≤.000059. Retain up to 264000 final meter electrons and 616000 postselection pulses separately. Use RM2553D with e=.004⁴+D+Ph, leaving the postselection allowance and test thresholds unchanged. The [certificate](experiments/control.txt) gives joint alternative failure ≤.015698 including overflow, angular radii .11 radians and both Bell tests. Familywise false rejection ≤.021003. The earlier isolated worst-case preselection ceilings were 69600000 and 292800000. The pooled policy trades a small abort probability for the lower ceilings. Its single-group longest path is larger.

## CP2554E · NO-GO · Isolated bank comparison
At ideal coupling the bank's eight adjacent XOR bits are independent fair signs by the two complementary preimages of each word. The redundant scheme costs ≤18.756 expected calls with whole-word failure ≤27 parts per billion, below the computed RM2553 single-bit error bound b. Any scheme reading only individual adjacent signs, with fresh independent reports and no external information, needs at least 8·3.119412=24.955296 expected calls for whole-word error ≤b. Indeed each marginal error is ≤b. Other bits and their report streams may be pregenerated as independent randomization for the isolated converse, even if the schedule interleaves them. This is a strict benefit of collective queries without pooling. It does not bound the cost of merely locating one usable edge or the cost under correlated faults.

## CP2554F · NUMERICAL · Replay
[Code](checks/control.py) checks parity masks, exact stopped probabilities, costs and concentration with positive degree-80 exponential sums. No device timing, energy or priority claim.
