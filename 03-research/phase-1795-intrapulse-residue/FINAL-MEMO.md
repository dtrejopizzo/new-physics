# CLOSED · Time-resolved leakage and continuous electronic recovery
## Record check
[Screen](bibliography/). Reopen [1794](../phase-1794-residue-controller/FINAL-MEMO.md) with loss during the pulse. Unlike [1745](../phase-1745-distributed-loss/FINAL-MEMO.md) use two number couplings. Resource choices and the count truncation were selected during analysis. Priority OPEN.

## IL1795A · PROVED · The leaked field is a flagged isometric channel
Use the same conserved electronic charge Q₁, private diagonal programs and independent environment as 1794. Replace n in the Hamiltonian by (n₊−n₋)/2 on the two equal-frequency optical modes. On the sector of at most N photons this is bounded self-adjoint on the whole sector. Peak and slew of the interaction in angular units are 2πN/(MT) and 2π²N/(MT²). The sign change requires opposite dispersive shifts. Put α=2π/M and u=t/T. The integrated fraction is f(u)=u−sin(2πu)/(2π). Without loss the charged branch acquires phase −α(n−N/2) for n photons in +. Choose M=160, d=8, N=d(M−1)=1272. The known common offset can be absorbed into the electronic axis.

Define the vacuum-loss dilation explicitly. Conditional on charge q=0,1 map each photon of sign s=±1 to
    √(1−η) exp(−iqsα/2)|survive,s〉 + √η |s, h_qs〉,
    h_qs(u)=exp(−iqsα f(u)/2) in L²[0,1].
The signs occupy orthogonal paths and surviving and emitted modes are orthogonal. These normalized columns define an isometry on each symmetric tensor power. This describes uniform unconditional emission density η du, equivalently hazard η/[T(1−ηu)] since survival is 1−ηu. Emitted photons cease interacting. Use η=.01. There is no monitoring assumption about emission times.

Expand the two creation powers and trace inaccessible survivors. For fixed n the surviving counts distinguish all emitted count pairs (a,b), so these blocks add incoherently. Their weights are independent binomials with populations n,N−n. Within a block the rail state is the ideal command state mapped by
    |q〉 ↦ exp(iqα(a−b)/2)|q〉 |a:h_q+〉 |b:h_q−〉,
where the last factors are normalized Fock vectors. Indeed the phase on survivors equals the ideal phase times this correction. This map is independent of n and command, even though the emitted temporal states depend on charge. Mixing over the residue preserves this decomposition. It would generally fail for coherent superpositions of different initial populations.

Let δ be total variation between count laws for residues 0 and M/2. Their common weights sum to 1−δ. Each common block preserves the ideal rail half trace distance V by isometry. The other weights contribute at most δ by the triangle inequality. Thus the reader with the entire coherent emitted field has D≤(1−δ)V+δ≤V+δ. This is a bound on command leakage in addition to rail distinguishability. It does not claim that the field is classical. As a control, at η=1 the count pair reveals the command perfectly.

## IL1795B · PROVED · The discarded field changes the electronic orbit
Tracing the light multiplies each ideal off-diagonal by the characteristic average of exp(iX), where
    X=(π/M) Σ_i s_i Y_i.
For fixed n the independent Y are zero on survival and 1−f(u) on emission. This follows by taking overlaps in A, or expanding the binomial powers. Integration gives E Y=η/2 and E Y²=η(1/3+5/(8π²)) by integrating the linear times sine term by parts and using the mean square of sine. For each command E(2n−N)=0 and E(2n−N)²=d(M²−1)/3 by 1794 A through order two (unconditional uniform digits have variance (M²−1)/12). Consequently E X=0. Using the integral Taylor remainder |exp(ix)−1−ix|≤x²/2 gives uniformly
    |E exp(iX)−1| ≤ ε = [Nη(π²/3+5/8)+π²η²d(M²−1)/12]/(2M²).
We used Var Y≤E Y². In particular, the leading mean phase cancels without knowing the digit sum. Exact coherence is lost since a single emission has nonconstant continuous phase with positive probability. By the paired off-diagonal singular values the rail trace norm perturbation is ≤Vε, also for any private convex interpolation. A count-only analysis that leaves the electronic orbit unchanged would miss this term.

## IL1795C · CONDITIONAL · One recovery for every angle
Assume the source, drift and isolated independent resets of [1787](../phase-1787-private-visibility/FINAL-MEMO.md), with no other program leakage. Use fresh uniform grid signs 0 and π for testing, compulsory guesses with random fill, and accept at most 250 errors on 100000 calls. By 1787 B and A above the chance of accepting when V≤.9938−δ is below .01 even for a collective reader. Here V is the ideal pre-loss contrast. For subsequent continuous commands use the inscribed disk interpolation of 1794 C. Apply its fixed recovery to the actual rail. Contractivity and B bound the full trace norm error against the ideal electronic joint orbit by
    1−cos(π/M)V+ε.
This existential recovery excludes the optical modes from the target. The evidence does not estimate an arbitrary unknown wave packet.

For honest power use [1791 C](../phase-1791-quantized-drive/FINAL-MEMO.md) with known axis including the offset, initial visibility ≥.9995, independent exponential coherence factor with T/T₂≤.001, independent efficiency ≥.999 and fair guesses on losses. The aligned real contrast is ≥.9995·.999·(1−ε) before efficiency. For mean errors bounded by μ<251, rejection is bounded by exp(−(251−μ)²/(251+μ)) as there. This power statement assumes independent honest trials.

## IL1795D · NUMERICAL · One exposure point
[Replay](checks/local.py) uses the digit polynomial coefficients and sums exact absolute count probability differences through total 39. Each split has weight comb(n,a)comb(N−n,b)99^(N−a−b)/100^N before mixing. Add the entire common binomial tail once to half the sum. All residue moments used above are checked. Round π upward by 22/7, bound cosine below by its quadratic and exponentials in the rejection denominator below by 24 positive terms. [Output](experiments/local.txt) gives δ≤.000065882, ε≤.001302497, certified error ≤.007760091 and honest rejection probability ≤.000207902.

At 1272ℏω above vacuum per program this is over four times the previous photon budget. The proof changes the hardware and does not establish superiority at matched resources. No preparation bandwidth, switch isolation or calibrated loss profile is established. Next determine which loss profiles the same finite power and recovery test tolerate without assuming a known hazard. Pillar IV remains OPEN.
