# CLOSED · Passive phase fusion before setting choice

## Record check

[612-1](../phase-612-paired-phase-witness/FINAL-MEMO.md) reopens under within-party memory. [539](../phase-539-delayed-assignment/FINAL-MEMO.md) uses an upstream commitment for another experiment. [Search limits](bibliography/README.md). Quota, taper, sign convention and tolerances were selected after design. [Exact checks](checks/fusion.py) and [receipt](experiments/fusion.txt) test constants only. No claim of priority for parity filtering, GHZ fusion or delayed settings.

## HPF1 · PROVED · Destructive herald and surviving coherence

Use [611](../phase-611-coherent-mask-witness/FINAL-MEMO.md) twice on independent physical channels. Both triples have been prepared on success. Reference P has phase γ and signal S has phase γ+θ+δ. At each of the three parties route P0,S0 to the herald and P1,S1 to storage. Rotate the herald pair to the plus/minus basis and count both outputs. Accept exactly one count at each party. Record the product of the three herald signs. All flags and acceptance must be committed before fresh analysis settings. No nondestructive occupation test is needed. Coherent storage until the flags arrive is needed.

In the source expansion label a term by the common P digit and common S digit. The terms 01 and 10 have one herald electron per party. Their stored rails are S1 and P1 respectively. Designate P1 as logical zero. The relative amplitude of 01 to 10 is exp(i(θ+δ)) before the herald projections. Their projection factors have equal modulus and ratio the product of herald signs up to a fixed ordering sign. To see this, reorder by party then put the herald creation before the stored creation in each pair. In the P-before-S convention 10 requires three extra swaps relative to 01. Subsequent grouping by herald versus storage is identical for both terms. Multiply the final triple score by the negative herald product. This implements the known phase correction without feedback to the stored modes.

With equal independent vacuum transmission η on all twelve modes, ideal acceptance probability h and sign-corrected unnormalized CMW2 complex score B are

    h = η³/2 + [2η(1−η)]³/4,       B = a exp(i(θ+δ)),    a=η⁶/2.

Indeed 11 has no herald electrons and 00 has two per party, giving a false herald exactly when one per party survives. Its stored vacuum scores zero. Off-diagonals between different input herald numbers vanish because the attenuated herald effects preserve number. The 01,10 cross term drops out of acceptance by orthogonal stored inputs and trace preservation. In the signed product all six particles from that sector must survive. Equivalently the signed joint score is the product of six occupation differences, each on disjoint modes, so uniform attenuation multiplies its mean by η⁶. This derivation assumes no dark counts.

## HPF2 · PROVED · Conditional nulls under memory

Take the first n=19000 accepted pairs among at most 50000 attempts, reporting inconclusive on quota failure. After each acceptance independently draw one fair X or Y choice per party, and record U=2 i^k times the corrected product of stored count differences, k the number of Y settings. A missing stored count scores zero. Arbitrary preprocessing and communication before the draw, including both copies' local histories, can enter the shared variable. Conditional on all previous records and herald data, no party may use a remote current setting and the three responses must factor given setting-independent shared randomness under the classical null. Then |E U|≤1/√2 by CMW2. There is only one fresh axis per party. The PPW4 simulator cannot choose its herald sign in response to that axis.

For a convex Gaussian joint preparation even across copies, passive processing, independent Gaussian loss and ideal number heralds preserve the convex Gaussian hull on conditioning by the Pfaffian reduction of CMW2. This requires source-success selection itself to leave a convex Gaussian mixture under the null. Assume Gaussian storage until readout, and trusted local signed observables within operator norm 0.001 of the nominal ones, with norm ≤1. Then |E U|≤1/2+9/2000 by CMW2 and telescoping three local terms per axis product. Thus 17/24 dominates both nulls. A classical response with memory need not be a Gaussian instrument. These are separate tests using the same threshold.

## HPF3 · CONDITIONAL · Power and estimation including failures

Use DTR1 and ICD4 with dispersion magnitude 1/4, guard g=4096 and one-period tapers, separately for each six-mode channel. The [608](../phase-608-dispersive-train/FINAL-MEMO.md) squared tail bound gives ε≤1/8192. Common polar capture precedes routing. Each rotated occupation costs at most 4ε in operator norm by CAR. Herald acceptance uses three squared differences, hence costs ≤24ε by the DTR3 projection identity. Each signed score term costs ≤48ε by telescoping six differences, thus the complex unnormalized score costs ≤72ε. Vacuum loss can be commuted through the rotations or treated by contractivity. Assume ideal storage apart from the total uniform η=0.95, with final analyzer errors as in HPF2. This is a bounded-window envelope model with the ICD4 RMS bound and an extra 8194 periods around each six-site string. No physical buffer or pulse generator is certified here.

Assume the conditional probability of both preparations succeeding is at least 0.99² per pair, failures flagged before routing, with fresh product inputs on success conditional on hidden parameters. Allow arbitrary common γ and |δ|≤0.01 on every pair. Put l=h−24ε, u=h+24ε. Each attempt succeeds and heralds with probability at least p=0.99² l. The quota failure probability is ≤exp(−100000(p−0.38)²) by conditional Hoeffding for binary indicators (extend attempts after quota if necessary).

Conditional on acceptance but averaging over the current sign pattern, the score mean lies within

    b=(a/100+72ε)/l + 9/2000

of R exp(iθ) for some R≥a/u. Indeed divide the perturbed unnormalized score by the actual herald probability before analyzer error, and use |exp(iδ)−1|≤0.01. This disk-with-variable-center bound survives mixing hidden parameters and waiting times. For concentration take the filtration through the preceding accepted shot, averaging the next sign. Extend unfinished records after the attempt cap with fictitious ideal accepted trials under the alternative and zero scores under either null. The same conditional bounds hold for the extension. Decisions use only actually completed records, avoiding conditioning on future quota attainment.

For the centered projection of U in a fixed direction the conditional variance is ≤2 by the even/odd axis split and the absolute bound is 4. As in [PPW2](../phase-612-paired-phase-witness/FINAL-MEMO.md), sixteen directions give probability at most

    16 exp(−n t²/[2(2+4t/3)]),    e=13/250,    t=49e/50

for a complex error exceeding e relative to the average predictable mean. Reject both nulls if the modulus of the sample mean exceeds 17/24+e. The score tail and quota failure are each below 1/2000. The receipt verifies a/u−b−e>17/24+e and (b+e)/(a/u)<sin(0.11) using a lower Taylor bound. Thus with probability above 0.999 the alternative completes, rejects and estimates θ by the sample argument within 0.11 radian. False rejection under either null is below 0.0005. The limit counts 100000 three-electron preparations including pilots and erasures.

## OPEN

Within-party memory is allowed. Current interparty communication, late herald deletion and unbounded differential drift remain fatal. Independent qualification of the attenuation, buffer lifetime, gate errors and reference transfer is outside this budget. Price storage and compare equal-resource controls before inferring a device advantage.
