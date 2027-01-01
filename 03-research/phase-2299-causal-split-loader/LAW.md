# Causal split capture with finite slew

## Record check
Resume [2298](../phase-2298-sparse-sea-readout/LAW.md) using [085 CACT1](../phase-085-capture-action/FINAL-MEMO.md) and [200 OLL1](../phase-200-occupied-line-loader/FINAL-MEMO.md). The scalable taper, coherent re-emission and joint error budget are at issue here. [Screen](bibliography/) is incomplete. Power exponents below are sufficient choices made during analysis.

## CL2299A · CONDITIONAL · Interface
Keep 2298A with known downstream efficiency η and N=nη², 2n matched signal/blank windows total (n of each). Each rail has an initially empty fermionic register with zero internal Hamiltonian and Markov dynamics

    x'=−bb* x/2+b y,      z=y−b*x.

Capture on the occupied input for T seconds, discard its through port, then release into a separate empty input for T seconds and count that output after the 2293 analyzer including its delayed tail. These are sequential couplings to different ports with no overlap. Allow up to 3T per window plus initialization and reset. Residual excitations are discarded, never recycled into a fresh trial. This is a wide-band number-conserving effective model with ideal isolation, fresh vacuum and no decoherence. It does not assert the existence of an empty negative-energy electronic line in equilibrium.

## CL2299B · PROVED · Exact lossy transfer
Work in unit intervals. For either prefix list ψ₁,…,ψ_m of 2298D (combined for the rare setting), set R(t)=√q χ(t)(conj ψ_j(t))_j with q=1/2. Use a real taper χ between zero and one, equal to one outside the two edge strips of width h inside the window and vanishing at the endpoints. Then ∫RR*≤qI. Solve U'=RR*U^(−*)/2 backwards from U(1)=I and set b=U^−1R. Since UU*=I−∫_t^1 RR*≥(1−q)I the solution continues throughout, and U'=Ubb*/2 proves the desired terminal rows. Norm conservation follows by differentiating ||x||² and comparing |y|²−|z|². Solving the same equations backwards given z and terminal register gives the inverse scattering map, so this passive unitary implements the corresponding CAR transformation.

To release into orthonormal output sines s_k(t)=√2 sin(πkt), k=1,...,m, design a second capture with column √q(s_k(1−t))_k and reverse its coupling in time. Indeed its terminal propagator evaluated at 1−t and adjointed obeys the forward homogeneous release equation with initial I. Hence the output row on stored amplitudes is minus the adjoint of that reversed target column. The overall amplitude from ψ_j analysis after taper to s_j is −q. Empty ancillary inputs supply only vacuum noise. Both settings use the same sine indices for common directions by assigning the G prefix first. Mixed terms require no intermediate register measurement. Apply 2296B with sine weights and effective efficiency ηq². The pair correction divides by η²q⁴, not by η². The effective sample parameter is N/16, a constant-factor change.

## CL2299C · PROVED · Taper and occupation
Assume B³<N, otherwise the trivial estimate suffices. Take M the next dyadic at least √N and r=ceil(2 log₂ N)+2 in 2297B. The geometric approximation and endpoint tail there give e(P)≤C N^−1/4. The 2298C good-sector sea trace remains O(1/N). Use h=N^−1/20/(4M) and a half-cosine ramp (1−cos(πt/h))/2 at the left and its reflection at the right. Then ||χ'||∞≤π/(2h). The perturbed full restriction PχT_in (T_in denotes positive-frequency restriction) differs from T_in by at most C(N^−1/4+√h) on the H¹ unit ball, by the endpoint sup bound of 2297B applied throughout. Hence the unnormalized pair trace bias is ≤C√B N^−1/4 by the tensor argument of 2297F. Prefix truncation is applied only after this comparison, since the required projected cosine coordinates lie exactly in those prefixes.

