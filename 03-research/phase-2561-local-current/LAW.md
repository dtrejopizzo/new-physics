# A spatially supported drive on a quadratic ring
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2560](../phase-2560-current-loop/LAW.md), [1772](../phase-1772-selective-analyzer/FINAL-MEMO.md). Replace a unilateral momentum space by frequency selection on the full circle. This is a long-duration existence bound.

## LC2561A · CONDITIONAL · Local interface
In angular frequency units set the quadratic coefficient to one. Use the full integer ladder of L²(S¹) with drift H₀=(−i∂θ+1/256)² on periodic H², self-adjoint by Fourier multiplication. Fill its lowest 33 spin-polarized orbitals −16 through 16. The two control occupations J,r of CL2560 remain stationary in separate locations. Each couples only to a local density integral with profile f(θ−c)=cos²(θ−c) on the arc |θ−c|≤π/2 and zero outside. Choose centers 0 and π. Assume coherent occupation-dependent modulation of each extended arc, with signed amplitude and phase control. This is spatial support in the mediator coordinate, not a point-contact derivation. No direct interaction between control electrons is used. The potential is bounded C¹ with bounded weak second derivative; on the fixed particle sector its second quantization is bounded. The time-dependent sum is self-adjoint on the drift domain, with unitary evolution given by the bounded interaction-picture Dyson series. Storage and other controls are ideal apart from the DC2555 decoder model.

## LC2561B · PROVED · Full-ladder frequency selection
Set D=128. Each adjacent transition j to j+1 has signed frequency ω_j=2j+1+1/D. For −16≤j≤47, no other ordered pair has this same gap. Indeed a candidate n to m satisfies
    (m−n)(D(m+n)+1)=D(2j+1)+1.
Thus d=m−n is 1 modulo D and odd, hence m+n is odd. If d differs from one then |d|≥127 and |D(m+n)+1|≥127, exceeding the target magnitude in product. The negative frequency selects the reverse. The first Fourier matrix element F_c=⟨j+1|f|j⟩ is exp(−ic)·2/(3π) by integration.

For Q or P take z=1 or i respectively. In one cycle of duration T=4πD drive with real amplitude
    a(s)=(1−cos(s/(2D))) Σ_j [z exp(−iω_j s)/F_c + conjugate],
over the 64 listed links. All drift gaps are integer multiples of 1/D. Thus the envelope sidebands integrate to zero, and the interaction-picture average is exactly the selected finite shift with coefficient z plus its adjoint. No other momentum is removed from the dynamics. This follows on Fourier matrix elements and extends by boundedness. The envelope and its derivative vanish at the joins. The rms estimate
    (T⁻¹∫ |a|)² ≤ (3/2)·128/|F_c|²
follows by Cauchy and orthogonality of the distinct signed carriers.

Repeat R cycles per pulse, multiplying a by ±t/(RT), t=√(π/2), with sign chosen for the desired exponent. Drift phases restart modulo a scalar. For normalized cycle integrated norm at most A/R with A²=(3/2)·128 t²/|F_c|², the cycle unitary and exponential of its first integral differ by ≤A²/R². Indeed each differs from the linear approximation by at most half that bound, using the integral equation twice and unitarity. Telescope cycles and exterior powers on 33 electrons to get ≤4·33 A²/R for the loop. Conditional occupations give an orthogonal direct sum, so there is no dimension multiplier from the controls.

## LC2561C · PROVED · Returning to the occupied edge
The averaged ladder contains sites −16 through 48. Relative to Fermi index 16 this has 33 occupied and 32 empty sites. Embed the determinants into CL2560C by freezing the deeper sea and higher vacuum. The surviving partitions have length ≤33 and largest part ≤32. All grades ≤32 remain. A raising hop adds a box and cannot bring an excluded partition inside. Hence the same lowering-only Duhamel estimate of CL2560C applies with depth 32, including the upper boundary. The ideal infinite loop returns the vacuum and implements controlled Z; the finite averaged loop differs on that input by norm below 10^−7. This comparison uses a compressed auxiliary evolution for the proof only. The physical pulse error on the full ladder is independently included in B.

## LC2561D · NUMERICAL · Cost and simultaneous guarantees
With R=10^10 the total norm bound is ≤.000088612. Charge four times this in the CL2560D directional bias. The [certificate](experiments/control.txt) gives combined alternative failure ≤.008490 for both Bell rejections and both .11-radian estimates in 100000 bundles, and familywise false rejection ≤.021003. The mediator drive per retained event lasts 4RT=2048π·10^10 in inverse quadratic-frequency units. At most 22000 such loops are used. The carrier maximum is 95+1/128 with an additional 1/256 envelope sideband; finite-duration pulses are not strictly bandlimited. This sufficient duration is not a lower bound and cannot establish hardware feasibility. No dephasing over that duration has been budgeted.

## LC2561E · NO-GO · Endpoint attribution
Keeping only link 16 to 17 gives a different mechanism. On its single electron the two averaged quadratures are anticommuting Pauli matrices. With area π/2 the controlled group commutator is −I when both controls are occupied and I otherwise. All other sites are stationary in the interaction picture. Thus the same ideal endpoint can arise from a single transition without the collective current representation. The single-frequency synthesis follows B with one link and the changed area. Endpoint Bell data alone cannot establish that a current anomaly was measured. Nor does the construction imply extra phase information over DC2555.

## LC2561F · NUMERICAL · Replay
[Code](checks/control.py) checks oriented gap solutions, norm and statistical bounds with rational arithmetic. Analytic averaging is used instead of numerical time propagation. Priority and device validation remain open.
