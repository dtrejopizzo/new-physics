# CLOSED · Audit the signal prefix, not an idle surrogate

## Record check

[850](../phase-850-audited-collective-gap/FINAL-MEMO.md) ACG3 breaks pilot transfer by distinguishing idle inputs. [848](../phase-848-collective-disk-limit/FINAL-MEMO.md) CDL2 permits deferred spin readout. Here the random cut changes the experiment only after the phase being tested. [Search limits](bibliography/), [checks](checks/prefix.py), [receipt](experiments/prefix.txt). Priority open.

## DSA1 · PROVED · Removing the signal translation

Keep the PPN1 classical noise model of [849](../phase-849-pointer-phase-noise/FINAL-MEMO.md) on actual signal batches. Before a cut, phase increments may be correlated arbitrarily across gaps, but are exogenous to the spin and pointer states and independent of the private audit schedule. The law of the full path is common across the two axis orders, iid across batches. No assumption about an idle apparatus is needed. Use a private uniform random permutation of 960 audit labels and 11540 data labels, evenly balanced within each type by axis order. For audit labels choose i uniformly from 2 through 8 independently. Keep the schedule isolated from all controls until each intervention. Every batch starts with the same b=5 pointer and unknown signal inputs. Defer spin readout on both branches. All eight slots are charged even if the audit ends early.

At the audit cut, immediately after gap i−1 but before interaction i, measure all stored spins in the control basis, and subtract their eigenvalue sum from the pointer position by a cyclic shift. Conditional on the classical path, expand in the control basis. For any history of eigenvalues, each shift translates the initial coordinate j by the running sum. Every kick contributes the phase exp(iδ(j+running sum)). After subtracting the net shift, dependence on the history is a global phase only. No wrap occurs. Thus the corrected pointer state has amplitudes ψ_j exp(i j φ_i), including for mixed inputs by linearity. The spin outcome probabilities are unchanged by the phase path. One may instead apply the inverse sequence of controlled shifts without reading the spins, and discard the spins, since the residual history phases factor from the pointer. On data batches read the perpendicular basis and K exactly as in ACG2. The added storage must preserve that coherence.

## DSA2 · PROVED · A fixed binary test of the phase

Use site indices j=0,…,10 for the occupied initial support after recentering. The probabilities are a_j/D with a_j=binomial(10,j)² and D=binomial(20,10)=184756. Remove weight 252 from site five. The remaining integers are sums of adjacent edge weights w_(j−1)+w_j, with missing weights zero and

    w = (1,99,1926,12474,31626,31626,12474,1926,99,1).

Define the negative-event effect on this support by summing w_j times the projector outer product (unnormalized) of the vector

    (|j>/sqrt(a_j) − |j+1>/sqrt(a_(j+1)))/sqrt(2).

Take zero elsewhere. It is positive and at most identity because adding the corresponding plus outer products gives the diagonal of retained weight fractions. Equivalently flip the sign in each vector to form the positive-event component and assign all leftover probability to positive. A single ready qubit suffices: stack square roots of the two effects as a column isometry, complete to a unitary and measure the qubit. A duration-four integrated logarithm gate costs peak ≤π/2 and derivative ≤π²/8 in the abstract control units of 842. The recentering shift can use the same bounds separately, conditioned on the classical sum.

On the actual corrected pointer, the negative probability is exactly

    h (1−cos φ_i)/2,     h=1−252/184756.

Indeed each edge contributes w_j(1−cos φ_i)/D. The offset between site labels and physical coordinates contributes only a common phase. The test has no dark counts in the ideal zero-kick model.

## DSA3 · PROVED · Certification with every input from the unknown source

Conditional on a fixed hidden schedule of audit positions among batches and axis orders, but averaging the independent cut indices, the 960 signs are iid with negative probability p=h·8(1−λ)/14. This uses the same pre-cut instrument and the actual path law. Data batches are independent of those signs for each such schedule. Pass with zero or one negative sign. Put

    p*=19/3840,    l=1−14p*/(8h),    L=(1+l)/2.

Then l>0.9913. As in ACG1 the probability of passing at λ<l is below 0.05 by the exact binomial tail. At λ≥0.9995 the pass probability exceeds 0.96. The schedule does not alter the data risk since order counts are fixed. For every λ≥l the expected risk conditional on passing is bounded by the ACG2 calculation with this revised l and L. In detail, set c=10/11, d=(1+3c/4)/2 and f=100000/92320. For radius r the bound on 100000 times mean squared error is

    f [3/2 + 50/152 + (1+d/2)/(c²L²)]
      + r² { f [(7d/c²−8l²)/L²−1]/2 + 100000(1−L)²/(4L²) }.

The bracket multiplying r² is negative and the constant below 3.86. This beats the calibrated individual worst-risk lower constant 3.94 at the same total count. The comparison concerns minimax risk over the three-bin disk. The 7680 audit slots yield no estimates and are fully charged. At an out-of-class λ a rare pass can still yield bad data. No uniform conditional risk claim across rejected laws follows.

## DSA4 · NO-GO · What identical prefixes cannot test

The ACG3 idle-versus-active switch has no opportunity before the sampled gap when the private choice remains isolated. However a fault applied only at terminal perpendicular readout is invisible. With no kicks, replace every reported perpendicular spin value by its negative. Audits still pass surely. In each order the unprojected primary mean is unchanged and the secondary mean is negated and divided by L. Averaging orders gives vector mean (1−1/L)(x,y)/2. The batch vector norm is below four by the ACG3 coordinate bound with the revised L. Independence and projection contraction give expected distance from a unit input at least 1−4/sqrt(11540)>0.96. Jensen gives risk above 0.92. This differs from phase noise inside the prefix and violates the trusted-readout premise.

## Resource boundary and next dependency

The 27-level pointer now requires up to eight coherent three-level electronic storage slots (24 modes in a fixed one-electron-per-triple encoding), plus a binary audit ancilla and protected schedule. At minimum it must be possible to hold the first seven spins unmeasured until the last possible cut. No charge for additional incident electrons is hidden, but storing the spins is a genuine change from immediate counting. Verify the terminal readout or replace the hold by a lower-memory causal witness. Independent physical isolation, calibration and priority remain open.
