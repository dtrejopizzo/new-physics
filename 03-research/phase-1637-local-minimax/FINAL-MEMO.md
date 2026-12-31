# CLOSED · Local worst risk with arbitrary bias
## Record check
[Search](bibliography/). Extend [1629 D](../phase-1629-storage-information/FINAL-MEMO.md) to worst risk on a ball, using [1636](../phase-1636-raw-stream/FINAL-MEMO.md) unchanged with K=8, t=.95 and n=25000. Both sides know the parameter set and channel. Radius sweep and frame construction post-design. Priority OPEN.

## LM1637A · PROVED · Physical ball
Use 0<c≤.002, h=c/10. Every Hermitian M=cI+X with Frobenius norm of X at most h is attainable. Draw z=(√u,exp(iφ)√(1−u)) with uniform u on [0,1] and independent uniform phase. Write P for the rank-one projector of its normalized symmetric square. Then E P=I/3. The real frame F(Y)=E P tr(PY) has smallest eigenvalue 1/30. Indeed phase integration separates diagonals, first and second harmonics. In orthonormal coordinates the diagonal block times 30 has rows (6,3,1),(3,4,3),(1,3,6), with eigenvalues 10,5,1. Each real or imaginary first harmonic gives rows (3,2),(2,3), and each second harmonic gives 1. These entries follow by integrating u^a(1−u)^b to a!b!/(a+b+1)! by parts.
Weight this law by 3c+tr(P F⁻¹X), nonnegative by 30h≤3c and at most 6c. Put leftover probability at zero. Its moment is M. Thus the ball includes all nine directions, with independent draws per train.

## LM1637B · PROVED · Risk sandwich
Use squared Frobenius loss. Write U for the upper bound of 1636 C. Shrink the centered unbiased receiver estimate toward cI with weight h²/(U+h²) on the estimate. Its worst risk is at most
    h² − h⁴/(U+h²)
by the zero cross term. The constant center alone costs h².

For the passive lower bound take X=±h e_j with total axis probability W_jj/15 split evenly, W as in 1629 A. All estimators are allowed. At center the weighted score energy is at most
    H=n[(15−1/44)t⁸+27ε]/[128(1−c)].
Indeed in the vacuum block each conditional setting has the same probability derivatives as at zero by linearity, and probabilities at least 1−c times their null values by the two-word blocks of 1627 A. Apply 1636 B and conditional score orthogonality. Reveal the thermal flag for the bound. Its other block allows a collective measurement, covered by the following source estimate.

Write ρ for one center input and D for its unit directional derivative. Relative to the normalized identity on the 256 words, the center perturbation has norm ≤c and the derivative norm ≤1 by the complementary blocks. The normalized trace of the squared relative-to-null derivative is 1/128 since the ordered multiplicities m_p m_q cancel the squared factors 1/(m_p m_q) and each word pair occurs twice. Thus tr(Dρ⁻¹D)≤1/[128(1−c)]. For a Hermitian perturbation B of a full-rank input R, the sum of squared outcome derivatives divided by center probabilities is ≤tr(B R⁻¹B) by Hilbert–Schmidt Cauchy applied to E^½ R^½ and E^½ B R^−½ for each effect E. The same bound holds by finite partitions for general records. Pull the entire measurement back to the source. In the product expansion distinct derivative subsets are orthogonal in this quadratic form because tr D=0. The first order therefore costs at most s=n/[128(1−c)] per direction, giving the claimed 27 term.

Let L± be likelihood ratios to center on an axis. The odd difference (L+−L−)/(2h) differs from the center score by L² norm squared at most
    Σ odd k≥3 s^k h^(2k−2)/k! ≤ s³ h⁴
by subset orthogonality and sh²≤1. Thus the W-weighted vector remainder has L² norm ≤d=16000h² since 27s³≤16000². Each even average (L++L−)/2 is ≥b=1−(n/2)(h/(1−c))². Indeed conjugate by the inverse square root of the product center. In the tensor eigenbasis of the relative derivative the two products have factors 1±hλ with |λ|≤1/(1−c). Arithmetic-geometric mean followed by Bernoulli gives b before any measurement.

The prior predictive ratio is therefore ≥b. The posterior displacement is h²/15 times the weighted odd difference vector divided by that ratio. Integrating its square against the predictive law bounds Bayes improvement by h⁴(H+90d+d²)/(225b), using √H≤45. Subtract this from h² for a passive minimax lower bound. The prior only witnesses the lower bound. The upper bound covers the entire ball.

## LM1637C · NUMERICAL · Scale
[Exact sweep](experiments/local.txt). At c=.001 the worst-risk gap is at least 330 times 10⁻²¹. Joint guaranteed reduction relative to constant risk is only about 8.64 times 10⁻⁸. At c=.0015 the certificate fails to separate. This is a local ordering with ideal joint readout and fixed passive networks within trains. Full-body minimax and practical gain remain OPEN. Next seek a global comparison using the geometry of attainable moments and state-dependent risk, avoiding further small-radius tuning.
