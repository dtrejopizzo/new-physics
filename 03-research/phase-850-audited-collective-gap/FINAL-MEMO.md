# CLOSED · Testing a sufficient collective risk regime

## Record check

[849](../phase-849-pointer-phase-noise/FINAL-MEMO.md) PPN3 rules out the previous narrow-envelope test at its allocation. Here both the estimand's sufficient tolerance and the number of independent tests change. Use [848](../phase-848-collective-disk-limit/FINAL-MEMO.md) for the meter and [847](../phase-847-disk-information-ceiling/FINAL-MEMO.md) for the individual comparator. [Search limits](bibliography/), [rational checks](checks/audit.py), [receipt](experiments/audit.txt). The design was selected analytically before any data. No actual pilot result is asserted.

## ACG1 · PROVED · Independent test of a previously unknown harmonic

Keep the PPN1 physical class: iid batches of classical phase paths independent of input, meter state and experiment type, arbitrary correlations between gaps within a batch. The gates, reads and initialized meter states are trusted. No numerical lower bound on λ is assumed. Fix N=100000, n=8, b=5 (27 pointer positions), 12500 independent batches. In each of 960 pilot batches use the PPN2 adjacent-position fringe with all eight electrons in known zero control eigenstates. Probe a uniformly chosen position among 2 through 8, before that coupling, and charge the entire batch. Draws are independent. The first position is omitted because its phase is known zero.

Negative fringe signs are iid Bernoulli with p=n(1−λ)/(2(n−1)). Issue the risk certificate iff at most one negative occurs. Put p*=19/3840 and l=1−2(n−1)p*/n. At p>p* the pass probability is bounded by

    (1−p*)^960 + 960 p* (1−p*)^959 < 0.05,

by coupling the indicators with common uniform random variables. Thus the event of certifying a law outside λ≥l has probability below five percent for every such noise law. At λ≥0.9995 the same formula at p=1/3500 lower bounds acceptance by 0.96. This is a test with a specified operating region, not posterior probability of a good device.

## ACG2 · PROVED · Two complementary readout orders

Use the other 11540 batches (92320 unknown electrons) in equal groups of 5770. In the first group use X for the coherent control and Y for the sharp readout. In the other use Y then X. A quarter rotation around Z interchanges the spin axes up to sign and rotates the disk; reverse the corresponding readout sign if needed. The phase-kick model is unchanged. Every estimate of the second component in its own order divides the PPN1 raw V by the fixed midpoint L=(1+l)/2. The primary U needs no correction. Average all vectors in the original coordinate order and project once to the disk.

Set c=10/11 and d=(1+c·9/12)/2. In PPN1 the diagonal second moment of a rotated sharp readout is at most 1/2+d/4 after angle averaging because every shifted cosine square averages to at most d. Its mixed term is zero for either order: in the spin-one basis the two adjacent contributions to the anticommutator with Z cancel. For coordinates u,v in a batch's order, write

    C₀=3/2 + 2b²/[(4b−1)n] + (1+d/2)/(c²L²),
    H₀=[(n−1)d/c²−n l²]/L².

For λ≥l, n times the batch variance trace is at most C₀−u²+H₀ v² by the PPN1 common-angle covariance bound. The bias in its second coordinate is (λ/L−1)v. If M=92320 and r is the true disk radius, independence and equal orders therefore give

    N risk ≤ (N/M) C₀ + r² [(N/M)(H₀−1)/2 + N(1−L)²/(4L²)].

The 1/4 in the squared bias is because each coordinate is secondary only half the time. Even replacing 1/4 by 1/2 leaves the bracket negative. Thus the worst expected disk loss is below 3.86/N on the certified class. The pilot decision is independent of the signal records at fixed law so the same risk bound holds conditional on passing for every law in that class.

The oracle individual adaptive minimax lower bound at all N unknown copies exceeds 3.94/N by DIC2 with k=150. The reduction exceeds two percent, even charging all pilot slots. The comparison is between worst risks, not between errors on each input. Only the collective arm receives a persistent quantum meter. It needs seven storage gaps per batch, 12500 preparations and reads of the meter, and two calibrated axis settings. The pointer control norm model is CDL4 with a 27-level register. The test does not verify that these gates or input frames are accurate.

## ACG3 · NO-GO · What an idle fringe cannot establish

If the noise process can recognize pilots, let it give zero kicks on every pilot and apply π before the second signal electron with no later kicks. Then all tests pass, but λ_signal=−3/4. At input (1,0) the unprojected batch average has mean ((1−0.75/L)/2,0). Even final projection cannot restore accuracy: each raw vector has norm below 4 from its coordinate bounds sqrt(2)(1+b/n) and sqrt(2)/(cL). By independence the average deviates from its mean in expected norm by at most 4/sqrt(11540). Projection contracts distance to this interior mean. The expected distance to the true input thus exceeds 0.8 by the triangle inequality, giving risk above 0.64 by Jensen. Hence the calibrated gap is not an unconditional minimax guarantee over arbitrary noise. Failure to pass must be reported as no certificate.

## OPEN

Test a simultaneous witness on signal batches or a verified mechanism enforcing the same noise law. Include transport, other gate errors and meter resets before a device claim. Priority remains open.
