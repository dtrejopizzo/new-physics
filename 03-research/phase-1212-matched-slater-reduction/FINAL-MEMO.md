# CLOSED · What one third can exclude

## Record check

[Design](DESIGN.md), [screen](bibliography/), [six-port setup](../phase-1209-blind-network-gap/FINAL-MEMO.md), [vacuum frames](../phase-1210-vacuum-frame-reduction/FINAL-MEMO.md), [strict upper bound](../phase-1211-minor-saturation-obstruction/FINAL-MEMO.md). Uniform equatorial signal, ideal passive blind counting, two ancillary electrons in four modes before empty extensions. Matched means exactly γ=I/2 on those four modes. No hidden preparation label is delivered.

## MR1212A · NO-GO · One third without matching

In the two Fourier triples of BN1209B replace the background by

    (a+d)∧(b+c)/2 = (ab+ac−bd−cd)/2.

The factors divided individually by √2 are orthonormal. Only the cd amplitude changes sign relative to BN1209B. Within a record of given left count the two signal branches use adjacent ancillary left sectors. Thus one interference sector reverses its harmonic and the other stays unchanged. Flipping the report in the reversed sector preserves the exact optimized score 1/3. This gives an unrestricted pure Slater example with no vacuum addition. Its one-body matrix is a rank-two projector, so it cannot refute a matched separation. Mixing it equally with the orthogonal complement (a−d)∧(b−c)/2 reverses the mixed sector and cancels all harmonics in this network.

## MR1212B · PROVED · Real structure and exact matched hulls

In the ordered two-fermion space of dimension six define antiunitary J on the real orbital wedge basis by sending ij to the complementary ordered pair with the sign of the permutation concatenating the pairs, extending antilinearly. Then J²=1. Under a unitary orbital change J transforms up to an overall phase, by the determinant transformation of the wedge pairing. For any Hermitian one-body H,

    J dΓ(H) J = Tr(H) I − dΓ(H),

by diagonalizing H and complementing the two occupied labels. Thus for density matrices the J transform sends γ to I−γ. Conversely matching forces JρJ=ρ. Indeed in a J-real orthonormal basis (orthonormalize the real fixed subspace, which complexifies to the full space by splitting into real and imaginary parts), the J-odd Hermitian operators are imaginary skew matrices of real dimension 15. They are exhausted by dΓ of traceless Hermitian four-by-four matrices, since that map is injective by considering all pairwise eigenvalue sums. Matching makes ρ trace-orthogonal to this entire odd space. Conversely J invariance gives matching.

Consequently every matched density is a convex mixture of J-real unit vectors by real symmetric diagonalization. Every matched convex Gaussian density is a convex mixture of equal complementary Slater pairs. Indeed exact charge reduces each Gaussian preparation to a mixture of Slaters by BN1209A. Average this decomposition with its J image, using invariance of the total state. Each resulting pair has the prescribed matrix separately.

More explicitly these pairs are precisely half the real rank-two orthogonal projectors. For a Slater vector z the complementary Jz is orthogonal, giving such a projector. Conversely for orthonormal J-real x,y put z=(x+i y)/√2. Then ⟨Jz,z⟩=0, equivalent to z∧z=0 by the signed complement formula. This makes z simple: after relabeling take z₁₂ nonzero and wedge the vectors

    e₁ − (z₂₃ e₃+z₂₄ e₄)/z₁₂,    z₁₂ e₂+z₁₃ e₃+z₁₄ e₄.

The last coefficient agrees by z₁₂ z₃₄−z₁₃ z₂₄+z₁₄ z₂₃=0. Orthonormalizing preserves the normalized determinant up to phase. Its pair with Jz yields the claimed projector.

## MR1212C · PROVED · Common decoder spectral criterion

Fix any vacuum-extended frame and a single report for each record. Let W be the Hermitian reward operator on the six-dimensional background space, defined by linearity of the prior-averaged reward in ρ (equivalently integrate each input-induced record effect times the real directional score). Write Q=(W+JWJ)/2 with descending eigenvalues λ₁,...,λ₆. Then the optimal matched arbitrary and matched convex Gaussian values for these reports are respectively

    λ₁,                 (λ₁+λ₂)/2.

Indeed only Q contributes on matched states. Apply MR1212B and maximize the sum of two orthonormal real Rayleigh quotients by expanding in an eigenbasis, where each weight is at most one and the total is two. The same variational formulas hold after taking the respective suprema over common reports and frames. In particular one must optimize the eigenvalue sum for a single decoder. No trace cancellation is assumed under vacuum dilation.

For a value ≥1/3 the second eigenvalue must be ≥2/3−1/(2√2) by BN1209A's universal adjacent-sector bound (valid under dilation by VF1210B). The exact test is λ₁+λ₂≥2/3. This removes the unknown ensemble from the optimization while keeping the network and decoder shared. It does not supply a uniform bound on the sum.

## MR1212D · PROVED · Six-port simulation extends beyond the example

For any blind 3+3 partition without extra modes, write a pure matched vector as α ab + M + β cd with M in the mixed sector. Matching forces |α|²=|β|²=q by left mean charge one, and the left mixed coefficient matrix times its adjoint is (1/2−q)I. For fixed frame the optimized harmonic norm is proportional to √(q(1/2−q)) for fixed mixed unitary: each cross product contains exactly one outer amplitude and one mixed amplitude. Endpoint scores vanish. The maximizing q is 1/4. At that point the determinant of the two-by-two mixed coefficient matrix has modulus 1/4, so choose the phases of the outer amplitudes to make αβ equal to that determinant. The wedge-square criterion then gives a pure Slater with identical optimized score, allowing a sector-dependent rotation of reports. For any matched mixed background convexity bounds its optimized score by the best pure matched component from MR1212B. Thus every matched performance in this partition can be equaled or exceeded by dropping one-body matching and using a pure Slater. The simulation compares first-harmonic rewards, not the entire family of laws.

## OPEN

Control the two largest eigenvalues jointly for vacuum frames. The matched Gaussian interval remains [1/4,1/(2√2)−ε] for some ε>0, whereas 1/3 is attainable coherently. The unrestricted threshold fails. Hardware, drift and priority remain open.
