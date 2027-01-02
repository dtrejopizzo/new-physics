# Opposite contrast directions share an empty sector
## Record check
[Screen](bibliography/), [supply](../phase-2797-contrast-supply/LAW.md), [Gaussian derivative](../phase-2788-capture-action/LAW.md), [action](../phase-2770-coupling-price/LAW.md). Reopen 2797-7. Grid and dual prices chosen after exploration. The proof uses a common lower bound on the background-dependent vacuum probability. It does not solve the full background Fisher optimization.

## SV2798A · CONDITIONAL · Access
Keep CS2797A exactly. Use the sharp nuisance submodel, one static port of norm at most b and any finite retained bank with terminal contraction, vacuum completion, and combined exterior Hilbert–Schmidt allowance l=.0000065. No restrictions on static storage dimension beyond PS2796G. Denote the full response by [R,E] on the aperture and exterior, respectively. The two successful endpoint outputs are gauge-invariant quasifree with covariances K₊ and K₋. The statistical family between them is a classical mixture.

## SV2798B · PROVED · Equal spectral prices
Choose real Gram orthonormalization of the two centered incident columns to get u,v fixed by conjugate reflection. The two eigenvectors of the aperture contrast are e±=(u±iv)/√2 up to relabeling. At every real frequency the centered Fourier overlaps of u and v are real by the symmetry. Consequently the two circular combinations have identical squared Fourier amplitudes, each half of CS2797B's a_k after reversal. Applying its translation proof to each separately gives

    ||R e±||² ≤ M/2,

where M is the untruncated dual upper bound in CS2797C. This need not hold with half the actual sum of the two output norms. In particular a projection onto one sign can distinguish their occupations. The equality concerns the input spectra only.

## SV2798C · PROVED · Common empty component
Let Γ(K) denote the normalized gauge-invariant quasifree density on finite retained modes. For unit q, CA2788C's minor argument gives the directional derivative along qq* as (occupied projector minus empty projector) on q tensored with Γ of the orthogonal compression. Its trace norm is two. Its negative part contains the full vacuum projector with weight det(I−K restricted to q⊥), at least det(I−K) by eigenvalue interlacing. These polynomial derivatives are defined at the boundary as well.

Set K(s)=(1−s)K₋+sK₊. For nonnegative A,B and unit q,r the derivative in direction Aqq*−Brr* therefore has half trace norm at most

    A+B−min(A,B) det(I−K(s)).

Indeed remove equal multiples of the vacuum projector from the opposite positive and negative terms before applying the triangle inequality. No orthogonality between q and r is required. When B=0 no subtraction is generally possible, since the rank-one derivative already attains A. The quasifree interpolation is only a device for comparing endpoints.

## SV2798D · PROVED · Uniform determinant
The full covariance is a contraction before capture, so K(s)≤RR*+EE*≤I. The aperture response R factors through the passive bank at the end of the unit window. Its squared singular values are dominated by those of the aperture transfer with zero initial bank. Thus det(I−RR*)≥exp(−b²) by CA2788B, or its finite spectral approximants as in PS2796G. This comparison concerns the aperture block alone even if the physical bank saw the prehistory. In the separable case convergence on the incident column over compact times implies Hilbert–Schmidt convergence of the transfer by dominated integration; finite retained determinants pass to the limit after applying the fixed terminal contraction. Along RR*+sEE*, the adjugate of the complementary contraction has norm at most one, giving

    det(I−K(s)) ≥ max(0,exp(−b²)−l²) = p.

The exterior term is not discarded. In particular this argument does not assume the line is statistically independent across the cuts.

## SV2798E · PROVED · Signed bound
Decompose K₊−K₋ into the aperture contribution d[(R e₊)(R e₊)*−(R e₋)(R e₋)*] and cross and exterior terms. The latter have combined trace norm ≤2√2 l+l² by CS2797D. By spectral decomposition and the unit derivative bound their contribution to the half trace norm of the interpolated density derivative is at most that same number. For the aperture terms both A and B are ≤dM/2. C's upper bound with p is nondecreasing in each variable. Integrating the derivative yields

    D ≤ d M (1−p/2) + 2√2 l + l².

This improves the unsigned estimate without requiring any matched output basis. Insert the right side with d≤.1111 into CA2788E's prior argument, which bounds risk from below by 1/(23800 D_upper + π²/.35²).

## SV2798F · NO-GO · Calibrated exclusion
The [integer replay](checks/control.py) uses CS2797E's full frequency certificate, including the omitted-weight threshold, and the odd Taylor sum through order 81 for exp(−b²). The remainder has positive sign. [Output](experiments/control.txt) gives risk above .0020539 at b=.57. The same witness applies to every smaller port by monotonicity of the action and determinant bounds. Hence no allowed design achieves .002035 through .57. At .58 the tested bound is below target. This is not a sharp threshold.

## SV2798G · OPEN · Occupied sectors
At 3.5 the vacuum floor is only about 4.8 parts per million, and the certified risk floor remains near .00020749. Common occupied spectators can dilute this particular subtraction without changing the information. For example tensor both endpoint states with identical independent half-filled modes. Tracing or appending them is parameter independent in either direction, yet the vacuum weight halves per mode. This is an algebraic diagnostic, not a free preparation in the port model. Next test cancellation on the complement of the two signed directions, retaining common spectator sectors and pricing their correlations with the signal.
