# CLOSED · The separate-bank threshold is insufficient
## Record check
[Screen](bibliography/). Reopen [1713 D](../phase-1713-passive-interleaving/FINAL-MEMO.md) with a matched lower bound and [1723 C](../phase-1723-diagonal-refresh/FINAL-MEMO.md) with a stronger comparator. The finite meter and damping margin were selected during analysis. Priority OPEN.

## SC1724A · CONDITIONAL · A one-orbital competitor
Use N=100000 independent disk inputs at zero and the independent joint charge twirls of [1711 A](../phase-1711-joint-charge-code/FINAL-MEMO.md). Permit four-slot passive interference before twirling and collective measurements after loading on both sides. Require no unknown common slot phase in addition to those two charges. Use the stationary equal-rail [1709 B–C](../phase-1709-band-redesign/FINAL-MEMO.md) front end, independent gauge-invariant memory inputs diagonal in the prescribed modes, identical across slots and rails. Restrict attention to b outputs. The d signal modes are empty, not thermalized.

In each four slots use 1713 A–B with the d0 spectator word removed. Two independent qubits each occupy two b0 modes across slots. The other two enter the arm Hadamard and X,Y output bases on four b1 modes. This uses four electrons rather than eight per four slots, the same aperture per line, no extra transmission rail and no change to the prescribed phase noise. The b0 modes are neutral and b1 occupations fully pinched. In mode order grouped by these disjoint factors the input is a product of fixed-number states. All measured operators are even, so fermionic ordering introduces no dependence. No ancillary signal is sent. Cross-slot coherence at the source and receiver is a resource.

A single b output annihilator is √t times its input plus independent environment amplitude with mean occupation contribution a. The latter includes the power prefactor. Thus on occupations the map is n↦tn+a and on inter-mode coherences it is multiplication by t. For distinct modes joint occupation pullbacks multiply since environments are independent and gauge invariant. By 1709 and the refined tail in 1711 C, writing H(L)=8/[27 L³(1−1/L²)²] (π²>9),
    t ≥ .99·.94(1−H(4)),   a ≤ .94(H(18)+10⁻⁷)+.06·.001.
Indeed the first gate is orthogonal to d by parity. Projection off b removes exactly its in-band component. Outside the band up to offset 18π/T the Fermi multiplier is at most exp(−6π)<10⁻⁷ and the remainder is bounded by its tail mass. Initial memory row norm squared is .06. The same reduction holds on the measured subalgebra even if discarded outputs correlate with it.

## SC1724B · PROVED · Count contrast on the pinched half
Take the difference of the two plus-arm occupations for x and likewise the minus arm for y. Before loading the respective means are x,y by the 1713 B split law (or the arm one-body matrix ρ). At zero each difference has second moment 3/4 because exactly the split events contribute. The mean arm number is one. Thus after loading the slopes are t and the central variances are
    3t²/4 + t(1−t) + 2a(1−a) − 2ta ≤ t−t²/4+2a.
This follows by expanding the square with n²=n. Summing independent groups and pairing each statistic with its own score gives Fisher trace per total input at least t²/[2(t−t²/4+2a)]. No double-occupation rejection is used.

## SC1724C · PROVED · Finite shared readout of the neutral half
For n=N/2 neutral qubits extend X,Y by zero on vacuum and double occupancy. Each has slope t and the one-electron probability q≤t+2a by mean number. The central state is scalar in that plane by equal capture and gauge symmetry (equal populations and zero coherence). It commutes with either rotation. Use the [1720 B](../phase-1720-meter-frontier/FINAL-MEMO.md) sine register M=64,h=1/800 with independent terminal Gray-bit damping z≥.999 and controlled X sum T. Read the shift sine D and the sum of Y on the same run. Assume ideal analysis gates and registration otherwise.

At zero the characteristic function of T at h is (1−q+q cos h)^n. Its x derivative is i·n·sin(h)·t times (1−q+q cos h)^(n−1), where i is the imaginary unit (the plane weight has zero derivative by equal loading). Hence the D slope is at least ntzu with
    u=(1−5/M²)(1−h²/6)(1−(n−1)h²/2).
This uses the first shift moment and π²<10. By the second moment including the wrap term, sin²(hT)≤h²T² and E T²=nq, its variance is at most n(q+c) where
    c=[1−z+10(1+2/M)/M²]/(nh²).
Conditioning on momentum rotates Y by 2p about X. Z has zero y derivative and the central state is unchanged for each momentum, so the Y sum has slope at least ntv with v=1−(Mh)²/2 and variance nq. Damping leaves momentum weights unchanged. Both means vanish at zero for every allowed stationary nuisance, as do the two arm differences. Consequently the derivative pairings are unchanged by projecting scores off all regular nuisance directions. The neutral contribution per total input is at least
    t²/2 [(zu)²/(t+2a+c) + v²/(t+2a)].
Use Cauchy separately on each marginal and add independent branch information (equivalently combine the two centered statistics for each direction with inverse-variance weights). No setting depends on the nuisance. This concerns local efficient Fisher information, not a calibrated uniform risk bound.

## SC1724D · NO-GO · Stop optimizing the adjacent source for this comparison
The bounds B and C increase with t by differentiation and decrease with a. Their certified sum exceeds 1.46. In contrast, repeating the adjacent two-input Fourier encoder of [1715 D](../phase-1715-charge-deficit/FINAL-MEMO.md) has trace below 1.40 per input even granting perfect reception after pinching and unrestricted joint processing. Indeed each directional SLD adds on products and upper bounds any classical readout. This comparison applies regardless of how well the 1723 receiver is protected. It does not rule out larger passive encoders or interacting sources. It uses equal input budgets and front-end capabilities with unrestricted receiver control, not identical gate lists.

If an additional independent uniform total phase acts per slot, the neutral one-electron coherences between slots vanish. The b1 word was already diagonal, so it cannot cancel those phases. The neutral Y slope is then zero and this construction loses its certificate. The narrower single-slot class of 1711 also excludes the interleaving.

## SC1724E · NUMERICAL · Decision
[Exact replay](experiments/local.txt) gives >1.4737 without damping and >1.4674 with z=.999. Retire this adjacent-source engineering route for the matched objective unless source or resource constraints change. OPEN — bound the full passive interleaving class under independent total-slot phase and test the interacting charge-plane code against that class. All pillars remain open.
