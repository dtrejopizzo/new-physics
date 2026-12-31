# CLOSED · Known independent spatial mixers
## Record check
[Screen](bibliography/). Reopen [1736 B–D](../phase-1736-paired-tail/FINAL-MEMO.md) by changing the optical ensemble and bounding second moments directly. Priority OPEN.

## RM1737A · PROVED · Typical full-record limit
Keep the n=2g aligned disk inputs, pair splitters, empty d and occupation pinching of [1730 A](../phase-1730-aligned-bank/FINAL-MEMO.md). Replace the four spatial Fourier layers by independent Haar U(g) matrices sampled once and made known. Neither transitive symmetry nor exact flatness is assumed. For fixed independent binary detection with probability a+tZ given ideal occupation Z, 0<t, 0≤a≤1−t, t<1, set
    μ=a+t/2, λ=t/(2√(μ(1−μ))), v=3t²/4+a(1−a)+(a+t)(1−a−t).
Then λ<1 by positive mean conditional variance. At x=y=0 the conditional full-word Fisher matrix satisfies
    J/n → t² I₂/(2v)
in probability and L¹ over optics. This averages information after conditioning, never the word law before computing information.

For measured plus and minus imbalances U,V the means are gtx,gty and central covariance gv I₂ by coordinate total conservation and independent detection. The projection of the x score onto linear centered bits is tU/v. Indeed each coordinate has identical one-bit means and identical covariances with U across rows: the ideal one-body matrices within that coordinate are scalar before mixing even under an ideal imbalance tilt, by independent identical gauge-invariant local groups. Conditional detector variance contributes equally within a coordinate. At center the plus totals have equal variances by sign symmetry and the minus totals have zero covariance with U by the same symmetry of the pre-mixing totals. Thus individual plus covariances are ±v/2, exactly matching derivatives ±t/2 after scaling. Exchange axes for y.

## RM1737B · PROVED · Sector masses
For k selected rows S let q_S be the squared minor mass on complete two-rail input sites for even k, allowing exactly one singleton for odd k. The determinant identity in 1736 B precedes any flatness assumption. Thus q bounds absolute ideal parity moments at even degree and their x derivatives at odd degree, with opposite parities zero. Use the x eigenbasis, or y for the other derivative.

Group row sets by coordinate counts c with sum k, dimension D=Π_i binom(g,c_i). Before spatial mixing compress the projector onto admissible input wedges transformed by local optics to this sector. Its trace B equals Σ_S q_S in sector by unitarity. For even k it is the coefficient of z^c in P^g where
    P=1+(z1 z2+z3 z4)/2+(z1+z2)(z3+z4)/4+z1 z2 z3 z4.
Indeed a single complete site gives probability 1/4 for each double and 1/8 for each split by the arm Hadamard and squared basis overlaps 1/2. There are two possible sites per group. Empty and full groups contribute one.

P averages (1+z_i z_j)(1+z_l z_m) over the three matchings with weights 1/2 for 12|34 and 1/4 each otherwise. Fix a matching per group. The coefficient counts edge-bit assignments on four vertices with incident sums c_i. Contract the four indicator tensors along shared edge bits. Each merger contracts all edges between the two blocks and has Frobenius norm at most the product by matrix Cauchy–Schwarz, including disconnected outer products. Thus the count is at most the product of indicator norms √D. Averaging preserves this bound.

For odd k the generating polynomial is g P^(g−1) Σ_I z_I over the eight subsets of size one or three. All input subsets of these sizes in the defective group qualify, hence the local sector weights are one by unitarity. For each selected coordinate the reduced binomial ratio is c_i/g, for each omitted one it is 1−c_i/g. At least one selected factor is ≤k/g. Therefore B≤8√(gkD).

## RM1737C · PROVED · Exterior moment and summability
For a unit Haar frame wedge u of rank r and any w in the same exterior power,
    E |⟨w,u⟩|⁴ ≤ (r+1) ‖w‖⁴ / binom(g,r)².
Take G the wedge of r independent standard complex Gaussian columns. Its direction conditional on length is invariant on the transitive frame-wedge orbit and hence Haar. Determinant expansion gives E‖G‖²=r! binom(g,r). Inductively E|⟨w,G⟩|⁴≤r!(r+1)!‖w‖⁴ starting at rank zero. Indeed contracting w by the first column yields squared norm a positive quadratic form with trace r‖w‖² by counting indices and norm ≤‖w‖² by rotating a unit vector to the first basis vector. Its second moment is trace squared plus trace of square by independent unit-mean exponential squared moduli in an eigenbasis, hence ≤r(r+1)‖w‖⁴. Apply induction to remaining columns. Divide by E‖G‖⁴ using Jensen.

