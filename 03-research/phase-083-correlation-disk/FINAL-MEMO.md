# CLOSED · Two invisible correlation coordinates on four electron rails

## Record check

[Design](DESIGN.md), [prior art](bibliography/), [FR1–4](../phase-081-four-rail-correlation/FINAL-MEMO.md), [AR1](../phase-082-adaptive-rails/FINAL-MEMO.md). The qubit information geometry has precedents. The receiver comparison here is conditional on a specified family of preparations and two occupation outputs per shot.

## CD1 · PROVED · Model, equivalence classes and accessible Fisher region

Above the sharp sea use four complex orthonormal positive-band rails e_j and the six-dimensional two-electron space E. Put

    H(phi) = c(exp(i phi)e_1) c(e_2) c(e_3) c(e_4) restricted to E,
    X = H(0),  Y = H(pi/2),  H(phi) = X cos phi + Y sin phi.
    rho_t = (I_E + t_1 X + t_2 Y)/6,   ||t|| <= 1.

Each product complements occupations up to phase and preserves E. The two products anticommute by the Majorana relations and square to identity. Both are traceless. Thus the disk is precisely the positive domain. Diagonalize X and use Y to pair its three positive basis vectors with an orthonormal negative basis. The result is a planar qubit tensored with I_3/3. In particular the one-body density remains I/2 for all t, since both products connect only complements. The signal is continuous even though each individual parity is binary. Every direction n=(cos phi,sin phi) can be read by two Majorana counters with negative product H(phi). The resulting sign mean is n dot t. A list of directions identifies t exactly up to the kernel of the row matrix intersected with the disk. Two nonparallel directions suffice. A single fixed sign cannot identify an open disk. This does not address minimum settings for general multi-outcome POVMs.

On the open disk put C=I_2-t t^T. For arbitrary one-copy POVMs, the exact local Fisher region is

    F >= 0,   tr(C F) <= 1.

To prove inclusion, trace out the fixed multiplicity and exterior in the measurement. Each probability has form w(1+b dot t) with ||b||<=1, sum w=1 and sum w b=0, by positivity of the qubit effects. Continuous outcomes use their matrix densities relative to half the trace measure. Each Fisher contribution has C-trace w(||b||²-(b dot t)²)/(1+b dot t) <= w(1-b dot t). Summing gives the bound. Conversely a paired direction yields F=n n^T/(n^T C n). Under conjugation by the positive square root of C these are all rank-one unit projections. Spectral decomposition, recorded random settings and discarding realize the whole region pointwise. This is a local design statement. The finite experiment below uses no knowledge of t.

### Holevo comparison

For positive cost W, the single-copy-model Holevo functional is the infimum over centered Hermitian locally unbiased operators T_i of tr(W Re Z) plus the trace norm of W^(1/2) Im Z W^(1/2), Z_ij=Tr rho_t T_i T_j. Local unbiasedness means Tr (partial_j rho_t) T_i = delta_ij. On the reduced model the pair X-t_1 I, Y-t_2 I is feasible, has real Gram C and zero imaginary part by anticommutation and Tr rho_t XY=0. Any difference from this pair is orthogonal to both centered operators in the real state inner product, since the symmetrized product of rho_t with H_i-t_i I equals sum_j C_ij partial_j rho_t, H_i=X,Y. Thus Re Z >= C for every feasible pair, and the Holevo value is tr(W C). The same identities hold with the fixed independent factors included. This evaluates the bound, without assuming a collective electronics implementation.

For separate-copy regular locally unbiased inference the optimized inverse-Fisher cost per copy is (tr sqrt(C^(1/2) W C^(1/2)))². Indeed put L=C^(1/2) F C^(1/2) and D=C^(1/2) W C^(1/2). Hilbert–Schmidt Cauchy–Schwarz gives (tr sqrt D)² <= tr L tr(D L^(-1)), with equality at L proportional to sqrt D and tr L=1. At t=0 and W=I the two costs are 2 and 4. No claim of a simultaneous single-copy saturation of the Holevo value follows.

## CD2 · PROVED · Adaptive passive comparison

For each projected two-rail Slater z of AR1 put b=(<z,Xz>,<z,Yz>). Its norm is at most one by the spectral norm of every H(phi). The conditional parity simulator carries through verbatim with t h replaced by b dot t, since each one-body kernel is unchanged. Its informative event has probability (1+b dot t)/3. Thus each two-step passive record is a randomized postprocessing of rank-one experiments with Fisher matrices

    b b^T / [(1+b dot t)(2-b dot t)].

All unit b are attained by rotating the first rail of the FR2 extremizers, because H(phi) is the number-phase conjugate of X. Interior b are mixtures of antipodal directions with the randomization forgotten. Thus the downward frontier under positive linear costs is exactly that of mixtures of unit-direction experiments. No simultaneous comparison between incompatible settings is assumed. In particular at zero the passive trace cap is 1/2, with equal-axis allocation attaining inverse-Fisher cost 8 at unit weight. Everywhere in the open disk,

    tr F_pass <= 1/[(1-||t||)(2+||t||)].

