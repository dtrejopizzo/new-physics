# CLOSED · Resonant extraction from the middle quarter of a box

## Record check

[763](../phase-763-matched-orbital-ports/FINAL-MEMO.md) assumes an orbital-selective port. Replace it by a bounded contact supported on a proper subinterval, and use the same terminal counts in both arms. [Search limitations](bibliography/README.md), [exact constants](checks/contact.py), [receipt](experiments/contact.txt). Width, envelope and tolerance choices are post-design. No hardware or priority claim.

## RLC1 · PROVED · A continuum transfer estimate

Use angular-frequency units for the generator. One rail is L²(0,w) with the positive Dirichlet kinetic operator divided by ℏ, frequencies n²ω₁, ω₁=ℏπ²/(2mw²), and normalized sine modes. The domain consists of sine coefficients with finite sum of n⁴ times modulus squared. Append a single empty dot level d of frequency ω₁. Let g be the fundamental mode. Choose a contact f=2/√w on (3w/8,5w/8), zero elsewhere. Its norm is one and c=⟨g,f⟩=4√2 sin(π/8)/π>.68. This is a finite spatial footprint, not point evaluation. Put s=√(1−c²)<.734.

Drive the one-particle coupling |d⟩⟨f|+|f⟩⟨d| by

    Ω(t)=A[1−cos(2πt/T)]/T,   A=π/(2c),   0≤t≤T.

Peak and slew are 2A/T and 2πA/T². Allow an additional real dot detuning with integral of absolute angular frequency ≤.002 per pulse. All perturbations are bounded in space and integrable in time. The kinetic domain defines the free self-adjoint generator, and the bounded interaction-picture evolution exists by Dyson expansion. The discontinuous spatial edge requires no differentiation of f.

First omit detuning. In the free interaction picture the generator is Ω(t)(B+C(t)), where B=c(|d⟩⟨g|+h.c.) and C(t) couples d to exp(iHt)(f−cg) with H the rail kinetic frequency minus ω₁. The full bracket has norm one. Reflection symmetry excludes even sine indices so on the excited support H≥Δ=8ω₁. A self-adjoint primitive W of C is the coupling from d to exp(iHt)(iH)⁻¹(f−cg) plus its adjoint. The inverse is restricted to the excited symmetric sector. This vector is differentiable in norm by the spectral domain bound and ||W||≤s/Δ.

Let U and V be the full and B-only propagators. Duhamel expresses their difference at T by integrating U(T,t) Ω(t) W'(t) V(t,0) up to a unit factor. Integration by parts has zero boundary terms. The propagator derivatives cost Ω and cΩ, respectively. Hence

    ||U(T,0)−V(T,0)|| ≤ (s/Δ)[∫|Ω'|+(1+c)∫Ω²]
                         ≤ s(4A+3A²)/(ΔT).

Here the two integrals are 4A/T and 3A²/(2T). Detuning adds at most .002 by a second Duhamel estimate. Since V transfers g to −i d, for ΔT≥1200 the norm of the untransferred part of g is at most δ<.017454. This estimate includes the entire excited tower. The sufficient time is T≥150/ω₁. At fixed peak or slew ceiling one can increase T provided the integrated detuning budget still holds. For constant detuning this requires |δω|≤.002/T, a stringent resolution requirement. No strict frequency cutoff or decoherence bound is inferred.

## RLC2 · CONDITIONAL · Common counting interface

Use the preparation, geometry, bias allowances, signal budget and fading of MOP1. During readout stop hopping between rails and use the twelve local couplings above in parallel with terminal loss on the dots only. Allow residual charging F_t(N₁,...,N₁₂), where N_j counts all rail orbitals plus its dot. For example take nonzero repulsive terms u_ij(t) N_i N_j. Assume real integrable coefficients on the finite total-particle sector. These charges commute with each transfer Hamiltonian, kinetic energy and terminal dot occupations. The charging evolution factors out and is invisible to joint dot counts even on superpositions of charge sectors. Independent thinning and classical label noise preserve this equality of laws. This assumes equal electrostatic coupling before and after transfer within each rail-dot pair. The position-dependent preparation Hamiltonian is not automatically of this form. Switching to this readout regime is an assumption.

With empty input dots the uncharged one-particle transfer to each dot is a single contraction row on its rail. Its norm need not equal one. For the active arm there is one electron per register. In the reference preparation with longitudinally constant interactions, every occupied rail carries g, so the projection onto noncapture in any specified register after the pulse has vector norm ≤δ. The actual state differs up to phase by at most .00252 from that reference by MOP2. Unitarity and projection therefore bound noncapture probability by

    ε=(δ+.00252)² < .000399.

For these count probabilities one may first record the occupied rails since the local extraction preserves their total charges. Independent thinning coins can be drawn before testing capture. As in MOP2 the first surviving label before the capture test fails that test with probability at most ε, because its index is determined by the coins alone. The common part of unfiltered and filtered conditional sign laws has mass at least 1−ε. This accounts for selection bias even for entangled orbitals. The [761](../phase-761-moment-envelope/FINAL-MEMO.md) bias bound increases to .003080+2ε. For N=50000 shots per coordinate and m=N(1−.89⁶)(1−ε), the inverse-count bound gives uniform total risk

    2[1/m+3/m²+10^(−10)+(.003080+2ε)²] < .000110.

For the passive comparator allow arbitrary global passive processing before the interface and the same flagged 2 percent raw bypass as [762](../phase-762-exceptional-modes/FINAL-MEMO.md). With prescribed dot counting the charging phases can be removed exactly. The resulting experiment is simulated by passive transfer, terminal attenuation and dot counts. Its information is bounded by granting arbitrary joint measurement after attenuation in this uncharged simulation. There are at most twelve exceptional output directions per transparent slot. Thus ERM3 still yields passive minimax risk above .000129. This does not grant a coherent joint measurement after a nonlinear charging gate while retaining its phases. The restriction to physical counts is essential for the stated reduction.

## RLC3 · NO-GO · Arbitrary residual charging cannot be ignored

Add a repulsive term ℏΛ n_d N_s with a spectator of conserved total charge N_s=1. It shifts the dot alone. In the resonant two-level truncation a constant pulse of strength κ for time π/(2κ) has transfer probability at most 4κ²/(4κ²+Λ²), by diagonalizing the detuned doublet. The obstruction also holds for the actual smooth continuum pulse. In the interaction picture of the shifted free Hamiltonian each coupling contributes a phase exp(±iΛt) multiplying a Λ-independent bounded operator. For transfer from g to d each nonzero Dyson term is an integral on a finite ordered simplex with integrable scalar amplitude and a nonzero alternating frequency vector times Λ. It tends to zero by the Fourier vanishing lemma (approximate in L¹ by finite sums of rectangle indicators and integrate each exponential). The absolute series is dominated by Σ A^k/k!, so the transfer amplitude vanishes as Λ grows. Thus unrestricted spectator-dependent detuning defeats any fixed such schedule. This counterfamily violates the integrated detuning premise of RLC1.

Next address unequal rail and dot charging without assuming a single tuned resonance, including whether a broader pulse can preserve the same passive benchmark. All gates remain open.
