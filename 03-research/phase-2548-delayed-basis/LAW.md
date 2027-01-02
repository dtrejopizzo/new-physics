# Delayed disclosure and a parity-transfer pilot
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2547](../phase-2547-spectator-degree/LAW.md), [2544](../phase-2544-binomial-reconstruction/LAW.md), [150](../phase-150-joint-transfer-test/FINAL-MEMO.md). Separate pilots from science. The storage inequality is a qubit postmeasurement-information argument. No priority claim.

## DB2548A · CONDITIONAL · Timing and resources
Independently prepare one electron on two spectator modes in (|10>+s i^b |01>)/√2 with uniform private s=±1 and b=0,1. Both orbital populations are one half. A storage device receives only this state. Disclose b after its storage deadline, before decoding. Never supply s to the device. No source side channel, prior entanglement with the source or retained quantum link is available to the early classical rival. On the intended path preserve the spectator coherently, then rotate its b basis to occupation r with (−1)^r=s. Use the same aperture construction as IE2545A with two other tracial modes a,d and a fresh infinite tail X of fair binary occupations. All mode sets are disjoint.

On 1696 pilots use a single electron on two balanced paths with marked occupation J, two exp(iπ J n_a) kicks separated by the bath operation below, then read the path X sign Y. Count a missing outcome as zero. On 98304 science bundles use both SD2547 groups with the same bath operation and exp(iπ K n_a/2) kicks instead. One fresh spectator electron per group or pilot costs 198304 spectator preparations plus 1696 pilot path electrons beyond the science sources. Assume fresh baths and independent trials. Pilot conditional TV tolerance .01 includes all pilot imperfections. Science retains the much tighter BR2544 conditional TV 1/25000. Neither tolerance has device validation.

## DB2548B · PROVED · Sharp early classical ceiling
An arbitrary measurement before disclosure, retaining only a classical record, can be collapsed to four effects E_uv indexed by the eventual ±1 guesses for the two bases. Randomized outputs can be presampled and zero replaced by a fair sign without changing mean. The average correlation E[sY] is
    Σ Tr(E_uv (u σ_x+v σ_y))/4 ≤ √2 Tr(I)/4 = 1/√2
by the largest eigenvalue. Measuring along the sum axis and giving the same answer in both bases attains equality. This also permits arbitrary classical postprocessing after disclosure. A fixed occupation readout gives zero. The bound depends on having only the specified quantum input.

## DB2548C · PROVED · Parity transfer and quadratic control
Write Z=1−2n_a, B=i(a+a*)(d+d*) and
    W=exp(−i(πr/2+X/6) B)
where r denotes the decoded occupation operator. B is a self-adjoint involution anticommuting with Z. The bounded generator is even, with pairing and hopping terms multiplied by occupations. It requires parity-preserving control with a pair reservoir, beyond the charge-preserving hopping in 2547. The tail approximation after J digits changes W in norm by at most 2^(−J)/6 by integration. The pilot path coherence is the expectation of Z W* Z W by the two branch products. For fixed r,X this is cos(πr+X/3) since the term proportional to B has zero trace. Thus E[sY]=3 sin(1/3)>.98 by integration over the uniform tail. The same multiplier applies to the science mean pair by branch difference two. Multiplying only its sign by s restores positive gain. The contrast pair has zero difference and needs no correction.

For a competing intervening Bogoliubov evolution independent of s, even if selected according to b, the pilot sign has zero correlation. Indeed its evolved Z lies in degrees zero and two. In the expectation against the initial Z only its coefficient on Z survives tracing the two Majoranas of a, independent of the spectator state. Here require the tracial a mode independent of all other modes and trusted kicks and readout. This extends to probabilistic mixtures, and convex mixtures of this null and B obey B's bound. This argument does not permit arbitrary extra interactions in the decoder.

## DB2548D · NUMERICAL · Simultaneous ledger
Reject at pilot average sY ≥.8. TV moves the mean by ≤.02. Hoeffding for signs gives false rejection ≤exp(−1696(.8−.708−.02)²/2)≤.012327 and miss ≤exp(−1696(.98−.02−.8)²/2)≤.000001. Use BR2544 with replication 96 instead of 97 and 49152 visits per role. Correct the mean signs using the private labels offline before the weighted sum. Its visibility is at least .98 times nominal. The BR2544 wedge bound scales with the full visibility multiplying the positive difference of the window terms. Joint probability of pilot miss or angular failure at (.15,.08) radians is at most .009835 under the stated alternative. These are 100000 protocol trials with two different trial types. Pilots do not certify identical device operation on science trials.

## DB2548E · NO-GO · Timing and microscopic attribution
If b is available before measurement, the rival can measure the corresponding basis and recover s exactly. Likewise a coherent memory followed by a late occupation reader after decoding obtains r. It can sample the tail, rotate the bath with a quadratic generator chosen from r and the sampled value, and reproduce the full system records since the decoded input is an occupation eigenstate and X is conserved. Thus this test rules out early classical storage and the specified independent quadratic dynamics separately but cannot force a unique quartic mechanism. No device-independent conclusion follows.

## DB2548F · NUMERICAL · Replay
[Code](checks/control.py) tests the signed pilot threshold and rational power bounds using degree-80 positive exponential sums. [Output](experiments/control.txt) rounds risks upward in ppm. No empirical observations. Priority open.
