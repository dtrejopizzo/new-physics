# CLOSED · One count bounds the entire passive readout

## Record check

[804 PHT5](../phase-804-paid-phase-transfer/FINAL-MEMO.md) restricts to local rotations. [615 JCO1](../phase-615-joint-circle-optimum/FINAL-MEMO.md) averages over the circle without this speed constraint. [278](../phase-278-strong-exchange/FINAL-MEMO.md) has different input correlations. [Search limits](bibliography/README.md), [rational checks](checks/frontier.py), [receipt](experiments/frontier.txt). The nuisance analysis and comparison example were added during analysis. Priority OPEN.

## CPF1 · PROVED · A common overlap bound

Keep the output of PHT1, including its fixed sectors. Allow any number-preserving one-particle unitary network on the eight rails and any finite number of vacuum ports followed by full occupation counting. No occupied auxiliary ports, intermediate counts or free output sorter. In angular units the full generator has operator norm ≤H, derivative norm ≤J and zero endpoints. Parallel independent hops obey exactly these caps. During duration t all modes have identical independent Markov loss μ. This commutes with passive mixing by unitary invariance of the sum of loss terms. Any loss kills the cross operator between u and v since they occupy orthogonal one-particle spaces (in their original basis each annihilator kills one side). Thus the surviving code weight and contrast are

    W=w Q exp(−4μt),    κ=c B/Q.

At Q=0 take κ=0. Use A(t) from PHT5, α=min(A(t),π/4), p=cos²α, q=1−p. Define

    P_k=binom(4,k) p^k q^(4−k),   R_k=P_(4−k),    0≤k≤4.

For a complete four-count word i let x_i,y_i be probabilities from pure u,v conditional on survival. For any continuous concave degree-one homogeneous function f on the nonnegative quadrant,

    Σ_i f(x_i,y_i) ≤ Σ_k f(P_k,R_k).

Proof. Group outcomes by k, the number in the four original u modes. Concavity and homogeneity give superadditivity. For each input with evolved orthonormal columns C the probability generating polynomial of k is det(I+(z−1)C*ΠC), Π the original u projector. This follows by expanding the squared minors with row weights z inside Π and one elsewhere by Cauchy–Binet. Thus k has the law of a sum of independent Bernoulli variables with the compression eigenvalues.

For A(t)≤π/4 each u eigenvalue is ≥p and each v eigenvalue ≤q. Indeed any unit starting column in either span rotates out of that span by angle at most the integrated generator norm ≤A(t), by differentiating the norm of its orthogonal projection as in PHT3. For v the u space is contained in that orthogonal complement. The min-max principle gives the claim. Coupling with common uniforms gives stochastic dominance of the u count over P and reverse dominance of the v count under R.

At each (P_k,R_k) choose a supporting linear majorant a_k x+b_k y exact there. For 0<q<p the ratios P_k/R_k increase strictly, so the supporting slopes a_k decrease and intercepts b_k increase by comparing the lines at both contact ratios. Dominance bounds the sum of those majorants by their value at P,R. At q=0 the distributions are disjoint. For α=π/4 simply use superadditivity up to (1,1), since P=R. This proves the bound, also for nonsmooth f.

## CPF2 · PROVED · Saturation and different operational objectives

Match the four occupied modes of u to those of v by a bijection. Rotate each pair by α with a scaled envelope, then count. Each output with one particle per pair has probabilities p^k q^(4−k) and q^k p^(4−k). The cross amplitude has known parity sign times a common adjustable phase (ordering the creation operators by pair gives only a fixed input sign). Therefore the bound is attained for every f above. Match across slots so that the constant sectors cannot enter these words. In slot,rail notation take

    (1,0)↔(3,0), (2,0)↔(4,0), (3,1)↔(1,1), (4,1)↔(2,1).

Both 0000 and 1111 have double occupation in some pairs and zero in others. Pair totals are conserved. Vacancies cannot reach four counts. These features explain why full counting rather than a single parity bit matters.

For late choice the relevant f is √(xy). Its sum at the bound is (2√(pq))⁴. Indeed the signed likelihood differences are twice Wκ times real or imaginary parts of the complex cross amplitudes of moduli √(x_i y_i). The absolute projections onto two axes sum to at most √2 times that modulus. Aligning to the requested axis or the bisector attains the respective quantum and early classical advantages of PHT5. Hence collective passive networks cannot improve either advantage at any fixed duration, or after optimizing duration.

