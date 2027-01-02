# Two incident coherences with an unknown continuum bath
## Record check
[Search](bibliography/), [injection](../phase-2634-packet-windows/LAW.md), [precision](../phase-2638-packet-tangents/LAW.md). Unlike [2646](../phase-2646-passive-tilt/LAW.md), freeze both ports and price off shots. Design refinement before calculations: realize the background state directly by perturbing occupation outside the band instead of a replacement channel. Blank means source off.

## MP2718A · CONDITIONAL · Resources
Use independent gauge invariant quasifree backgrounds on the chiral line, no downstream interaction, positive incident band B and two fixed smooth unit time modes inside the aperture, translates by D>0 with disjoint supports. Only their CAR algebra reaches either receiver. Initially take occupation b strictly between zero and one on the line (ideal white reservoir, no finite total energy assumption). Work locally at zero signal and zero bath perturbation. N includes fraction a signal accepted additions and 1−a off, 0<a<1. Compare arbitrary collective access with separate passive rotations and occupation readout, allowing classical feedback. Cost is N times trace covariance for locally unbiased estimation of two real incident coherences with zero nuisance derivative.

## MP2718B · PROVED · Independent bath and packet controls
Let T map band wavefunctions to the two overlaps with the time modes by unitary Fourier transformation. On smooth compactly supported band inputs it is onto: a vanishing linear combination of the two Fourier profiles on B vanishes everywhere by analyticity, contradicting orthogonality unless trivial. Pick two smooth right inverse columns, scale by common t>0 small so their Gram H is strictly below I. Add columns in their orthogonal complement inside the smooth kernel with Gram I−H (orthonormalize two there and multiply by its square root). This gives an isometry U with TU=tI and finite time second moments. Choose the moment budget to include the chart.

On an open bounded frequency interval outside B the two Fourier profiles differ by a phase exp(±iDν) in angular units. Real perturbations of occupancy therefore vary the common diagonal and two off-diagonal coordinates independently: integrate products of 1, cos(Dν), sin(Dν) against a smooth bump times the squared first profile. The Gram is positive definite by analytic independence. Invert it to realize compressed covariance C=bI+β₁X+β₂Y for standard Pauli X,Y, exactly for small β, keeping occupation in [0,1]. This also works with arbitrary additional invisible nuisance preserving C and band blocking. Blocking l=1−b remains fixed. For a nonwhite baseline one may alter occupation on a further disjoint interval by any small function annihilating those three moments.

## MP2718C · PROVED · Record
Inject U(I+θ₁X+θ₂Y)U*/2. Success l is parameter independent. Write h=lt². In the vacuum, single and double sectors the density blocks are

    1−tr K+p, K−pI, p
    K=C+H,  p=det C+tr(adj(C)H),

with H=h(I+θ₁X+θ₂Y)/2 on signal and zero off. Indeed for each pure component Wick expansion with the added creation and annihilation gives minors of C plus a rank-one update (bordered determinant with pivot l and cross overlaps lTf, using the CAR sign for insertion). Explicitly the extra double probability is C22 H11+C11 H22−C12 H21−C21 H12 before mixing, linear in the update, so averaging does not insert det H. Number symmetry and the one-body density then fix the remaining blocks.

At the center the single block is w_i I/2 with w₀=2b(1−b), w₁=w₀+h(1−2b) for off and signal. Both scalar sectors have zero derivative since all variations are traceless. The single block derivative is (du₁ X+du₂ Y)/2 in each arm's own coordinates u_off=2β, u_on=2β+hθ. Thus the target is their difference divided by h. All sectors have positive mass for t small.

## MP2718D · PROVED · Collective cost
Put B(a)=(w₁/a+w₀/(1−a))/h². The symmetric logarithmic derivatives for u are X/w_i,Y/w_i extended by zero, giving information I/w_i and zero mean commutator. The Holevo cost is 2B(a): real covariance is bounded below by projection onto these scores in the real symmetrized state inner product (derivative constraints fix the projection). Signed arm sample means of X,Y divided by h give the required influence operators, with zero imaginary covariance, hence zero extra trace norm term.

Here is direct asymptotic attainment. In each arm of n copies measure A=sum X with Gaussian Kraus density (2πs²)^(-1/4) exp(−(x−A)²/(4s²)), s=n^(1/4), then sum Y sharply. The nonselective map averages rotations exp(iqA) with q normal of variance 1/(4s²), by evaluating spectral matrix elements. Thus the second mean is attenuated by exp(−1/(2s²)), exactly correctable. The center state commutes with A, so second variance before correction is n w_i. First variance is n w_i+s². Divide corrected outcomes by n and difference as above. This realizes the trace limit without assuming collective controls are currently feasible.

## MP2718E · PROVED · Separate optimum
Each passive basis gives information vvᵀ/w_i for the planar projection v of its Bloch axis. Even arbitrary single-copy POVMs obey trace ≤1/w_i: compress each effect to c(I+v·σ) in the single sector, with sum c=1, norm of v at most one. Its probability is at least cw_i and derivative c times the planar projection. Conditional scores add in expected information by zero conditional means. In the two independent u coordinates the information is block diagonal even under feedback. For each block of n shots trace inverse is at least 4w_i/n by the arithmetic-harmonic inequality (singularity precludes local unbiasedness). Projecting estimators on classical scores and differencing gives cost ≥4B(a). Equal X,Y splits with sample means attain it asymptotically. With a single target axis the costs coincide at B(a), ruling out an intrinsic scalar penalty.

## MP2718F · PROVED · Paid allocation
Cauchy–Schwarz gives min B=(√w₁+√w₀)²/h² only at a=√w₁/(√w₁+√w₀). With no pilots the first derivatives confound θ and β, so the regular cost diverges. At b=1/2 optimal allocation is half and the two costs are 4/h² and 8/h². This separation survives equal calibration charges. It concerns two captured modes at a mixed center, neither all aperture modes nor global minimax reconstruction. It does not identify an interaction advantage.

## MP2718G · NUMERICAL · Control
[Rational checks](checks/) verify sector normalization, linear updates, attenuation-free cost ratios and allocation identities on examples. DERIVED for B–F, priority open.