Between-shot adaptation preserves the summed bound by orthogonality of conditional scores. Within-shot feedback has exactly the two-step meaning of AR1. Three counts need not obey this inequality.

## CD3 · PROVED · Finite window with no quadrature mixing

Use the real spectral half-sine rails and centred aperture of FR3. Let J be the column map, Q the time gate, R=I-J* Q J, and write W_b for the width of each of the four bands in Hz. For W_b T>=30, tr R <= 4/(W_b T)². Set alpha²=1-4/(W_b T)². Start with the four columns

    G_0 = alpha Q J (I-R)^(-1).

They have J*G_0=alpha I and Gram alpha² (I-R)^(-1)<=I. Choose four orthonormal time-supported columns U with real spectra perpendicular to QJ. These exist because the subspace of conjugate-reflection symmetric time functions on the interval is infinite dimensional over the reals, and inner products there are real. Then

    G = G_0 + U sqrt(I-G_0*G_0)

has orthonormal columns with real spectra and J*G=alpha I. This equalization prevents a phase rotation on the first gate from rotating multiple signal rails.

Use c(exp(i phi)G_1) and the three remaining real columns. Their signal parts are alpha times the intended directions. The exterior parts are mutually real-orthogonal in the Majorana inner product, with possible antisymmetric contractions only involving the first column since the sea projector is real in frequency. A four-field exterior Pfaffian vanishes because two disjoint such pairs are impossible. Terms with two exterior fields vanish because the remaining two distinct signal Majoranas have zero contraction by the half-filled signal kernel. Odd terms vanish by parity. Therefore the negative product sign has exact mean

    v n dot t,    v = alpha^4 >= (1-4/900)² > 0.99.

Its two-axis Fisher matrix for recorded equal allocations is diagonal with entries v²/[2(1-v² t_i²)]. This uses the product alone, irrespective of bias in the individual counts. Real spectral symmetry and fixed phase calibration are model inputs. No rise-time feasibility is inferred.

## CD4 · CONDITIONAL · Two-coordinate minimax separation including endpoint shots

Assume independent shots with stable sign means a_i+v_i t_i in the two settings, v_i>=0.99, and known absence of cross-talk. This includes CD3. Assume known endpoint preparations ±e_i in parameter space, and restrict the unknown to the square [-1/8,1/8]². Risk is mean squared Euclidean error. Give each coordinate 40000 unknown shots and 5000 shots at each of its two endpoints, totaling 100000. Project each empirical endpoint pair onto the feasible square [-1,1]² intersected with upper minus lower >=1.98, invert its affine interpolation and clip to the unknown interval. By FR4's Euclidean projection argument the sum of squared endpoint errors in expectation is at most 2(1-0.99²)/5000 per axis. Independence from the unknown shots gives the uniform joint bound

    2 [1/40000 + (1+1/64)(1-0.99²)/5000] / 0.99² < 60/1000000.

Allow every two-step passive strategy 100000 unknown shots and free calibration. Use independent densities 8 cos²(4 pi t_i) on the two intervals. Since ||t||<=sqrt(2)/8<9/50, CD2 bounds total data information trace by 100000/[(1-9/50)(2+9/50)]. Integration by parts on each coordinate gives expected dot product of estimation error with joint prior-data score equal to two. The prior contributes 128 pi² to expected squared score and the data cross term vanishes by conditional centering. Boundedness on the square and clipping justify integration as in FR4. Cauchy–Schwarz therefore bounds passive worst risk below by

    4 / [100000/((1-9/50)(2+9/50)) + 128 pi²] > 69/1000000.

Thus both rates are of order 1/N under proportional budgets. For the paired lower rate replace CD2 by CD1 with tr F <= 1/(1-||t||²) and repeat the same prior argument. For passive achievability on the full line use two axis settings, estimating each coordinate by three times the observed parity frequency minus one. On a finite window of CD3 the two projected signal modes are attenuated by alpha with fixed independent exterior. The joint occupation probability changes by alpha^4 t_i/6 relative to its baseline for the positive extremizer because only the four-signal term changes. Inverting with known transfer or independent endpoint means at nonzero slope yields the same rate by bounded variances and slope-constrained projection. The finite-sample inequalities above compare bounds and do not assert exact minimax constants.

## CD5 · NO-GO · Unknown angular reference

If every setting phi is shifted by an unknown common angle beta, the sign laws depend only on the rotated coordinate R(-beta)t. In the disk, simultaneously rotating t and increasing beta by the same amount preserves all adaptive sign histories by induction. Two independent directions recover exactly that rotated vector at known positive v. For an unrestricted phase nuisance the equivalence classes of t are circles, with the origin a singleton. Endpoint calibration along each nominal axis alone sees cos beta and leaves the sign of sin beta unresolved. Thus CD4 cannot self-certify its absence-of-cross-talk assumption. Next price a full affine calibration, including reference rotation and nuisance drift, and test the paired gate against physical constraints.
