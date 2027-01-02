# Charge budget and reciprocal bath dynamics of floating networks

## Record check
[Design](DESIGN.md), [floating gate precedent](bibliography/), [timed probe](../phase-3027-finite-probe/LAW.md), [risk comparison](../phase-3028-screened-field/LAW.md), [clock](../phase-3029-clock-area/LAW.md). Reopen 3029-7 with a mediated interaction. Capacitance examples and the uniform-mode control were chosen after design.

## FN3030A · CONDITIONAL · Reciprocal circuit
Use six independent initial thermal rings of 3027 with dimensionless length two each and ℓ between 153 and 157 micrometers. Retain stationary rails, shot split and oracle access. Replace the prescribed field with a finite passive network. In fF let C be the sum of a diagonal of strictly positive shunts c_i and a weighted graph Laplacian with nonnegative edge weights. Let u=e²/(1 fF) expressed in eV, approximately .00016022. Take source participation a(t) and local bath participations b_j(x) to be nonnegative column vectors with sums at most one. Coordinates x are in micrometers. Put Q=Σ_j dΓ(b_j), a vector of commuting multiplication operators. For rail label r=0,1 include the full energy

    (u/2)(Q+r a)ᵀ C⁻¹ (Q+r a).

This assumes a quasi-static linear circuit with prescribed coupling controls. There is no direct field in parallel. Expansion gives the common bath interaction U=u QᵀC⁻¹Q/2, a known or calibratable scalar rail shift and conditional cross term W=Σ_j dΓ(V_j), V_j=u b_jᵀC⁻¹a. Free kinetic motion continues. All potentials are bounded in each finite number sector, so bounded piecewise continuous controls give unitary sector propagators by the interaction-picture Dyson series. The initial free thermal preparation before switching U is a reset assumption. It is not a Gibbs preparation of the interacting network.

## FN3030B · PROVED · Area cannot be multiplied by subdivision
Write v=C⁻¹a. Strict positivity of the shunts makes C positive definite. A negative minimum of v would make the corresponding entry of Cv negative. Hence v≥0, and Σ c_i v_i=Σ a_i≤1 by zero Laplacian row sums. Impose an explicit geometric load floor

    c_i ≥ κ Σ_j ∫ b_ji(x) dx.

Then Σ_j ∫ V_j dx ≤ u/κ independently of the node count or wiring. The estimate is sharp in this model for one saturated node with unit source participation. It is a geometric hypothesis beyond passivity. For κ=.1 fF per micrometer the six 3027 plateaux require more than 270 times the available integrated potential at peak. Indeed each requires .97ℓ times at least .00049 eV. This is a shape exclusion only.

## FN3030C · PROVED · Information with arbitrary common backaction
Separately assume a peak participation constraint max_i v_i≤1/C_* during the first pulse, for instance if the driven node is a single bus of capacitance C_* or every shunt is at least C_*. In the latter case use the row at a maximum. This condition does not follow from the area bound. Write N for total bath number and λ for its initial mean. Then 0≤W≤uN/C_*, even in the interaction picture of free motion plus U, since N is conserved. For the initial product thermal state λ≤6.492 and Var N≤λ by independent natural occupations.

Compare the selected branch after removing the scalar shift to the unselected evolution with an additional scalar energy uλ/(2C_*). Put X=C_*W/u. In the common evolution picture, X commutes with N, so X²≤NX. With expectation in the initial purification,

    E[(X−λ/2)²] ≤ λ²/4 + E[(N−λ)X]
                 ≤ λ²/4 + E[(N−λ)₊ N]
                 ≤ λ²/4 + λ + λ√λ/2.

The last line uses E[(N−λ)₊]=E|N−λ|/2 and Cauchy. Dropping the positive-part correction and substituting Var N alone would be unjustified for N-dependent response. Duhamel on each sector and the finite second moment give squared vector error at most

    D=(Δu/(ℏ C_*))²(λ²/4+λ+λ√λ/2).

Thus downstream coherence s≥1−D/2, without treating the evolved bath as free or assuming commutation of Q with motion. For Δ≤10 ps and C_*≥30 fF the known-channel signal oracle versus any joint strategy on 27500 targets plus references obeys 3028D. The comparison permits all parameter-independent downstream processing on the given resources.

## FN3030D · PROVED · A counterexample to a passivity-only exclusion
Remove both load conditions. Take a single node C=.30 fF and b=1 on all six full rings, hence Q=N. For each sequential pulse use a(t)=sin²(πt/Δ), with Δ=2πℏ C/u. Correct the deterministic scalar rail phase by a local rotation. The cross phase is then πN exactly. The common term uN²/(2C) commutes with free motion, both interactions and the readout. Thus the first signal loses coherence down to

    s=|E(−1)^N|=∏(1−2λ_i)≤exp(−2 E N)≤exp(−12.96),

where λ_i are all equilibrium occupations, each below .006. The second, probe-controlled pulse writes the same sign on the probe X coherence. Multiplying the two signed readouts cancels it pointwise in N. This is recovery of a common classical random phase and admits a classical latent-number simulation. At fixed known N there is no advantage because the direct phase can already be removed. Fresh number fluctuations and absence of a side record for the comparator are essential.

Use the 3027D random rail labels and axes with the same efficiencies, flips and calibrated estimator, now with |Z|=1. For the oracle use the endpoint lower bound 1−100000s². Both estimates concern full disk minimax risk. The gate cross potential peaks at u/C, slew at πu/(CΔ). No hard frequency cutoff is imposed.

## FN3030E · NUMERICAL · Conditional separation
The [rational replay](checks/control.py) and [output](experiments/control.txt) give s>.916634 and risk ratio below .683263 under C. Under D, pulse duration is between 7 and 8 ps, peak below .535 meV, slew below .22 meV/ps. The oracle risk exceeds .999999446 and joint risk is below .000630723. The ratio exceeds 1585 because the compulsory thermal phase almost erases the direct signal. These are different circuits. The ratio is not a hardware forecast.

## FN3030F · NO-GO · The counterexample fails the load test
For unit participation over all rings the load floor in B requires more than 183 fF. The .30 fF example requires κ below .000164 fF per micrometer. Passivity and a positive capacitance matrix alone do not enforce a geometry. Conversely the area exclusion alone does not cover all shaped fields, and C requires a separate voltage constraint. The short pulse also assumes instantaneous equilibration of a spatially extended conductor and does not price the work of charging or resetting the bath.

## FN3030G · OPEN · Next dependency
Derive or refute a loading bound from an explicit electrostatic boundary problem, including the field participation and distance from a grounded return. Determine whether a distributed finely segmented circuit can concentrate voltage without losing the integrated coupling needed for phase recovery.