The constants multiply for independent tensor factors even for entangled w: condition on the first contraction, apply the remaining bound, then expand the squared sum of component squares and use Cauchy on every cross term with the first-factor bound. Each row wedge pulled back through spatial mixing is such a product up to sign. Diagonalize the positive sector compression in B and apply Cauchy again to its eigenvector overlaps. This gives
    E q_S² ≤ Π_i(c_i+1) (B/D)².
Summing D rows per sector and at most (k+1)^4 sectors bounds Σ_S E q_S² by (k+1)^8 for even k and 64gk(k+1)^8 for odd k.

Use ν the independent Bernoulli(μ) reference and L,L' the central likelihood and x derivative relative to ν. Standardized centered bit coefficients acquire λ^k by conditioning. Thus L and L'/√n have uniformly summable degree norms in joint L² of optics and ν. Multiplication by U/√n shifts degree by at most one with norm ≤C(k+1) on degree k by the raising and lowering count of 1736 C. Consequently (L'−tUL/v)/√n has uniformly vanishing high-degree tail for every fixed λ<1.

## RM1737D · PROVED · Low degrees and true probabilities
With probability tending to one every spatial entry has magnitude ≤√(6 log g/g): a squared entry is a unit exponential divided by the sum of g independent unit exponentials including itself, giving tail (1−s)^(g−1) at s by conditioning on the others. Union bound over 4g² entries.

Use the exterior logarithm expansion of [1735 C](../phase-1735-count-degree/FINAL-MEMO.md) on this event at fixed degree k. Its product hypothesis holds before mixing for both x variation and ideal plus tilt by conservation. For the measured tilt the ideal first-order weight is t times the ideal imbalance. Conditional normalized bit means remain affine in centered ideal bits. The diagonal singleton derivative combined with the conditional intercept derivative vanishes by A, and slope derivatives multiply central moments. Every connected group of r creators and r annihilators, also after differentiation, costs O_r(g^(1−r) log^r g) by summing g local terms with 2r entries. Unmarked singletons cancel by centering at I/2.

Without a marked singleton each term is therefore O_k(g^(−k/2) log^k g). For a marked off-diagonal singleton the remaining groups cost O_k(g^(−(k−1)/2) log^k g). The singleton matrix has squared Hilbert–Schmidt norm O(g) by unitary conjugation of g bounded local derivative blocks. Sum its squares over the two distinct indices and allow (4g)^(k−2) choices elsewhere. In both cases the summed squares are O_k(log^(2k) g), including fixed standardization factors and finitely many partitions. Degrees zero and one vanish exactly. Hence each fixed degree divided by √n vanishes in norm in probability.

Markov applied to C and then fixed-degree convergence yield ‖L'−tUL/v‖²_ν/n→0 in probability. For the actual residual score R the true mean of R²/n is bounded by this quantity divided by δ plus O(√δ) by splitting at L=δ as in 1736 D. The fourth moments used there remain uniform because coordinate totals are conserved and the input score is a sum of independent signs. Let δ decrease. The projected residual energy per input is bounded by one by conditional Jensen on the input score. This gives L¹ convergence too. Exchange axes and bound cross terms by Cauchy to finish A.

## RM1737E · NUMERICAL · Stress test
[Exact replay](experiments/local.txt) checks sector inequalities and total masses for g=1 through 5. The totals at k=2j and 2j+1 are binom(2g,j) and 2(2g−j)binom(2g,j) by input counting. At a=0,t=.94 the limiting trace per input is t/(1−t/4)=188/153. Identity spatial layers give t+t²/3=9259/7500: both survive with probability t² and trace 8/3 per pair by [1713 B](../phase-1713-passive-interleaving/FINAL-MEMO.md), a single survivor with probability 2t(1−t) has probabilities (1±x)/4,(1±y)/4 and trace one, and total loss has zero trace. The difference per input is t²(1−t)/(12(1−t/4))>0. Thus typical mixing cannot bound every network from above.

OPEN — common Fourier layers, ideal detection, finite shot advantage and calibrated continuum implementation. This is a local information limit, not a universal ceiling. Return to the priced physical benchmark before further ensemble refinements. All four gates remain open.
