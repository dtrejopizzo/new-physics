# CLOSED · A paid continuous reference for three noisy bits
## Record check
[Screen](bibliography/). Reopen [1761 D](../phase-1761-gaussian-memory/FINAL-MEMO.md) with independent bit attenuation and finite risk. The block length, weights and tolerances were selected during analysis. Continuous rotation calibration was added after the discrete test. No experimental fits.

## CR1762A · PROVED · Finite experiment and benchmark
Use the [1755 A](../phase-1755-drift-risk/FINAL-MEMO.md) isotropic disk prior with R=.1, k=100, coordinate second, fourth and sixth moments m2,m4,m6 as in its B. Its integrated squared Euclidean risk lower bound L for any ideal adaptive disjoint pairs with 100000 inputs exceeds 22964 × 10^−9. Give them known axes. The register has the [1760 A](../phase-1760-loss-clock/FINAL-MEMO.md) continuum at η=.8 with independent preparations. Allow constant hit probability Q in [p,q]=[.7999,.8001], contraction U in [u,1]=[.99999,1], including that aperture. Let θ denote the two unknown coordinates in device axes. The unknown orthogonal frame is fixed across standards and data. Allow direct X or Y sign measurements on standards in device coordinates, zero on misses.

Take M independent blocks of n=250 for each of two orientations, interchanging direct and meter coordinates. Use the 1761 D binary labeling and amplitudes a_j, but cos h=c=624/625. Bit i experiences independent computational-basis dephasing with block coherence v_i≥v, constant across blocks, commuting with all drives. Thus the kth harmonic overlap lies between r_k(v)=Σ_j a_j a_{j+k} v^popcount(j XOR (j+k)) and r_k(1) by entrywise multiplication. The 16-outcome readout gives both harmonics exactly. Reset between blocks. Retain perfect charge and sign reports and known gate angles.

For each coordinate sum all direct signs (miss zero) and 19 times the sum of sin φ in the opposite orientation, divide by Z=88000. Transform the resulting vector back using the estimated frame, then project onto the radius R disk. No fitted visibility or exact capture value enters the estimator.

## CR1762B · PROVED · Unprojected risk bound
For one device coordinate x, the direct sum in a block has mean slope nQU Σ a_j² cos((2j−7)h) between npuC and nq, C as in the [check](checks/local.py) by the sine multiple-angle bound. Conditional on the meter eigenlabel the signs are independent. The common conditional mean contributes variance at most n²q²[49(1−c)]² x² by the range of cosines. Thus integrated variance is at most V=nq+n²q²[49(1−c)]²m2.

For the same coordinate in the other orientation, the kth phase moment equals the attenuated overlap times
    (1−Q(1−cos(kh))+iQU x sin(kh))^n.
This follows by tracing the independent X signs including misses. Define A=1−q(1−c), B=1−2q sin²h. Let s,t bracket sin h as in the replay. For x≠0 the sine mean divided by x is between
    low(1−H x²) and high,
    low=r₁(v)npu s A^(n−1), high=r₁(1)nq t (1−p(1−c))^(n−1), H=(nqt/A)²/6.
Indeed the imaginary binomial terms alternate with decreasing magnitudes since successive ratios are at most H R²<1. The first omitted correction relative to the leading term is ≤H x². For the second harmonic the real terms starting at degree two decrease by the checked ratio (2cnqtR/B)²/12. Thus using sin²φ=(1−cos 2φ)/2 and subtracting the squared mean, integrated variance is ≤
    T=(1−r₂(v)B^n)/2 + r₂(1)(1−2p sin²h)^n (2cnqt/B)² m2/4 − low²(m2−2H m4).
The estimates use independent orientations for each coordinate. No independence of the two coordinates is needed.

Write G=M(nq+19 high)/Z<1, d=Z−M(npuC+19 low), b=19 M low H. The conditional mean gain per coordinate is between zero and G. Its absolute bias is ≤(d|x|+b|x|³)/Z. Thus unprojected risk with known frame is at most
    2[M(V+19²T)+d²m2+2db m4+b²m6]/Z².
Projection after correction can only help.

## CR1762C · PROVED · Paid frame calibration
Discrete design: M=199 leaves 500 slots. For each of the two positive laboratory axis standards measure each device axis on 125 separate inputs. Select the signed axis with greatest sample correlation for each standard, falling back to an arbitrary signed permutation on conflicts. Under an unknown signed permutation the true mean exceeds either signed wrong-axis mean by at least .79. For a comparison of two independent bounded means Hoeffding gives exp(−125·.79²/4), and comparing against the opposite correct axis is even easier. A union bound over six comparisons gives the pilot error used in the replay. For completeness the exponential estimate follows because the second derivative of log moment generating function is tilted variance ≤range²/4, integrated twice then optimized by Markov's inequality. Add 4R² times failure probability by projection.

Continuous design: M=198 leaves 1000 slots. Assume any proper rotation. Measure the first standard N=500 times per device axis. Its two sample means have expectation ρe, e the true first unit vector and ρ=QU≥a=pu. Use their direction as first column (arbitrary at zero), completing by positive orientation. Write the error divided by ρ in parallel and perpendicular components X,Y. On X²+Y²≤1/4 the directional loss satisfies
    1−cos δ ≤ Y²/[2(1+X)²] ≤ Y²/2−XY²+4X²Y²
since (3+2X)/(1+X)²≤8 there. The polynomial is nonnegative everywhere. Outside add twice the union bound 4 exp(−Na²/16) by testing both original coordinates at a/(2√2).

The noise components before rotation are independent centered averages with variances ≤q/N. Hence E Y²≤q/(Na²). Only same-coordinate centered cubes survive in E XY², each bounded by 8/N² before rescaling, giving 16/(N²a³). Bound 4X²Y² by the fourth power of the noise norm. Expanding each independent sample average gives fourth moment ≤3q²/N²+16/N³ before rescaling, hence the norm bound (8q²+32/N)/(N²a⁴). Together these give the replay's angle bound, replacing exp(−x) by (1+x/m)^−m.

The cross matrix between the unprojected estimate and θ averaged over the isotropic prior is diagonal because each coordinate mean depends only on its own coordinate. Its trace is ≤2Gm2. Therefore rotating back with independent angular error increases integrated risk by at most 4Gm2 E(1−cos δ), directly expanding the square. This avoids attributing a first-order bias to a fixed unknown frame.

## CR1762D · NUMERICAL · Decision
[Exact rational replay](experiments/local.txt) lists M, minimum bit coherence in thousandths, risk upper ceiling and pair lower floor in units 10^−9. The signed permutation design crosses at v=.990 in the tested grid, while .980 overlaps. With arbitrary fixed proper rotation, v=.997 gives risk <22917 × 10^−9, below the ideal pair lower bound >22964 × 10^−9. At .995 the bounds overlap. These are sufficient conditions, not minimum lifetimes. Both designs spend exactly 100000 slots. OPEN — time-varying frames, measurement error, bit performance during gates and realistic storage. No universal comparison to signal-only collective strategies or priority claim.
