# CLOSED · Recovering a disk without aligning the coincidence plane
## Record check
[Coverage](bibliography/). Reopen [1582 C](../phase-1582-orbital-width/FINAL-MEMO.md) with an unknown fixed real plane P. Use the [1581](../phase-1581-orbital-visibility/FINAL-MEMO.md) passive control model. The trine, orientation repair, split product and risk constants are post-design. Priority OPEN.

## BF1583A · PROVED · Simultaneous tensor frame
Write A=q(P−I/3) on six real coordinates, q in [.8,1]. In the 20-dimensional symmetric traceless space V use Frobenius inner products. An ordered orthonormal pair u,v defines

    L=uuᵀ+vvᵀ−I/3, D=uuᵀ−vvᵀ, F=uvᵀ+vuᵀ.

Select two disjoint coordinate pairs i<j and k<l in lexicographic pair order. Use u=(e_i±e_j)/√2 and v=±(e_k±e_l)/√2 with independent signs. There are 45 choices of supports and eight sign choices. Rotate each frame in its plane through θ/2 for θ=0,2π/3,4π/3, giving Dθ=D cos θ+F sin θ and Fθ=F cos θ−D sin θ. Each frame extends to SO(6) and hence has a passive lift. By 1582 A the binary mean is

    μ + ⟨A,L⟩/16 + ⟨xA,Dθ⟩/8 + ⟨yA,Fθ⟩/8 + δ,

with μ=c−q/48 and arbitrary fixed errors |δ|≤.001. Average uniformly. All three features are centered. Their second moment operators are I/15,I/10,I/10 with every cross moment zero. Indeed trine averaging kills the last two means and pilot cross terms, and reversing v kills the residual antisymmetric cross term. For L and the average of the D,F squares, signed permutation invariance follows from uniform supports and relative signs (block exchange changes only the sign of D up to frame signs). Sign averaging separates off-diagonal entries and permutations equalize them. On diagonal vectors permutation invariance gives constant diagonal and constant off-diagonal entries in the moment matrix, scalar on the traceless part. L has squared diagonal and total norms 1/3 and 4/3. For D,F the corresponding averages are 1/2 and 2. Dividing diagonal and remaining energies by 5 and 15 proves the claims.

An initial 180-frame construction omitting the outer sign of v failed the exact cross-moment assertion. In particular test D against the diagonal (5,−1,−1,−1,−1,−1) and F against the symmetric edge 13. Surviving positive contributions arise when indices 1,3 are the leading indices of their two pairs. Restoring both orientations cancels this alias.

## BF1583B · PROVED · Linear conditioning and exact recovery
In a balanced block average the click times 240L, 80Dθ, 80Fθ respectively. The means are B=A+a and C=(xA,yA)+b, with ||a||≤√3840 ε and ||b||≤√1280 ε by Cauchy–Schwarz and A, ε=.001. In fact the joint signal frame gives √640 ε, but the separate bound suffices. Independent binary observations give joint covariance bounded in Loewner order by diag(960 I,160 I,160 I) divided by block size, using variance ≤1/4. At zero error the pilot identifies A, and contraction against A divided by its squared norm recovers both coordinates. Thus exact population inversion needs no prealignment.

For the enlarged linear regression treating the three tensors as independent unknowns these variance constants are optimal in worst direction per block of coefficients under homoscedastic variance 1/4. For any design the squared feature lengths after scaling are fixed, giving trace per observation 1/192 for the pilot and 1/32 for each signal. A unit direction has information before variance weighting at most one twentieth of that trace. Even with all other coefficients known, Cauchy–Schwarz on unbiased linear weights forces variance at least the stated constant over sample size. This does not prove optimal disk risk on the nonlinear model.

## BF1583C · PROVED · Finite risk
Use 92 independent repetitions at each of 1080 settings, n=99360, assigning 46 to each independent half. Denote estimates by B_i,C_i. Estimate the disk by projecting

    (C₁ᵀ B₂+C₂ᵀ B₁)/(2k),    k=82/75,

onto the unit disk. No gain or orientation data are supplied. The numerator after averaging has expectation Cᵀ B. The midpoint of ||A||²=4q²/3 is k and its half-width is 6/25. With r=1.155, a₀=.062, b₀=.036 bounding ||A||,||a||,||b||, the deviation of this expectation from k z is at most 6/25+r(a₀+b₀)+a₀b₀.

The sum of linear noise variances is bounded by [960(r+b₀)²+320(r+a₀)²]/n using the joint covariance bound and independence of halves. Products of centered errors from opposite halves are orthogonal to the linear terms. Each coordinate of each ordered product has second moment at most 20·1920·320/n² by tracing the product of covariance matrices. Convexity bounds the averaged product without assuming independence between the two orders. Thus add twice that bound to linear variance, add squared bias and divide by k². Projection cannot increase loss. The result is below .124. This fixed shrinkage rule need not be consistent. At zero error replacing k by max(.8,⟨B₁,B₂⟩) gives consistency by the covariance bounds and bounded convergence in probability.

The occupied finite-window example of 1582 C admits an unknown fixed lossless rail rotation before the same two counters, preserving q and rotating the plane. The controls require up to 1080 setups costing at most 1080T by 1582 C on stored inputs, grouping repeats before switching. No sorter or storage fidelity is certified. Fresh trials and a fixed response matter: a bath copying the chosen setting in 1581 D escapes the guarantee. The .124 and aligned .0154 bounds do not establish a necessary penalty for blindness.

## BF1583D · NUMERICAL · Controls
[Exact checks](checks/local.py) evaluate 1200 coordinate identities in an unnormalized basis and the [risk](experiments/local.txt). Next test whether blindness causes an unavoidable information penalty against an aligned oracle under matched resources. All gates OPEN.
