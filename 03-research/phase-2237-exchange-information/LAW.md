# Exchange information
## Record check
[Design](DESIGN.md) and [screen](bibliography/). The comparator in [2236](../phase-2236-late-rail-choice/LAW.md) did not include arbitrary separable effects. All information below is classical or symmetric logarithmic derivative (SLD) Fisher information per squared radian, evaluated locally unless specified.

## EI2237A · CONDITIONAL · Model
Assume ordered disjoint cells, one electron in four orthogonal rails per active cell. Ordered exterior multiplication identifies this sector isometrically with a tensor product (the overlap determinant is block diagonal). Conditional on a stationary binary path B, cells are independent. Bright input is q(s+λ) tensor q(r+λ), q(u)=(1,exp(iu))/√2, dark input I/4. The two labels are orbital coordinates of one electron. Fresh independent uniform λ in every cell kills unequal total label weights, leaving
ρ = I/4 + B(exp(iθ)|10><01| + adjoint)/4, θ=s−r.
Both single labels are maximally mixed. Independent flagged erasure has survival η. A passive rotation of rails 01 and 10 reads an equatorial sign at angle α with probabilities c(1±B cos(θ−α))/2 and otherwise zero, c=η/2. This follows by projection on the normalized equal superpositions with relative phase α. Loss and spectator probabilities carry no phase or brightness information.

## EI2237B · PROVED · Full local optimum
Condition on the independent exchange flags. In basis (01,10) rotate to nominal θ=0. Flagged qubits are (I+B X)/2 with derivative B Y/2, X,Y Pauli matrices. At lock the mixed record is diagonal in X. For flagged i let m_i be the conditional mean of B_i given all other flagged X signs and the masks, represented as a diagonal operator there. Then L=sum_i m_i Y_i solves ρ'=(ρL+Lρ)/2. Indeed at fixed other signs the ith block has their probability times (I+m_i X)/2, and anticommutation cancels X. Sum the partial derivatives. Distinct flips have zero diagonal in the square, hence
J=c sum_i E[m_i²],
where the expectation uses other cells only. For any effect E, the squared real part of tr(E Lρ) is at most tr(Eρ) tr(E LρL) by Hilbert–Schmidt Schwarz. Summing after division gives J as ceiling, attained by the spectral measure of L. This need not be passive. For stationary mean p, Nc p² ≤ J ≤ Nc p by Jensen and m²≤m, with the lower endpoint for independent brightness.

## EI2237C · PROVED · Stable origin
At unit efficiency with a common stable phase, parameterize the two angles by u±θ/2. At a nominal pair rotate both bases to zero. The same flip proof on 2N labels gives diagonal angle information with each label weight E[n_i²], n_i the posterior given every other label sign including the partner. The two labels have equal weights by symmetry. The u and θ tangents are orthogonal, so the θ SLD has zero mean derivative in u and information sum_i E[n_i²]/2. This is a local statement at a specified operating point. Retaining one randomly predesignated sign per other cell with probability 1/2 independently and dropping the partner simulates the data for m_i. Thus the stable advantage equals sum_i E[(n_i−m_i)²]/2 by conditional projection. For independent 0<p<1 the partner minus excludes brightness, making the inequality strict.

## EI2237D · PROVED · Separable ceiling
Allow arbitrary adaptive cellwise POVMs separable across labels, classical memory only. Grant the entire brightness path and perfect survival. For a separable effect of trace t the exchange entry has modulus at most t/4 by decomposing into rank-one products and applying twice the bound |ab|≤(|a|²+|b|²)/2. Bright probability is t(1+x)/4 with x=v cos(θ−α), v≤1/2. Its information contribution is
t(v²−x²)/(4(1+x)) ≤ t v²(1−x)/4 ≤ t(1−x)/16.
Completeness gives sum t=4 and sum tx=0, hence at most 1/4, attained by local X and Y signs at lock (four equal probabilities with slopes ±1/8). Integrals follow using the trace measure. Dark cells give zero. Conditional scores are martingale differences and hiding the path projects the score, giving Np/4. For independent hidden brightness the same argument replaces v by pv giving sharp Np²/4. This restriction concerns effects, not entanglement of the source.

## EI2237E · PROVED · Finite schedule
Take transition probabilities a=1/9000 up, b=1/1000 down, p=1/10, τ=1−a−b, η=.97. After 64 idle slots run 333 blocks of 300 then 36 idle slots. Each block has 18 X diagnostics, four idle switching slots, 266 Y probes and 12 idle slots. The chain advances throughout. Pass a block if no diagnostic minus occurs. At lock update the stationary row 18 times by transition then diagonal (1−η/4,1). Write P for final mass and y for bright mass. At probe offset j=5,...,270 after diagnostics the joint pass and bright probability is H_j=pP+(y−pP)τ^j by the two-state recursion.

Sum pass times Y sign times H_j/P over probes and blocks. Conditional on path and diagnostics at lock all probe signs are independent centered with variance c. Thus variance is 333 c sum H_j²/P. The mean derivative is identical since conditional sign slope is cB and the diagnostic derivative multiplies zero. Score Schwarz bounds record information below by this variance. No independence between block passes is needed. The Markov law and lock are supplied, and switching within gaps is assumed.

## EI2237F · PROVED · Global identification
On independent repeats of the schedule, even the unconditional first diagnostic and first probe means are cp times cosine and sine. They identify the circle for cp positive, including unknown common scale. This is distributional injectivity, without a uniform finite-sample efficiency guarantee.

## EI2237G · NO-GO · Global single-cell separation
For uniform θ score success within a half-circle centered on the estimate. For arbitrary effect E, integration gives t/8 plus at most p times the modulus of its exchange entry divided by 2π. Positivity bounds that modulus by half the sum of its exchange diagonals. Summing yields 1/2+p/(2π) at unit efficiency. Exchange signs with opposite guesses attain it, randomizing the analyzer uniformly equalizes all θ. Independent uniform local equatorial axes with both signs also attain it by guessing the difference of the two reported phases (add π for minus), since each product effect saturates the modulus bound after summation and its phase is aligned. Erasure scales the excess by η. Thus the local gap does not force a one-cell minimax gap for this loss.

## EI2237H · NUMERICAL · Certificate
[Exact rational replay](checks/control.py) gives [3072.172 or more](experiments/control.txt) against 2500 even granting all 100000 slots to the separable reader. The ratio exceeds 1.2288. No contextuality, device feasibility or Fisher continuity under band approximation follows. Test unknown lock and calibrated switching next.
