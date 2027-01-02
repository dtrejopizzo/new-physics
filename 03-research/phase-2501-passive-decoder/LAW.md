# Decoding the ten-particle test with adaptive passive counting
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CT2500](../phase-2500-coherent-threshold/LAW.md). Replace its granted projector with individual mode measurements. The stricter survival and event thresholds below were selected analytically after counting leakage.

## PD2501A · CONDITIONAL · Access
Use CT2500 with η≥.95, z≥.975 for power, identical bath control, and the same phase null. For each species label the four C orbitals 1,2,X,Y and the two B orbitals 1,2. Use X as the bath control mark. Assume exact storage and arbitrary passive orbital rotations conditioned on earlier counts, with ideal destructive counting after the initial loss. Passive refers only to decoding. The controlled sea interaction remains an interaction. No ancillary electrons.

## PD2501B · PROVED · Erasing the placement
Reject from the accepted sample if any A orbital is occupied. On every rail and species mix B₁ with C₁ and B₂ with C₂ on balanced splitters, recording each output occupancy. Require on each rail exactly one species with one click in each of its two splitters and zero counts for the other. Require vacuum on all unused X,Y labels. The revealed species tuple does not resolve which rail carried the full C determinant. On each of CT2500C's four placements, every allowed string of eight splitter signs has amplitude modulus 2^−4. Its relative signs are known products of splitter signs and ordering parities, removable by feedforward. Indeed order the one-particle basis by splitter pairs first, then X, then Y. Each successful pair has one fermion and contributes its ordinary one-particle matrix entry. Reordering the input determinants multiplies each placement by a predetermined sign.

Mix the four remaining X modes by a four-point Fourier transform and require one electron in total there. For placement j and outcome k its amplitude is exp(2π i jk/4)/2 in zero-based indices. The last electron in Y therefore carries the placement vector up to known diagonal phases and a common normalization. Correct those phases and the estimated source phases on Y, apply a four-mode unitary diagonalizing CT2500B's projection, and count. Require one Y electron in total and record whether it lies in the complementary two outputs. This realizes the exact desired measurement on the selected subspace for every sign and Fourier branch. For example a four-mode unitary is implementable by at most six pair rotations and diagonal phases by eliminating its lower triangle column by column. Trial acceptance uses counts on all outputs, including failures. Before the bath, the four rails span 4(4+2·6)=64 signal modes. The decoder uses no modes outside these, but must retain Y coherently through the classical decisions.

## PD2501C · PROVED · Exact leakage
Write u=1−η and p=4η^10/81. Given a species, the local surviving options after the two splitter conditions are a full B, or a C with both base orbitals and any subset of X,Y. In units of wη², w=1/6, their diagonal weights for no extra, X only, Y only, both are respectively
    1+u², ηu, ηu, η².
The no-extra entry combines full B and truncated C incoherently. The conditions on total X,Y number commute with the respective rotations. Thus the net acceptance projection before decoding is diagonal on the input occupation basis. Both extras on one rail contribute 4η²(1+u²)³ in these units for the fourfold product, and separate extras contribute 12η²u²(1+u²)². Summing species gives
    p_acc = p R,    R=(1+u²)²(1+4u²).
Only mass p lies in the desired blocks. Truncated C strings have no coherence with full B or full C, since tracing any missing orbital kills a transition between disjoint determinants. Thus the ideal mass is incoherent with all leakage even after the controlled bath. The null complementary probability conditional on acceptance is at least .066/R by CT2500B, regardless of the null's choice on leakage.

## PD2501D · PROVED · Alternative probability
The diagonal contribution to the accepted complementary probability is 1/2 since every diagonal entry of Id−P is 1/2. The only possible off-diagonal contributions exchange a full C and full B between two rails. Indeed truncated labels are fixed, and the accepted sector has just one X and one Y. Separate extras cannot support any exchange. For a given exchange the other two rails can each carry B or truncated C without extras. These spectators are unmarked, have fixed identical occupations on both sides, and do not change the exchange phase or the bath operation. In the ordering of B, replacing a spectator B by its two C base orbitals changes only a common sign and a common splitter amplitude phase. This follows also by ordering each local determinant by its base slots then extras, since all local counts for these strings are even. The original signs can be fixed in this convention before preparing the source. The decoder on the remaining placements therefore gives the same matrix elements as in B. Each off-diagonal contribution before normalization is multiplied by (1+u²)² relative to the clean sector. Consequently for the alternative, including the bath preparation error,
    q_acc = 1/2 + (q_clean−1/2)/(1+4u²).
Here q_clean is CT2500C's species-averaged conditional probability with the same calibration. In particular q_acc≤.033 on good calibration, while the null gives q_acc≥.065. These are sufficient bounds at .95 survival. The calculation does not assume a classical distribution over coherent placements.

## PD2501E · PROVED · Budget
Keep CT2500D's 20000 bypass attempts and estimator. Its calibration failure including both shortages is bounded as there using the weaker .9 floor. Use 80000 signal trials, the first 2100 accepted records and reject the null for fewer than 98 complementary counts provided all samples suffice. Return no rejection on any shortage. The signal count mean is at least μ=80000·4·.95^10/81. By CT2500E's exponential argument the false rejection bound is
    exp(.3·98−2100·.065(1−exp(−.3))).
The miss bound is the calibration failure plus
    exp(−(μ−2100)²/(2μ)) + exp(−.3·98+2100·.033(exp(.3)−1)).
The [certificate](checks/control.py) bounds each below .05. These are model guarantees for independent fresh bundles, without an assumed value of the unknown phase difference.

## PD2501F · NO-GO · Exact postselection by this decoder
For any 0<η<1 two different rails with one surviving extra each pass with positive probability. Thus treating acceptance as the exact CT2500 block projection would be false. This does not preclude another decoder at lower survival. The present result needs adaptive storage and addresses neither fixed-basis saturation of Fisher information nor control bandwidth or feasibility of the bath pulses.

## PD2501G · NUMERICAL · Checks
[Exact output](experiments/control.txt) checks all local label combinations, the leakage polynomial and tail inequalities. It does not independently verify experimental implementation or priority.
