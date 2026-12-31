# CLOSED · Internal spin probes without an invisible dump

## Record check

[939](../phase-939-same-orbital-calibration/) requires a trusted replacement preserving the hidden marginal. [938](../phase-938-spatial-rotation-audit/) tests coverage. Here the measuring device may see both spins after the transfer. [Search](bibliography/), [check](checks/reset.py), [receipt](experiments/reset.txt). Prospective parameters, not data. Initial 0.000003 union bound failed the rational check. Corrected to 0.000005 with no threshold changes.

## SARX1 · PROVED · Ideal replacement

In the one-electron-per-guide sector let each electron have a rail qubit and a spin qubit. Retain an arbitrary joint midpoint state ρ_RH of the two rails R and the entire remaining environment H, including longitudinal orbitals. Assume fresh independent spins S in known axes can be initialized without changing ρ_RH. This is an additional preparation resource. One implementation within the model initializes spins before the spin-independent preparation dynamics of 935. All choices are private except the requested measurement setting, and no discarded control records reach the receiver.

On unmodified trials supply independent maximally mixed spins. On probe trials initialize S to the selected product eigenvector e of XZ or ZX from 939. Swap rail and spin locally on each electron. Then apply independent uniformly random spin Paulis, forgetting the keys. On any spin and spectator state this averaging maps the spin pair to I/4 in product with the spectator marginal: expansion in Pauli strings kills every nonidentity term. Thus on unmodified trials the detector sees ρ_RH times I_S/4 and on probe trials it sees |e⟩⟨e| times ρ_H times I_S/4, up to identical free orbital evolution. The same effective detector on RH results by taking its expectation against I_S/4. This is exactly the branch condition of SOAX1 even for joint spin-sensitive readout.

The randomization is substantive. Without it choose a fixed negative rail eigenvector for one setting as the source. Report negative only when both the target rail projection and the spin projection onto the old eigenvector click. All calibration signs are correct since the swapped spins always hold that vector. The unmodified negative frequency is 1/4 instead of one. Hence zero calibration disagreement need not transfer. This example tests one projection, sufficient to defeat a general per-setting equality.

## SARX2 · PROVED · Local generator and amplitude budget

Work in the units of 935 on one unit slot. Assume independent addressability of the four internal modes per guide. The swap is the single-particle permutation interchanging |0,1⟩ and |1,0⟩, fixing |0,0⟩ and |1,1⟩. It preserves charge. For each spin Pauli P combine both operations as U=(I⊗P) SWAP. The spectrum lies among the fourth roots of unity since U²=P⊗P. Choose eigenangles in an interval of length 3π/2 containing these roots and subtract its midpoint. Spectral decomposition gives a Hermitian B of norm ≤3π/4 with exp(−iB) equal to U up to scalar phase. Global phases may be dropped in the uniform target, not inside the localized dynamics. The implemented generator itself is the centered B.

Apply w(s)(χ_A B_A+χ_B B_B) on probe trials only, with the plateau multipliers of 938, w=2 sin²(πs), and common free evolution independent of rails and spins. These are bounded spatially localized matrix potentials on the two guides. In second quantization their entries are onsite fields and number-preserving transitions between internal modes within one guide. This grants spin-dependent tunneling and spin flips; it does not derive them from material parameters. Each term has peak ≤3π/2 and slew ≤3π². In the semibounded quadratic continuum of 935 they preserve self-adjointness and a finite lower bound. Take the free evolution on unmodified trials, with a common output interface.

Let l be the probability either electron is off plateau on an independent free copy at random time of density w. Assume the free coverage measurement counts all misses as outside. Let ε bound the integrated angular operator norm of additional probe errors. Then a joint purification of each actual probe output differs from its ideal pre-averaging counterpart by at most

    a = (3π/2) √l + ε.

This follows by integrating the generator difference along the ideal trajectory, with projection onto the union of the two outside regions and Cauchy–Schwarz as in SRAU1. No derivative condition on the source is used. For an initial spin preparation vector error ε_s on purifications add ε_s to a. If unmodified preparation also differs by a vector error a₀, include that separately. Apply the disagreement effect square root and the direct sum over settings, labels and keys. Thus ideal calibration failure amplitude is at most √p_obs+a. With q_obs the unmodified negative frequency in population and q₀ the ideal physical negative probability averaged over settings, SOAX3 yields

    √q₀ ≤ √q_obs + a₀ + √8 (√p_obs + a).
    S_rail/C ≥ max(0,1−2q₀).

The second inequality follows from the two actual physical correlations in 936. Control records must remain inaccessible. Randomization of the spin alone cannot hide a leaked classical role flag.

## SARX3 · PROVED · Two distinct regimes

With a known common smooth midpoint purification as in LMRX1 at time one (in the translated frame), compare both free and gated branches to rigid evolution over the slot. The residual costs ≤8/K per branch by 935. At K=40000 this gives a=a₀=0.0002 for exact spin preparation and otherwise ideal controls. The thresholds p_obs<0.0012 and q_obs<0.003 of SOAX4 still imply S_rail>0.95 C. This calculation assumes the smooth comparison class at the start of the slot, not just at original launch.

Without that smoothness assumption, allocate 40000 free coverage trials, 20000 probe trials, 20000 unmodified sign trials and 20000 angle trials. Use private roles and independent identical states as in 939. Require zero outside events, zero calibration disagreements and at most four negative unmodified signs. Use adverse treatment of reporting failures as in 939. With probability of false certification below 0.000005 the pass implies

    l<0.00035,  p_obs<0.0007,  q_obs<0.0012.

Indeed the first two false-pass probabilities are each ≤exp(−14) and the last is ≤6⁴ exp(−20) by applying Markov to 6^(−X) at mean at least 24. With ε+ε_s≤0.001 and a₀≤0.001, these bounds imply S_rail>0.72 C. This exceeds the threshold 1/2 for the signed correlation witness: the lower bound is obtained through 1−2q₀, so the correlations themselves certify rail entanglement. It also exceeds 1/√2, the fully blind separable score ratio; exact local blindness is not tested by this schedule. This is a soundness calculation only. A detector with many misses may never pass.

Next remove or quantify the fresh-spin assumption. All four grand gates remain open, including actual apparatus and prior art.
