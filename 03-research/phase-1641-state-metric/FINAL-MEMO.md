# CLOSED · Radial metric and network deficit
## Record check
[Screen](bibliography/). Reopen [1640 B](../phase-1640-network-overlap/FINAL-MEMO.md). Center grid and all-coordinate cost selected during proof. Priority OPEN.

## SM1641A · PROVED · State-dependent shared-record law
Use the affine quartet experiment of [1629 A](../phase-1629-storage-information/FINAL-MEMO.md) conditional on vacuum and survival. For each unordered cell c=(p,q) use real vector θ_c of real and imaginary parts of M_pq divided by √(m_p m_q), omitting imaginary parts on diagonal. Set m=(1,2,1), α=max ||θ_c||<1. The ambient parameter remains Frobenius orthonormal, with off-diagonal coordinates √2 times the real and imaginary parts. Define J_c=I−θ_c θ_cᵀ. This contracts radial score components. Let I_J be the expected sum of (W score)_cᵀ J_c (W score)_c, W as in 1629.

For an outcome of positive null mass write P=128 times that mass, a_c=w_c/P. The remaining mass fraction 1−Σa_c is insensitive. In the cell let v_c be the w_y-weighted mean of the complex coherences divided by w_y, conjugating reversed orientations and taking just the real part on diagonal. Choose the imaginary convention so the probability multiplier is
    1+b = 1+Σ a_c l_c,     l_c=θ_c·v_c.
This follows by tracing each complementary block, whose two null diagonal entries are 1/256 and whose upper entry is θ in complex form divided by 256. Set zero vectors for empty cells. Thus ||v_c||≤1, Σ_out P a_c v_c=0 by completeness, and the weighted gradient of b in cell c is √d_c a_c v_c, with d_c as in 1629. Consequently
    128 I_J = Σ_out P Σ_c d_c a_c² (||v_c||²−l_c²)/(1+b).

Suppress the cell suffix and put b=a l+(1−a)y with |y|≤α. For a=1 take y=0. The exact residual is
    (1−l)(1+b)−a(||v||²−l²)
       = a(1−||v||²)+(1−a)(1−l)(1+y).
After division by 1+b this is at least f(α)(1−a||v||²), f(x)=(1−x)²/(1+x). Multiply by P d_c a and sum. The linear terms cancel, Σ P d_c a=15, and the remaining comparison is exactly the null deficit G for this same measurement. Hence
    128 I_J ≤ 15−f(α)G.
For a fixed passive circuit with K=8 use G≥g=726/3125 by 1640 A. The bound holds conditionally on any classical history, even if settings vary by train. The ideal cell quadratures attain 15 since every contributing outcome has a=1 and unit v. Thus strict metric separation holds throughout α<1 at the same state, without a small-center assumption. No boundary claim is made. This is a weighted scalar information statement, not a matrix ordering or a finite-risk ratio.

## SM1641B · PROVED · Euclidean transfer
For the original weighted squared score I, use ||v||²−l²≥(1−||θ||²)||v||² cellwise. Divide each residual by 1−||θ||² before summation. The nonnegative deficit terms can only increase. Counting multiplicities of strings gives
    128 I ≤ C(M)=Σ_c D_c/(1−||θ_c||²)−g f(α),
where D_c=1 on each diagonal and 4 on each off-diagonal. This is a state-by-state upper bound, including a quadratic rather than linear increase in the unrestricted part near zero.

Use the raw channel, fixed network class, t=.95 and known bath of [1638](../phase-1638-global-risk/FINAL-MEMO.md). Conditional on the global noise vacuum, classical score energies add by conditional centering and multiply by survival t⁸. For the cube prior there with center cI and half-width a=c/30, the two outer radii are ≤x=c+a, the middle ≤x/2 and the three other radii ≤a by orthonormal scaling. The physical frame construction of 1637 A holds up to c=1/6 since the density is bounded by 6c. Replace the information numerator in 1638 B by
    C_box=2/(1−x²)+1/(1−x²/4)+12/(1−a²)−g f(x).
The resulting scaled lower bound is (1−16nr)225/(t⁸ C_box/128+270/(na²)). The joint upper U is unchanged.

## SM1641C · NO-GO · Integrated curvature cost
Even integrating C(M) exactly over any regular prior with vanishing boundary terms cannot certify separation at n=25000 by this pairing and U. Write X_j for the nine Frobenius coordinates and J_j for their prior score second moments. Integration by parts gives E X_j² J_j≥1 (product of moments). Expanding 1/(1−u)≥1+u and using f≤1 gives
    E C(M) + λ Σ W_jj² J_j ≥ 15−g + 2√λ Σ W_jj √k_j,
where λ=128/(nt⁸) and k_j are the coefficients of Σ D_c ||θ_c||². These are 1,1/4,1 on the diagonals and 2/(m_p m_q) per off-diagonal coordinate. The sum is 21/2+4√2. The bound follows by scalar arithmetic-geometric mean for each coordinate, without assuming independence. Infinite costs cannot help. To exceed U≥1920/t⁸ the left side would need to be below 15 even ignoring vacuum loss. Thus a gap above 2.83 would be necessary in this particular certificate. The single outer coordinate alone was inconclusive. Already the two outer coordinates rule out the present g. This obstruction concerns a method of comparison, not the physical existence of a gain.

## SM1641D · NUMERICAL · Scope
[Exact sweep](experiments/local.txt). At c=.12 and n=10¹¹ the scaled joint upper is 2894.093 and the passive lower is 2911.711. The budget still fails. Scalar residual grid checks supplement the algebra. Next test a common state-dependent loss comparison using the same prior on both sides so that prior uncertainty is not charged only to the passive bound. Full-body finite-budget risk, hardware and priority remain OPEN.
