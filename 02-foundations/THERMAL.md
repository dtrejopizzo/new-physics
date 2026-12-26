# How an initially warm rail changes the capture test

## Record check

13 December 2026. See the [register through 039-257](../05-meta-and-planning/ROUTES-INDEX.md), [design](../03-research/phase-039-training-cost/DESIGN.md#passive-transfer-and-a-finite-memory-control), [source checks](../03-research/phase-039-training-cost/bibliography/) and [brief](../01-context/RESEARCH-BRIEF.md). This conditional extension of [GCP1–8](POLE.md) uses the same [GDT6](CROSS-TANGENTS.md) controls. [M16](../03-research/phase-003-fermionic-readout/CAPTURE.md) warns against adding a pure occupied orbital to an already thermally occupied band. A search on finite-temperature single-electron injection, Fermi seas, excess coherence and purity found [Moskalets](https://arxiv.org/abs/1702.01153) and [Moskalets and Haack](https://arxiv.org/abs/1506.09028). Their finite-temperature source problems motivate specifying the preparation channel. No identification of the replacement used here with a driven contact or thermal leviton is assumed.

## GCP9 · CONDITIONAL · An active space for the comparison with all common readers

Use the GCP2 two-port model, but give both independent rails the same gauge-invariant quasifree covariance
$$
 T(u)=\{1+\exp[(u+d)/\theta_T]\}^{-1},\qquad
 \theta_T=k_B\Theta/E_0>0.
$$
The kinetic coordinate u is as in GDT4. The common carrier above the Fermi edge is $dE_0$. On every launch require a charged source operation. Exchange the selected unit input mode v on the first rail with a freshly occupied independent fermionic mode and discard the exchanged mode, with no output record of its occupation. The new two-rail covariance, writing T also for the two-rail direct sum, is
$$
 P_v+(I-P_v)T(I-P_v),\qquad P_v=|v\rangle\langle v|.
$$
The formula follows by a one-particle swap of orthogonal modes followed by restriction. It is a positive contraction. The source can exchange an already occupied orbital. This counts a fresh prepared carrier and reset per attempt without asserting one net added particle with certainty. The control is an explicit state-preparation hypothesis. Unknown imperfections in the swap, thermal preparation of the supply mode, storage reset or source correlations require their own error checks.

Test two separate settings.

| d | Upper $\theta_T$ | Example temperature | Cut c in u |
|---:|---:|---:|---:|
| 0 | .0003 | 143 µK | .005 |
| 1 | .03 | 14.3 mK | −.5 |

At $E_0=h_{\rm Planck}/(100\,{\rm ps})$ these examples use the [Planck constant](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf#page=44) and [Boltzmann constant](https://physics.nist.gov/cuu/Constants/Value/k.html) in SI units. For $d=1$ price an additional static energy offset $E_0$, or 10 GHz times Planck's constant, on the guide bottom and all six dot levels relative to the occupied edge. Both alternatives in that setting get this offset. The excess band is now 10.1–20 GHz above the edge. In edge coordinates the one-body level equations acquire $-id$ times the stored amplitude. Multiplying the traveling and stored amplitudes of the centered model by $e^{-ids}$ gives these equations, with the original complex coupling commands and the same norms. Thus the signal pole is centered at the new carrier. The gate duration and GCP8 dynamic control costs are unchanged. The extra static level control and the preparation energy are separate resources. A kinetic phase test uses the guide energy above its bottom, so the corresponding constant offset in the generator makes only a common phase. These calculations do not estimate electrical power for producing a static bias.

**Proof for arbitrary observed-rail measurements.** Let S be the stationary two-port unitary. All nine input controls lie in a common span of dimension at most five, since GDT6 uses the base and four fixed perturbations. Form the subspace of the two outputs given by the direct sum of their observed and inaccessible pulse spans. Denote its preimage under S by H. It contains every input control, has dimension at most ten and lies in $[.01,1]$ because S is frequency preserving in the centered frame. This space is fixed before the choice of control.

In the initial state, before the swap, the mean occupation number in H is at most $10\alpha$, where $\alpha=4\cdot10^{-15}$ since $(.01+d)/\theta_T\ge100/3$. The probability of nonvacuum there is at most the same number. For comparison only, project the state onto the H vacuum and normalize. In a vector representation of the state the new unit vector overlaps the original with squared modulus at least $1-10\alpha$. Every subsequent event, including any given input swap and any common readout, changes probability by at most $\sqrt{10\alpha}\le2\cdot10^{-7}$, by the two-vector distance bound. This proof uses a projection on finitely many CAR modes, never the probability of a globally empty thermal continuum.

The comparison state is vacuum on H times a fixed state of the remaining modes. Indeed the vacuum corner of the finite mode algebra is one dimensional and gauge invariance removes odd expectations. After the ideal swap and stationary transform the active subspace contains precisely the prescribed one electron across the two arms. Inactive modes stay in a fixed state, possibly correlated between arms, independent of the input choice. Restricting to the observed rail gives the GCP1 comparison with the same vacuum bonus and a fixed ancilla. The [GCP6](POLE.md) input-independent fraction still applies to the gauge-invariant comparison state. The same finite-start bound $2.1\cdot10^{-9}$ follows from GCP2 for either temperature. Hence the per-group comparison error is at most $2.021\cdot10^{-7}$ for every allowed common reader and for the early storage-only converse. No thermal background probabilities are fitted separately to the input signs.

## GCP10 · CONDITIONAL · The five capture levels and the same two cuts

For the proposed stationary readout let B denote the five-level background covariance from $(I-P_v)T(I-P_v)$ after the two-port map and capture. The remaining term of the covariance is the rank-one signal term of GCP5. The subtraction can change the background trace relative to using T alone by at most $3\alpha$ since $\|T P_v\|_1\le\alpha$ and every one-body map in the comparison is contractive. This bound does not assume the background is independent of v.

Without the subtraction the thermal covariance on the observed line is T, since both inputs had the same occupation at every frequency. Split at the cut c in the table. Above c the occupation is below $5.8\cdot10^{-8}$ since $(d+c)/\theta_T\ge50/3$. The trace contribution is below five times this by the capture contraction. Below c use the GCP5 leakage proof shifted to a gap at least $.01-c\ge.005$. Replacing 50 by 25 in that inequality gives a trace below $1.30\cdot10^{-7}$. Thus
$$
 \mathrm{tr} B < 1.30\cdot10^{-7}+5(5.8\cdot10^{-8})+3\alpha
 <4.21\cdot10^{-7}.
$$
The quasifree two-occupation estimate in GCP5 is valid for this positive B, even when its range overlaps the signal. Including finite start, singleton reporting differs from the sea-free scalar transfer by less than $8.5\cdot10^{-7}$ TV on every preparation.

The [rational check](thermal.py) uses the GCP1, GCP6 and GCP7 enclosures at full printed accuracy. Multiplying the respective TV charges by 56 still gives proposed early score above 2.587, common score below 2.519 and price-two early score below 2.547. Both cuts, attempt counts and error ceilings in GCP7 are retained with the additional .0001 per-group allowance. The original zero-score comparison retains its old margin only with the singleton restriction stated there. These are sufficient operating hypotheses, with no optimal temperature claim.

Run `python3 -I -S -B -W error thermal.py` after checking [the pole receipt](pole.txt). The program uses no external files and compares rational numbers, using the first 101 positive Taylor terms for each exponential lower bound. The pulse, drive and score parameters are inherited from GCP1–8. The temperature settings followed inspection. See the [receipt](thermal.txt). No laboratory temperatures, coherence times, swap efficiencies or implementation of the reference offset were measured.