At the disk center the optimal trace of the two-parameter classical Fisher matrix is

    T = W κ² Σ_k 2P_k R_k/(P_k+R_k).

Zero cells contribute zero. Each cell has midpoint mass at least W(x_i+y_i)/2 and derivative norm Wκ√(x_i y_i). Apply CPF1 to the harmonic mean (concave by writing it as half the sum minus half the quadratic-over-linear difference squared). The crossed construction removes all extra mass. Uniformly rotating the known analysis axis yields matrix (T/2)I, maximin over directions since the smaller eigenvalue cannot exceed half the trace.

For a continuous unit-circle parameter θ the maximum over single-attempt randomized programs of the worst angle Fisher information is

    C = W Σ_k [(P_k+R_k)/2 − √(((P_k+R_k)/2)²−κ²P_kR_k)].

In a cell of mass a+b cos(θ−φ) the angular average of Fisher information is a−√(a²−b²). Divide b²sin² by the mass and integrate using the tangent half-angle substitution giving average reciprocal 1/√(a²−b²) for a>|b|. At equality cancel the common factor away from the isolated zero. Extra fixed mass reduces the answer. The displayed summand is concave homogeneous because the root is the Euclidean norm of (√(1−κ²)(P+R),κ(P−R))/2. Apply CPF1 and use worst ≤ average. Uniform phase rotation with setting retained attains equality for every θ. In particular T/2≤C≤T by rationalizing the root. These optima hold at fixed transfer and t. The time optimizer for T need not be the late-choice optimizer.

## CPF3 · PROVED · Strict separation and unknown contrast

With positive constant-sector mass at four counts, Wκ>0 and α>0, every local rail product rotation with nonzero interference has both entries nonzero in every local analysis column. Every informative word then has extra constant-sector mass, strictly lowering the trace below the bound. Zero interference also loses. Compactness gives a strict optimum gap (zero-probability cells have vanishing contribution by the harmonic mean bound). The same argument applies to the angle average. Randomization cannot exceed the best deterministic trace or average.

For w=1/2, c=B=Q=1, μ=0 and equal constant sectors take p=4/5 at the cap. The crossed trace is 560/4369 against 16/289 for equal local rotations at that angle. The crossed circular optimum is 13/125. The ratio of traces is for that comparison only. The [receipt](experiments/frontier.txt) enumerates all words and separately stress-tests count dominance.

For crossed readout set v_i=2√(x_i y_i)/(x_i+y_i), zero outside informative words. Write m_i=W(x_i+y_i)/2 there. Absorb parity into the uniformly chosen phase φ_i so the likelihood is m_i[1+κv_i cos(θ−φ_i)]. Let V=Σ m_i v_i². The observable Z=2v_i exp(iφ_i) has mean κV exp(iθ) and second moment 4V. Neither W nor κ is needed to evaluate Z. Normalizing the sample mean to unit modulus (arbitrary unit value at zero) has mean squared chord error ≤min(4,16/(NT)) by the triangle inequality. This requires known pulse angles and phase origin.

Conversely the pointwise Fisher information of any permitted program is ≤2T. Cellwise use sin²δ/(1+r cos δ)≤2 for 0≤r≤1 and the midpoint trace bound. For two phases separated by Δ the squared L² distance of square-root likelihoods is ≤Δ²T/2 by integrating the derivative (isolated zeros allow piecewise integration). Conditional affinities multiply as lower bounds under classical adaptation, so total variation is ≤Δ√(NT/2). Take Δ=min(1,1/√(2NT)), using one at zero. Nearest-point testing then gives worst squared chord risk at least (2 sin(Δ/2))²/16. This proves the rate for independent attempts even against adaptive selection at fixed t.

An unknown fixed additive phase offset is confounded with θ. Under a common stable offset, split N≥2 attempts nearly equally between known zero phase and target, then multiply the normalized target estimate by the conjugate pilot estimate. For identical T the risk is ≤min(4,192/(NT)) by squared triangle inequality and group sizes ≥N/3. This charges pilot shots. Without pilots simultaneous opposite shifts of offset and target preserve every likelihood. Unknown angle-dependent distortions, drift and many-attempt coherent networks are open. Next test this rate with time-varying calibration and physical transfer restrictions.
