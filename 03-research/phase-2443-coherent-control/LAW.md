# Coherent control of two passive branches
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [QF2442A](../phase-2442-quantum-flags/LAW.md) by allowing coherence between branches of the interaction itself. This changes the available instrument, rather than reinterpreting a classical flag as a coherent state.

## CC2443A · CONDITIONAL · Model
Keep the AP2423 capped continuum family, 0<s<1/2, shell ordering, matched visibility pilots, four selected signal modes and preassigned settings. Instead of the site interaction allow a fresh qubit in (|0⟩+|1⟩)/√2 controlling identity or exp(iθ N_L), with N_L the occupation of two left orbitals among four and known 0≤θ≤π. This follows by integrating −ℏ g(t) N_L ⊗ |1⟩⟨1| with area θ and no other dynamics. Allow arbitrary passive input and output rotations, complete occupation counts, and storage of the outgoing qubits for a joint measurement conditional on all counts. No electron feedback, intertrial control entanglement or additional electron interactions. Clean passive trials are allowed. Put u=sin²(θ/2), X=Nb², q=4s/(8s+3), p=2s/(4s+1), and U as in FM2424E.

## CC2443B · PROVED · A coherent herald
Project the outgoing qubit onto (|0⟩−exp(iθ)|1⟩)/√2. The induced electron operator is
    K=(I−exp(iθ(N_L−1)))/2.
It vanishes on N_L=1 and has squared modulus u at N_L=0,2. In flavor creator order take the exact output determinant with both flavors in the equal site superposition. In the two-sector its pulled-back vector on success has only LL and RR components, each of modulus √u/2. Load the random star pair into LL and clique pair into RR. Thus its projector transfer modulus is u/4 and its hit probability is bounded by u/4 times twice the sum of same-rail pair probabilities. Count all trials, returning zero outside this joint event. The five-phase filter divided by the known complex transfer yields the desired cross mean at u>0. FM2424D therefore gives projected second moment O(D/u). This procedure uses only one fixed qubit basis. For θ=π the herald is exactly even left parity.

## CC2443C · PROVED · Achievable order and classical control
The independent fits of FM2424E with the extra cutoff D≤(Xu)^(1/(4s+1)) absorb the alignment error O(√(D/(Xu))) into D^(−2s). Use AP2423F's passive alternative when cheaper. This gives upper order
    min(1,U+min(X^(−q),(Xu)^(−p))).
Zero arguments have infinite reciprocal. If the qubit is dephased in its control basis or only its branch label is available, even revealing that label before electronic measurement yields only a randomized passive instrument. AP2423F then gives order min(1,U+X^(−q)). Tracing the qubit gives the same electronic channel in the coherent and dephased experiments because the off-diagonal blocks vanish in the partial trace. The herald requires a coherent joint state before the qubit measurement. It does not allow changes to the unconditioned electronic counts by a later basis choice.

## CC2443D · PROVED · Weak-control obstruction
Use the SN2425C diffuse hard family. For a particular two-click cell and a unit rank-one qubit effect, the pulled-back vector w is a linear combination of two determinants f∧g and f'∧g', with coefficients bounded by one. Here f',g' differ from f,g by the same one-body phase, with norm differences at most 2√u. Input pullback is a contraction. Hence ‖w‖≤2 and ‖w∧w‖≤8u by expanding the cross wedge as f∧g∧(f'−f)∧(g'−g).

In the notation of AP2423B let A,B be the projected lengths on the star and opposite clique pair spaces for one transfer, and H the projected length on the corresponding mixed distinguished-clique space. The four-index relation with its defect included gives
    AB ≤ C(H+u).
Indeed the array of products w_{0j} w_{ln} has Euclidean norm AB. Move the two mixed product arrays to the other side, each with norm ≤H‖w‖ by summing squared products. The remaining antisymmetric array is a restriction of w∧w/2 up to orientation. Thus A²B²≤C[H²+u(A²+B²)]: if AB exceeds twice the H term then AB≤2Cu and use AB≤(A²+B²)/2.

