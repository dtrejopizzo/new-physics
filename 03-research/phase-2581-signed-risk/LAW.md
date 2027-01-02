# Phase risk with a signed partial transpose
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PH2580E](../phase-2580-public-history/LAW.md), [HE2574](../phase-2574-hidden-exchange/LAW.md), [AF2576C](../phase-2576-arbitrary-flags/LAW.md), [LE2575D](../phase-2575-leaked-exchange/LAW.md). The obstruction is real. Replace the positive-state argument by a signed score inequality.

## SR2581A · CONDITIONAL · Schedule
Use 25000 independent blocks of the exact PH2580E interaction, a=.8, d=128 and cos δ=19/20, with a fresh parity bit per block. No path flips, no frequency flags, independent uniform frequency draws. Both receivers pay for a fixed schedule of β signals and zero-phase standards with shared unknown θ. Grant the local receiver all ungated output banks and arbitrary PPT effects across the A versus B partition including quantum memory over all blocks. No access to the bath. Its known delay can be undone and loss ignored. The joint receiver uses LE2575's .98 independent detection survival per electron, BH=200000 and B|τ|≤.003. This is a repeated two-use quantum interaction, not unrestricted memory across blocks.

## SR2581B · PROVED · Full signed spectrum accounting
Use a matched subspace per slot spanned by |li,li〉. Its active two-dimensional part is spanned by the uniform L_l of HE2574C. All remaining matched vectors see scalar diagonal weight 1/(4d) on the orthogonal complement for each l. The other supported states are unmatched odd rail words with diagonal weight 1/(4d²). Indeed the transpose of an odd coherence sums independently over both frequency indices, hence is rank one between uniform vectors. The extra PH2580E phase depends only on rails. It cannot mix these subspaces: an off-diagonal transition requires an active slot, and an unchanged slot contributes an identity within each fixed rail sector.

Consequently the active-active block is exactly PH2580E's matrix divided by 16d². In the first X eigenbasis its two pairs of eigenvalues before scaling are 1±a plus or minus a times sqrt(1+a²±2a cos δ), using the same sign inside the root as on a in the first term. Only the smaller eigenvalue of the first-X-negative block is negative. Its magnitude after scaling is

    ν = [a sqrt(1+a²−2a cos δ) − (1−a)]/(16d²).

With only one slot active, the two-level matrix has radius a, since a fixed first-slot odd word merely adds a fixed δ to the second phase, while a fixed second-slot diagonal cancels that phase. The rest is diagonal. Thus the trace norm is m=1+2ν. Absolute weight on both active slots is 1/(4d²)+2ν and on exactly one is 2q(1−q), q=1/(2d). The latter follows by summing the unchanged diagonals, which factor over slots. The phases conjugate every block by local rail-one phases on A. Eigenvalues are constant on the parameter torus.

## SR2581C · PROVED · Signed circular score
Use the product eigenvectors of the transposed blocks and the transposed receiver POVM. Each eigenvector induces honest conditional probabilities. Their signed sum is the original physical law by trace duality. Write M=m^N for N blocks, the total absolute weight. Along the direction ∂β−∂θ/2 each slot has phase speed ±1/2. Choose eigenvectors in the sectors of B above, with inactive rails fixed. A vector with j active slots has pure-state directional information at most j²/4, since the generator range is j/2 and four times its variance is at most its squared range. Explicitly differentiate its outcome probabilities after removing the mean generator phase, apply Cauchy to each effect square root, then sum. Product variances add. Thus the signed ensemble with weights replaced by absolute values has integrated conditional information bounded by

    J = N m^(N−1) [2q(1−q)/4 + 1/(4d²) + 2ν].

For any integer k≥1 and error e=estimated β−β, integrate sin(ke)/k by parts under the uniform torus prior, separately for each signed component. This gives the physical expectation of cos(ke) on the score side. The derivatives exist by smooth finite-dimensional unitary orbits; zero outcome probabilities have zero derivative and Cauchy bounds the integrals without division there. By Cauchy with absolute weights,

    max(0,1−k²R/2)² ≤ J [R + (M−1)/k²],

where R is prior mean squared chord loss. Indeed 1−cos(ke)≤k²(1−cos e), and sin²(ke)/k² is bounded by chord loss under the physical law. Replacing signed by absolute weights adds at most (M−1)/k² because the difference is a positive measure of mass M−1. This use of a higher harmonic does not require lifting k-fold aliases. The inequality bounds worst-case risk from below by bounding its prior average.

## SR2581D · NUMERICAL · One finite comparison
For N=25000, k=5, [checks](experiments/control.txt) rule out R≤.01. For joint readout take 12500 signal blocks and 12500 standard blocks and use only the first slot of each. The first reduced state is unchanged: earlier parity is equal on both sides of every surviving first-slot coherence, and tracing the second slot cancels its conditional phase. Hence independent first-slot estimates use PE2572C with n=6250 per quadrature per type, radial tolerance .25, p=.98²/2 and r=.4·.98²·.975 (the variance bound of LE2575D gives at least .975 for 128 bands at B|τ|≤.003 since (16383/12+1/4)·.003²<.025). The union allowance uses 25000 retained slots. Risk is below .0044. Charge both slots in full, 100000 incident electrons. Thus a finite gap survives even granting the local receiver all second slots. The achievable bound exploits no entanglement generated by the bath itself.

## SR2581E · NO-GO · Unsigned substitution
The negative eigenvector projector of B has expectation −ν under the transpose, so the transpose is not itself a statistical experiment with unrestricted POVMs. Dropping the correction in C cannot be justified by regarding the transposed state as positive. The estimate also degrades as m^N grows; it gives no uniform asymptotic gap at fixed d.

## SR2581F · NUMERICAL · Replay
[Control](checks/control.py) uses rational square bounds and (1+x)^N≤1/(1−Nx) for Nx<1 from the binomial series. Physical implementation and priority remain open.
