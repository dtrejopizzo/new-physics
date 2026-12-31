# CLOSED · One simultaneous three-count record on the filled sea

## Record check

Use the disk of [836](../phase-836-edge-grating/FINAL-MEMO.md) and the full sea of [837](../phase-837-sea-grating-collapse/FINAL-MEMO.md). The pulse now exchanges selected orbitals with dots, instead of imprinting opposite phases across every occupied mode. [738](../phase-738-matched-plane-risk/FINAL-MEMO.md) and [740](../phase-740-trine-response/FINAL-MEMO.md) motivate testing a signal-plane rival. [Search limits](bibliography/). Priority open.

## STS1 · PROVED · Simultaneous readout and finite spatial profiles

Use bin units W, ℏ/W and ℏv/W. Let P be the band [−B,∞), B≥100, S the filled projector [−B,0), and ρ(z) the EDG2 disk on the three sine bins f₀,f₁,f₂. Its one-body density above the sea has trace one, with full covariance S+ρ(z). For φ_j=2πj/3, j=0,1,2, let U have orthonormal columns

    u_j=(f₀+exp(iφ_j) f₁−exp(2iφ_j) f₂)/sqrt(3).

Orthogonality follows by summing cube roots of unity. The ideal occupations have expectations (1+Re(z exp(−iφ_j)))/3 by the two opposite off-diagonal entries of ρ. Thus the single complex report Y=sum_j exp(iφ_j)n_j has mean z/2. Its modulus is at most one on every bit string: two roots sum to minus the remaining root. This includes zero and triple clicks without postselection.

Let χ be one through |x|≤24, then cos²(π(|x|−24)/8) until 28, zero beyond. Define F=PχU, G=F*F and V=FG^(−1/2). Every unit vector in the range of U has spatial second moment π² by the disjoint energy derivatives of the continuous zero-ended sine bins. With ε=π²/576<0.018, the lost spatial probability is ≤ε. Thus

    (1−ε)I ≤ U*F ≤ I,     (1−ε)² I ≤ G ≤ I.

The first inequality uses PU=U and the second uses projection onto the columns of U. Hence V is an isometry and

    ||U*V−I|| ≤ ε/(1−ε)+ε/(1−ε) < 0.037.

The orthogonal leakage satisfies ||(I−UU*)V||²≤ε/(1−ε)² by applying (χ−I) to U before projection. Consequently the expected total sea occupation in the three captures is at most 3ε/(1−ε)²<0.057.

## STS2 · PROVED · Exact swap including the sea

Add three initially empty fermionic dots with free energy zero relative to the Fermi level. Write v_j for columns of V and d_j for dot annihilators. Use angular interaction in the free picture

    b(t) sum_j [d_j* a(v_j) + a(v_j)* d_j],
    b(t)=(π/12) sin²(πt/12),   0≤t≤12,

and zero elsewhere. CAR annihilators are bounded with norm equal to the mode norm, from the anticommutator upper bound and the one-mode occupation projection. The generator is bounded self-adjoint. The three even exchange terms commute on disjoint pairs, each with eigenvalues 0,±1 on its two-mode Fock space. The area π/2 rotates d_j to −i a(v_j) by the two-dimensional Heisenberg equation. The final dot counts commute and have exactly the incoming joint occupation law. This finite CAR calculation applies to the infinite sea without a many-body determinant limit. In particular no assumption of independent Bernoulli outcomes or quasifreeness of the mixed injection is needed.

In the lab move the profiles χU G^(−1/2) by free translation x↦x−t before compression. This uses spatial span 68 over the pulse. The precompression column operator norm is ≤1/(1−ε), and the derivative under translation has norm ≤(3+π/8)/(1−ε) by the product rule and energy support [0,3] before cutoff. Thus translation is norm differentiable. For any three-column coupling the many-body exchange norm is bounded by three times its operator norm by singular-value decomposition. The actual compressed peak is ≤πW/4. A conservative precompression peak is πW/[4(1−ε)] and the lab slew bound is

    3 W²/ℏ [π²/144 + (π/12)(3+π/8)]/(1−ε).

This assumes coherent tunnelling from each extended profile into one dot, not a point contact. There is no claim that spatial shortening alone reverses SGC3.

## STS3 · PROVED · Full disk risk from a single fixed setting

Let D be the diagonal matrix of the three reporting roots. The actual mean is affine b₀+M(Re z,Im z) in real coordinates. Its sea term tr(D V* S V) is constant. With H=U*V, the signal observable in U coordinates is H D H*, within 0.074 of D in norm by contraction and STS1. Pairing against any trace-one state costs at most that amount in complex modulus. By antipodal subtraction ||M−I/2||<0.074, so the least singular value exceeds 0.426. This establishes identifiability despite sea contamination.

Use independent fresh trials, trusted cardinal disk preparations and a stable response. With m=6250 take 3m copies per cardinal point and 4m unknown copies, all at the same setting. Fit the two-vector offset by averaging the four reference means and matrix columns by antipodal half differences. Report zero if fitted least singular value is below 0.30. Otherwise invert the offset-subtracted unknown mean and project to the disk.

Each vector sample has total variance at most one. The prediction residual at true x=(Re z,Im z) uses weights 1/4±x_i/2 on reference means, with squared sum ≤3/4. Independence gives unconditional expected squared residual ≤1/(4m)+(3/4)/(3m)=1/(2m). On inversion the squared error is bounded by residual squared divided by 0.30². Each of four matrix entries is a weighted sum of independent real coordinates bounded in [−1,1] with squared weights summing to 1/(6m). The centered log moment generating function is bounded by half the squared argument for each coordinate since its tilted variance is at most one. Thus the probability any entry error exceeds 1/20 is ≤8 exp(−3m/400). Otherwise the fitted singular value exceeds 0.326. No conditioning on successful fits is needed. Fallback costs at most one, so worst expected disk loss is bounded by

    1/(2m·0.30²)+8 exp(−3m/400) < 0.0009.

Indeed the first term is 1/1125 and exp(46)>10^6 by exp(7)>1000 as checked in 837. All 100000 incident electrons count, including 75000 references. This is a risk upper bound, not an observed error.

## Limits and next dependency

The ideal untruncated experiment already reads the disk entirely within the signal span. The bound demonstrates survival of selective coherent capture on a common sea, not amplification by the sea. EDG2's separate one-particle marginal laws remain blind. This does not bound many-body time coincidences. The full grating and this device use different interaction algebras, pointer resources and durations. Empty resonant dots, phase-locked extended tunnel contacts, exact dispersion, known Gram compensation, fresh seas and reliable resets are assumptions. OPEN · Replace coherent extended contacts by causal point coupling or quantify the resources needed to synthesize them. Compare against all matched signal-span controls before asserting an advantage.
