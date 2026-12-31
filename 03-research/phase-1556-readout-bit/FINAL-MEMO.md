# CLOSED · One bit after measurement
## Record check
[Screen](bibliography/). DERIVED. Reopen [1555](../phase-1555-destructive-reference/FINAL-MEMO.md) by forbidding all individual click feedback. The pilot-free midpoint, schedule, bit and thresholds below were finalized after design. Results assume exactly its iid chiral port, matched timing, no dark counts and fixed unknown box, including common admission on two reference clicks. No feedback of positions even to the decoder. Total count still gates injection.

## RB1556A · PROVED · Coarse record
Use the [1553 disk](../phase-1553-bath-pattern/FINAL-MEMO.md) with complementary words A=12,B=34 and coherence z/4, |z|≤1. On doubles reveal only whether one click lies in each half A,B. Store this bit until after signal measurement. The split probability per attempt is 4(η/2)²(1−η/2)²>.244 by monotonicity for .9≤η≤1. Conditional on split, unclicked sites are uniform over four split pairs. Each independently contains a bath electron with probability p=1/(2−η)≥10/11 by 1555 A.

Fix logical pairs 13 and 24 throughout. Use [1554 B](../phase-1554-heralded-port/FINAL-MEMO.md) with its independent swap and sign rule, first 50000 attempts for real and remaining 50000 for imaginary. All settings are independent of the extra bit. Analyze only split records. The diagonal mixture leaves the mean score t²v z_j/2 unchanged because only the complementary coherence contributes and the port multiplies it by t². Here v lies in [.9702,1]. Unlike adaptive pairing, words 14 and 23 can leak through the imperfect flip even when they are the dominant bath word.

## RB1556B · PROVED · Uniform second moment
For j occupied unclicked sites average the AB output probability plus .01 times the 14 and 23 output probabilities over split pairs and uniform j-subsets. This bounds the score second moment by the flip calculation of 1554 B. For input word D and bath subset W, diagonal output bits have independent means t times membership in D plus b times membership in W by separate rail scattering. The off-diagonal AB term contributes zero to word probabilities. Weight each D in AB by 1/4 and each other word by 1/8. Increase every selected probability or complement by .001 per membership at nominal (.100,.890) to get upper bounds M_j. With q=10/11 the mixture is bounded by

    S=M₂+2q(1−q)(M₁−M₂)₊+(1−q)²(M₀−M₂)₊.

Indeed both nonleading binomial weights decrease on [q,1].

## RB1556C · PROVED · Global risk
Keep first 11500 split records in each half. Return zero on either shortage. Hoeffding and union bound give probability ≤2 exp(−2·50000·.014²)<2·10⁻⁸. Conditional on split indicators the retained scores are independent with the split law. Let l=.099²·.9702, h=.101² and m=(l+h)/2. Twice each sample mean divided by m estimates its coordinate. Project onto the closed disk, which cannot increase distance to the truth. Squared bias before projection is at most ((h−l)/(2m))² since each gain is in [l,h] and the disk radius is one. Summing variances and shortage gives

    R ≤ 16S/(23000m²)+((h−l)/(2m))²+2·10⁻⁸.

No pilot is needed given the specified fabrication and visibility bounds. The smaller experiment is unchanged from 1555 B, hence its worst risk even with collective decoding is at least L there. Erasing the bit restores exactly that smaller experiment. Thus one extra binary symbol suffices and zero cannot achieve this risk under this nested comparison. This does not establish an entropy cost, a separation from randomized compression at lower average rate or a need for quantum memory in the reference.

## RB1556D · NUMERICAL · Certificate
[Exact enumeration](experiments/local.txt) yields S≤.017720, R≤.128153, L≥.193728 and relative reduction ≥.338492 before rounding the risks. The large gap needs neither input permutation nor receiver routing. It uses selection at analysis and common admission. Next compare unconditional injection against an oracle using all charge classes. Thermal transport, delay cost, priority and the four gates remain OPEN.