For either orthonormal prefix, Σ_j |ψ_j(t)|²≤2M by Bessel in the aperture Fourier band. Thus Σ_j ||(1−χ)ψ_j||²≤4Mh. The square root of accepted sea trace before the q factor increases by at most √(4Mh) by the Hilbert-Schmidt triangle inequality and A≤I. Frequent occupancy remains O(N^−1/20), rare occupancy O(log²(eN)). The schedule of 2298E therefore still has vanishing average accepted background.

## CL2299D · PROVED · Trace risk and clock tolerance
For retained shells i³j²≤B√N, use 2298D–E on the tapered coefficients. The compressed mean is now given by the projected tapered density and the variance proof uses the bounds in C. The omitted blocks are bounded on the original density. For retained blocks bound the deterministic difference *once per whole block* by C's trace bias using left and right contractions. At most O(log²(eN)) such blocks give total O(√B N^−1/4 log²(eN)), absorbed by B^(3/5)N^−1/5. There is no need to multiply this trace bound by block dimension.

The largest output index m is O(B^1/2 N^1/4) by prefix truncation. Allow recorded time errors at most δT, with no lost or reassigned events and exact physical delays. The zero-extended sines are globally Lipschitz with constant ≤√2πm. Each single-event weight changes by O(mδ), and each matched product changes by at most C mδ times the product of the two rail counts (signal plus blank per rail). Expected count product is ≤Cη²(1+L)² for accepted occupation bound L: compress the positive count mean on each rail, bounded by η(L+1) on every input as in 2296C, then tensor, including blank terms. This controls the expected absolute error, even for dependent timestamp perturbations. To control the matrix norm directly, the same random upper bound applies simultaneously to every entry from the same samples. Its sample average after efficiency correction has expectation ≤C mδ log⁴(eN). Hence

    δ ≤ B^(−1/2) N^(−3/4) log^(−4)(eN)

suffices for O(N^−1/2) entry envelopes in expectation. Multiplication by square root of entry count and smaller rank as in 2298E absorbs this error in both settings. After normalization the expected half trace risk remains O(B^(3/5)N^−1/5). This tolerance concerns readout jitter only.

## CL2299E · PROVED · Control resources
For physical coupling b_phys(t)=b(t/T)/√T the peak norm is O(√(M/T)) and the peak vector slew is O(M^(3/2) N^(1/20)/T^(3/2)). Indeed for capture the profile vector norm is ≤√(2M), and the derivative vector norm ≤2πM√(2M) by the same Fourier Bessel estimate. The taper adds O(√M/h). Release uses sine vectors with corresponding bounds O(√m) and O(m^(3/2)), with m≤2M. Differentiate b to obtain b'=U^−1R'−bb*b/2 and use the inverse bound of B. Both controls vanish at endpoints, so extending by zero preserves the Lipschitz bounds.

The integrated action ∫||b_phys||²dt is −log det(I−∫RR*) by differentiating log det(UU*). Capture costs at most m log 2, release exactly m log 2. Thus each rail per window costs at most 2m log 2. If a specified linear drive has b_phys=κV with common positive κ and dissipates ||V||²/Z at resistance Z, its two-stage dissipation is at most 2m log 2/(κ²Z). This conditional drive conversion excludes reset, storage, delays, source and cooling. It is not a universal thermodynamic energy.

## CL2299F · NO-GO · Perfect capture
Any finite integrated action for this model gives strictly positive determinant of the residual register Gram matrix by the same propagator identity. Even one singular value exactly one in the capture map would give zero determinant. Thus the q loss cannot simply be set to zero loss while retaining finite action.

## CL2299G · NUMERICAL · Checks
The [control](checks/control.py) verifies dyadic size, loss factors and exponent inequalities on a rational grid. No estimate of laboratory crossover follows.

## CL2299H · OPEN · Next
Which control costs are necessary? In particular, does bounded action per window prevent uniform consistency or can one trade repeated schedules for register dimension? The present construction grows its available register and slew with N. It is not a fixed detector attaining the asymptotic bound.
