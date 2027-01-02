# Randomizing capture changes which experiments can be reproduced
## Record check
[Design](DESIGN.md), [screen](bibliography/), [reallocation](../phase-2886-capture-reallocation/LAW.md), [transverse analyzer](../phase-2884-filtered-counts/LAW.md), [window](../phase-2882-uniform-design/LAW.md). Reopen 2886-7 with one decoder for all tasks.

## NR2887A · CONDITIONAL · Model
Keep CR2886A, including independent vacuum completion, the known transfer and the finite gate. An empty setting has two signal rows B₀, tr B₀*B₀≤τ=.195. Any terminal POVM and classical decoding are allowed. The null record is available. A randomized device may choose a setting before the input independently of its state and use that setting in decoding. Charge the cap to every setting. No adaptive feedback, external probe, phase reference injection, or unobserved input mode is used. An exact simulator must reproduce the same four labels without being told the input or task.

For the filled target let B=diag(√U,√V), U=.005, V=.19, A=aX+E, a=.79, X the first orbital projector and 0≤E≤εI, ε=10⁻⁹. Let P be transverse to physical z and orthogonal to A's Bloch axis, as in FC2884H–I. Write d=√(UV). With Π±=(I±P)/2 the input effects for double, vacuum and singles are

    F_D = det(A) I + B* adj(A) B,
    F_0 = (1−tr A) I − B*B + F_D,
    F_± = tr(Π± A) I + B*Π±B − F_D.

These follow by expanding the double determinant for a pure electron and extending by affinity. In particular F₊−F₋=dP and for L=(F_D)₁₁ we have a E₂₂≤L≤ε by det A=a E₂₂+det E, det E≤ε E₂₂. Also tr F_D≥aV.

## NR2887B · PROVED · Exact simulation criteria
For fixed empty capture let C=B₀*B₀ and N=I−C. The output state is a direct sum of vacuum weight tr(Nρ) and single block B₀ρB₀*. The simulable effects are precisely

    G_i=m_i N + H_i,   m_i≥0, Σm_i=1, H_i≥0, ΣH_i=C.

Necessity follows by compressing to both sectors. For sufficiency use the inverse of B₀ on its support to pull H_i back to the output range, completing arbitrarily on the orthogonal complement. Any C≥0 with tr C≤τ is feasible via the finite-window dual construction of CR2886B applied to √C.

For arbitrary recorded randomization the criterion becomes existence of probabilities p_j and positive matrices H_ji for j≠i satisfying

    G_i=p_i I − Σ_{k≠i} H_ik + Σ_{j≠i} H_ji,
    Σ_{i≠j} tr H_ji ≤ τ p_j.

Indeed one may draw the null label j in advance with the setting-specific null probabilities and send a click to its decoded label i. Average the click effects weighted by the joint setting and default probabilities, dropping self-transfers. Conversely split each H_ji into eigenvalues λ and unit eigenvectors v. With unconditional probability λ/τ, use default j and one nonzero capture row √τ v*, sending a click to i. Use remaining default probability with zero rows. Thus a finite mixture of binary settings suffices. For a row append the zero spectator coefficient and use UD2882R's dual restriction. Full trace is at most τ/(1−δ_window)<.795 even before vacuum completion, by the same tail estimate. The criterion applies to arbitrary finite target alphabets on this incident pair.

## NR2887C · NO-GO · Fixed rows
Suppose the fixed simulator has total variation error at most η=.001 on every state. Then ‖G_i−F_i‖≤η individually by testing pure states. Since N≥(1−τ)I, m_D≤(ε+η)/(1−τ). Hence

    tr(H₊+H₋) ≤ r=τ−aV+2η+2(ε+η)/(1−τ).

Taking traces of the single difference yields |m₊−m₋|≤(r+4η)/(2−τ). For a positive two-by-two matrix its off-diagonal modulus is at most half its trace, so |N₁₂|=|C₁₂|≤τ/2. The single difference off-diagonal therefore requires

    d ≤ 2η + r/2 + τ(r+4η)/[2(2−τ)] < .029577.

But d>.03082. Thus every fixed capture incurs more than .001 total variation on some input even with arbitrary terminal measurements. This is a uniform simulation obstruction, not a lower bound for each individual decision problem.

## NR2887D · PROVED · A common randomized decoder
Set p_D=0 and p_j=(F_j)₁₁+L/3 for j=0,+,−. They sum to one. Define T₀=0, T±=±dP/2. Send

    H_jD=p_j I−F_j+T_j
    H_+−=(d/2)Π−,      H_−+=(d/2)Π+.

All omitted flows vanish. The latter two flows give net T± to the singles. The incoming sum at D is F_D. Consequently the identities in B hold for every input including off-diagonal coherences.

Each H_jD has first diagonal L/3. Its second diagonal is at least .03 by E below. Its off-diagonal has modulus |(F_D)₁₂| because T± cancels the transverse signal. Its square is UV|E₁₂|²≤UV ε E₂₂≤UV ε L/a≤.03 L/3. This proves positivity even for L=0. The other two matrices are positive by construction.

## NR2887E · NUMERICAL · Rational margins
At E=0 the default masses for vacuum and each single are 1−a−U and (a+U)/2. The second diagonals of H_jD are respectively (1−a)V−U and aV−(V−U)/2. By CR2886D the target diagonal deviations are at most 3ε, so default probabilities are at least their nominal values minus 3ε. Second diagonals fall by at most 6ε and total traces increase by at most 7ε including both L/3 terms. The [replay](checks/control.py) verifies the bounds of C and D and subtracts d/2 for each extra single transfer. The smallest remaining unconditional trace slack exceeds .00449 by the [output](experiments/control.txt). Every setting respects the same row budget.

## NR2887F · PROVED · Decision consequence
Use the same randomizer and word decoder independently on every copy. The conditional word law is identical for every incident density, hence all finite classical record decisions and losses transfer without separate task-specific decoding. More generally equality of the input effects gives equality of tensor-product effects on correlated incident pairs under the product detector model. There is no claim of matching quantum states left in the detector, or of one protocol simultaneously reproducing all possible alternative filled analyzers.

## NR2887G · OPEN · Physical question
The exact simulation requires changing the capture waveform between settings, not just a random output analyzer. The trace cap and gate are priced, but latency, calibration of the small leakage matrix, bandwidth and thermal noise are not. Determine the minimum number of distinct capture settings required and whether the same device can implement them with a common control budget.
