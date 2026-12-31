# Local fallback changes the sign of even transfer

## Record check

[Design](DESIGN.md), [286](BELL-BIAS.md), [paired source](PAIR-REFERENCE.md), [joint readout](PAIR-OPTIMUM.md), [949](../phase-949-separable-extension-floor/README.md), [screen](bibliography/). Reopen JY by changing the first instrument. The source intensity and filter were selected after exploratory inspection. The triangular ladder was chosen after testing a uniform ladder. Priority OPEN.

## AP1827JZ · PROVED · A one-way advantage criterion

Condition on the early informative slope L and early accessory parity. Let σ be any normalized parameter-independent bipartite accessory state in this branch, with early dimension two and finite late dimension. Allow arbitrary operations on the encoded local spaces, one-way classical messages, no transmitted quantum memory and independent JK signals. Include late parity as a classical register when required. For a unit vector v of early signal times early accessory, define

    T_v(θ) = ⟨v| (ρ_L(θ) ⊗ σ) |v⟩,    p_v = tr T_v(0).

Here the bracket leaves the late accessory untouched. For each late slope k and POVM D let q_i=tr[D_i(T_v ⊗ ρ_k)]. Define R(v) as the expectation over k of the supremum of Σ_i |∇q_i|²/q_i at zero, minus p_v(L²+B). Inactive branches can be represented by a constant qubit. Zero central probabilities are omitted since the signal states have constant full support near zero. These are unnormalized scores, retaining information in the message itself.

Strict advantage exists iff some v has R(v)>0. Necessity follows by refining the first effects spectrally and reporting the refinement. Cauchy gives monotonicity under refinement and the baseline costs sum to L²+B. For continuous outcomes use the density with respect to the trace measure and integrate the same inequality. No residual early system reaches the second station, so only the effects matter.

For sufficiency average the seed projector over the four first-signal Pauli conjugations, recording each choice as a distinct effect with weight 1/4. Each has the same unscaled reward because the induced coordinate sign changes can also be applied on the late signal, preserving trace Fisher information. Their sum is I/2 tensor the accessory marginal of the seed. Complete by the complementary accessory effect times a local equatorial signal measurement. That branch preserves its share of the baseline by independently reading the late signal. Thus a single positive seed suffices, even when a full Bell basis loses. Supremum attainment is unnecessary.

For the JV even X state this also gives an exact optimization reduction. Opposite phase rotations on early and late accessory qubits preserve the state. Average additionally over identity and Z on the early accessory, compensating on the late side. Write d(v) for the two diagonal entries of the early accessory marginal of the seed. The supremal excess is

    sup Σ_i w_i R(v_i)   subject to   Σ_i w_i d(v_i) ≤ (2,2), w_i≥0.

The diagonal constraints are necessary by tracing out the signal, and the two averages above implement any feasible finite list with local fallback. Two seeds suffice for the supremum by linear programming on each finite list (two resource constraints). For general ensembles discard negative rewards and approximate the integrals of (d,R) by finite sums, scaling down to restore feasibility. Total weight is ≤4 and rewards are bounded since each signal derivative at the center is order bounded by its central state times the slope, hence each score coordinate is bounded by L+k. This reduction leaves the inner late POVM optimization open in general.

## AP1827KA · PROVED · Explicit positive even contribution

Use JV's pumped pair source at x=9/40 and η=4/5. Each station has a fresh local ladder with amplitudes proportional to v_n=min(n,128−n) for 0≤n≤128, phases aligned to the pump, mean 64 pairs. Assume ideal local number-preserving control and isolated references. On even rails resolve total pair number and identify the logical states within each interior block as |0,n⟩ and |2,n−1⟩. Both endpoints have zero input probability. Using the same logical operations in each block and forgetting its number preserves populations and multiplies coherence by

    q = Σ v_n v_{n+1} / Σ v_n²

per station by direct summation. Thus the even coherence z becomes q²z. Odd rails need no ladder. These are additional local resources, not transmitted particles in the lossy lines.

Before touching the early signal in the even branch, apply the success filter diag(f,1), f=217/1000, and its complementary Kraus operator diag(√(1−f²),0). On failure read both signals locally. On success use JV's corrected label-erasing Bell protocol with the usual mismatch fallback. With p=ηx, A=e²+b² and D=d²+b² in JV notation the unconditional initiation and matching masses and visibility are

    H=f²(1−p)²+p²,    W=f²A+D,    t=2f q² z/W.

Indeed the early rows of the joint population table scale by f² and 1, and the connecting amplitude scales by f. Pauli twirling after filtering gives the stated transverse factor. The rejected branch incurs no loss, whereas the unmatched initiated branch loses the first slope. Consequently the excess for each early slope is W G_L(t)−H L², including every trial. Use the unmodified odd transfer on odd parity. The two contributions add since the flags are parameter independent.

The [exact check](checks/filter_gain.py) verifies the JR middle regime for every nonzero slope pair and strict gain separately for both slopes in both parities. There G_L(t)=(1−r/3)(tL)²+4JtL/3−B/3 by averaging JR over the second slope. The [receipt](experiments/filter_gain.txt) bounds the odd and even relative contributions from below by 16191 and 2769 parts per million respectively, with total above 1.896 percent of the local trace 2B. The sum is evaluated before rounding. This exceeds JS's 1.891 percent ceiling for its specific normal Bell rule, with different resources. It does not beat a proved optimum over normal instruments. Removing even coherence makes that branch separable and rules out its strict gain under the same locality assumptions by conditioning on a separable decomposition.

OPEN. Apply JZ to normal lines with local fallback before attributing the difference to pairing. The calculation prices ladder size and all heralds, but assumes ideal storage, reference phase, gates and access to the logical signals. It does not certify a macroscopic continuum advantage, a non-Gaussian witness or a finite-sample risk gain.

## AP1827KB · PROVED · Normal-source falsification control

Post-analysis control for KA. Use the same ladders, now mutually phase aligned, with [JP](ADJACENT-GAIN.md) normal lines targeting occupations P=.2, Q=.6 and squared coherence Z=.12. Filter with f=.3. Write d=PQ−Z, e=1−P−Q+d for actual occupations and coherence. The exchange block has diagonal e²,(Q−d)²,(P−d)²,d² and coherence Z between the middle entries. Swap the late logical basis and correct the known phase. Thus

    W=f²[e²+(Q−d)²]+(P−d)²+d²,  H=f²(1−P)²+P²,  t=2f q² Z/W.

Odd transfer has W=2Z+4de, H=2P(1−P), t=2Z/W. At the limiting covariance both slopes in both sectors yield combined relative gain above 2.173 percent. This limit is not attained. At JP log width 512 use both odd triggers and only the weak even trigger. The same certificate uses JP's error E to enclose each occupation within E, Z≥(.3464−E)² and d≤(.2+E)(.6−E)−Z by fixed sum. Bound W below in the positive term and above in the visibility denominator, H above in the cost. Relative gain exceeds 2.124 percent. At widths 192 and 512 the initial interval test failed to certify every branch positive, motivating removal of the strong even trigger. This does not prove that branch harmful.

Thus a normal source with parity references can exceed KA's certified target. This comparison of constructions does not order the optimal sources. The log taper reaches distance exp(−512) from the edge in window units and is not a realistic bandwidth claim. OPEN. Test a common physical rate cap on these instruments before comparing source performance.
