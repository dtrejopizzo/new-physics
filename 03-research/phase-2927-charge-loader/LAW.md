# Charge preparation with finite thermal inventory
## Record check
[Design](DESIGN.md), [source](bibliography/), [interface](../phase-2925-thermal-emitter/LAW.md), [joint score](../phase-2926-joint-witness/LAW.md). Reopen 2925-7. Use the capacitive projector with local terms independently switchable. Numerical tolerances and stake chosen after analysis, before data.

## CL2927A · CONDITIONAL · Inventory
Keep the four synchronized TE2925 lanes. Before each of 72500 attempts swap eight fresh levels into the four transmitting and four receiving memories. Supply a classical independent enable with fixed unknown p in [.9,1]. On enable the intended input occupations are a₁,a₂ filled and all others empty. Otherwise all are empty. Use isolated diagonal thermal ancillas prepared with energies below or above chemical potential respectively by at least 20 k_B Θ at positive temperature. Assume the required banks can be selected, isolated, brought into resonance and discarded, with no feedback from discarded ports. The price counts eight used levels per attempt, not fabrication, refrigeration, switching work or standby banks. In the perfect occupation comparison the receiver reset is empty. Keep the whole stationary incoming field and the clock of 2925 with extra idle gaps, which preserve orthogonality.

## CL2927B · PROVED · Pulses in the stipulated controls
For a bounded dimensionless generator D use Hamiltonian ħ D times 2α sin²(πt/τ)/τ on a slot of length τ, zero outside. The unitary is exp(−iαD), peak and derivative norms bounded by 2ħ|α|‖D‖/τ and 2πħ|α|‖D‖/τ². Eight parallel hopping generators c†d+d†c with area π/2 exchange levels up to phases by their single-particle matrices. Occupation-diagonal fresh inputs are phase invariant. Disjoint even generators commute and transfer the old state to discarded modes.

On each dual rail implement the Hadamard H by area π on the occupation of its negative eigenvector (a combination of detuning and real tunneling plus common shift). Apply H on both arms, then area π+δ on n_b₁ n_b₂, then H on the second arm. Each listed individual generator has norm one. These take three further slots. Assume fixed |δ|≤.15. One more slot on n_b₁ with signed area of magnitude ≤π implements a phase exp(i(φ+ξ)) on b₁. Thus preparation plus replacement takes 5τ excluding ancillary handling and propagation. Assume an unknown independent phase source with E exp(iξ)=z on targets, bypassed on references. Every disk point is realizable by antipodal phases with weights (1±|z|)/2. The estimator is not given the phase draws or their law. This realizes a continuous channel family, not arbitrary orbital tomography.

## CL2927C · PROVED · Coherent error
In arm ordering (a₁,b₁),(a₂,b₂), before the phase slot the enabled pure vector is

    [ |00> + (1−exp(−iδ)) |10>/2 + (1+exp(−iδ)) |11>/2 ] / √2.

Indeed the conditional second rail undergoes H diag(1,−exp(−iδ)) H when the first is 1. The two arm rotations are even, so no relative exchange sign arises. The unwanted probability ℓ=sin²(δ/2)/2≤δ²/8. The complex contrast multiplier M=(1+exp(−iδ))/2 has |M|≥1−δ²/8. With the interaction removed (δ=−π) the state is |+0> and the tested coherence vanishes. This control need not erase information in other observables.

## CL2927D · PROVED · Common calibration
In the perfect inventory and vacuum field comparison, JW2926C cancels the other coherences by averaging the Pauli products. The two means are u z and u where u=pη² M exp(iφ). Hence the common complex error cancels in their ratio. One particle remains in each arm, so the same second moments apply. Use the risk bound of JW2926C with denominator [.225(1−.15²/8)]² instead of .225². Under the actual inventory add .0576 ε from F below. This transfers risk without asserting an exact population ratio for arbitrary inventory errors.

## CL2927E · PROVED · Leakage cost
Use the JW2926 score with t=.014. Its conditional null bound remains valid by JW2926B for all t, with nonfull increments of magnitude ≤.07. In the comparison V,F and the second moment of W retain the old bounds. Leakage in Z requires a spurious click on an initially empty port or survival of the incorrect pair. Couple each occupied click to disjoint signal and offset intervals of lengths η and h. Except for any offset event the incorrect pair must transmit twice, so L≤4h+sℓ with s=pη². Therefore replace 4h in the leakage term of JW2926E by 4h+s·.15²/8 and 20h by five times this expression. Replace .12 by .12(1−.15²/8) in the directional mean lower bound and .44 by .46 in Taylor's remainder since (3/8)(.93)^(-5/2)<.46. The product argument otherwise holds unchanged. Size concerns conditional convex Gaussian outputs even with drift. Power concerns the stated source at |z|=.12.

## CL2927F · NUMERICAL · Entire run
Each thermal bit has error at most exp(−20) by the Fermi formula. The diagonal inventory can be coupled to the intended string with failure at most 580000 exp(−20) by a union bound. Add the TE2925E field distance once. [Exact replay](checks/control.py) and [output](experiments/control.txt) give ε<.001196. The modified affine gain exceeds 80 ppm. Using positive Taylor sums for the exponential denominators gives miss probability below .048414 including ε. False rejection remains at most .05 under the stated conditional null. All 290000 readings are charged. This is a new schedule relative to the risk separation of 2925, which is not claimed here.

## CL2927G · OPEN · Detector
Private axes and faithful four-bit reporting remain assumptions. In particular a single false full event can kill every product. Test a calibrated classical confusion channel and correlated readout faults against both size and power before interpreting these tolerances as device requirements.