The sign-mixture cell mass contains a direction-independent floor c[H²/m+(A²+B²)/D] by split singles and diffuse pairs. For the squared change from this transfer isotropy gives at most C b² t₀⁴ A²B²/D² in expectation over directions, where t₀ is the sign amplitude. The ratio is therefore bounded by
    C b² t₀⁴ (D^(−3/2)+u/D).
The reverse transfer obeys the same estimate. Higher click records do not change. For exactly one click a qubit projection pulls the one-body cell back to a vector of norm at most two, which after normalization can be completed to a passive basis within the retained space. Thus AP2423C applies with a constant factor. The empty record is a scaled vacuum effect. These arguments cover changes from incident pairs partially outside the retained space by compressing the corresponding exact passive cells as in JL2429E.

## CC2443E · PROVED · Collective lower bound
To allow qubit measurements depending on the revealed hard directions, use QF2442D's finite-span argument. For each count cell the unnormalized difference of the two qubit states is Hermitian of size two. Its four real entries span an L² space of dimension at most four over the random directions. Choose an orthonormal basis of that span. Every projected scalar difference squared is pointwise bounded by its mean square times the sum of the squared basis functions, simultaneously for all qubit effects. This multiplier has expectation ≤4. The floors in D are independent of the directions. Refining qubit measurements into unit projectors with weights summing to two thus bounds the expected single-trial squared Hellinger distance even for direction-dependent choices by the order in D. Use the midpoint chi-square inequality and sum over the fixed count alphabet.

QF2442E's product affinity argument now bounds the mean squared distinguishability of the two signs under collective decoding by C X D^(−4s)(D^(−3/2)+u/D). Take D the ceiling of a sufficiently large constant times
    max(1, X^(1/(4s+3/2)), (Xu)^(1/(4s+1))).
This forces the additional risk term of C by AP2423C testing. For the U lower bounds one must also allow collective decoding. RF2421D and HS2422B bound every output measurement chi-square by an input trace expression independent of the measurement. In the many-sign tests a small average affinity distance to a common baseline alone need not give the required dimension factor. Instead use the following relative entropy argument.

For RF2421D the compressed states commute with the baseline and the classical KL calculation already bounds any collective measurement by reading the product eigenlabels for each alternative versus its baseline. For HS2422B a common classical simulation also suffices: for compressed state ρ and baseline Q on its support diagonalize Q^(−1/2)ρQ^(−1/2) with eigenvectors v_i and eigenvalues l_i. Set q_i=⟨v_i,Qv_i⟩. Prepare the normalized vectors √Q v_i/√q_i from probabilities q_i or q_i l_i to simulate Q or ρ. Their classical chi-square is tr[(ρ−Q)Q⁺(ρ−Q)] by expansion. KL adds on product labels and cannot increase under any final classical readout by the log-sum inequality. This pairwise simulation may depend on the alternative, but the baseline output distribution used for mutual information is common to all signs conditional on the disclosed subset. Therefore the original sign entropy bounds survive collective readout. RD2417E already allows collective pilots. This proves the matching lower order in C.

## CC2443F · PROVED · A coupling threshold
For s=1/8, b=N^(−1/4), M=N, and θ=θ₀ N^(−α) with fixed 0<θ₀≤π and α≥0, the decay exponent is
    min(1/14, max(1/16,1/12−α/3)).
The chord bounds give u of order N^(−2α). Hence α≤1/28 preserves ideal order, while α≥1/16 returns passive order. The intermediate window interpolates continuously. The coherent and control-dephased cases differ for fixed nonzero θ even though the reduced electronic channel is identical. This comparison is about access to the same interaction, not a general advantage over all classical information or a device-level estimate.

## CC2443G · NUMERICAL · Controls
[Checks](checks/control.py) verify the herald algebra, weak-coupling powers and thresholds. No independent priority or hardware claim.
