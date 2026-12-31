# CLOSED · Sharp global collective constant on the disk

## Record check

[847](../phase-847-disk-information-ceiling/FINAL-MEMO.md) DIC2 proves the individual constant four and DIC4 gives the locally unbiased collective lower bound. [385](../phase-385-collective-pointer/FINAL-MEMO.md) uses a related pointer on a different model. Here a finite spin-one shift register gives a global biased minimax comparison. [Search limits](bibliography/) and [exact checks](checks/pointer.py). Batch examples and perturbation tolerance selected after deriving the formula. Priority OPEN.

## CDL1 · PROVED · Global converse, arbitrary collective POVMs

Use N independent copies of the [836](../phase-836-edge-grating/FINAL-MEMO.md) three-bin density ρ(x,y), with x+iy in the closed unit disk. Risk is summed squared Cartesian error. Let D=ρ(0,0). At radius r, ρ≥(1−r)D by convexity along a radius. For either coordinate derivative T, the symmetric score L solves (ρL+Lρ)/2=T uniquely for r<1 by diagonalization. Its information is

    tr ρL² = max_H [2 tr TH − tr ρH²] ≤ (2/3)/(1−r),

by completing the square over Hermitian H and using DIC4 at D. The score on the product is the sum of site scores by differentiation and has N times this information since tr ρL=0. Effect Cauchy–Schwarz as in DIC4 bounds each classical diagonal for every joint POVM. On the square of half-width a<1/sqrt(2), the product cosine-squared prior of DIC3 and integration by parts give

    R_N ≥ 4 / [4N/(3(1−sqrt(2)a)) + 2π²/a²].

Indeed the total likelihood-plus-prior score has squared expectation bounded by the denominator, and its expected inner product with the estimation error equals two by the vanishing prior boundary. Reports may be projected to the disk. The finite-dimensional likelihood with respect to the trace outcome law is smooth and strictly positive on this square. Taking a=N^(−1/4) for sufficiently large N gives liminf N R_N ≥3 without local unbiasedness.

## CDL2 · PROVED · One meter reused within a batch

Let J₊=sqrt(2)(|0><1|−|1><2|), J₋=J₊*, X=(J₊+J₋)/2, Y=(J₊−J₋)/(2i), Z=diag(1,0,−1). Direct multiplication gives [X,Y]=iZ, [X,Z]=−iY and eigenvalues −1,0,1 for each. Expectations of X,Y,Z are x/sqrt(2), y/sqrt(2),0. Second moments are 3/4,3/4,1/2 because the corner coherence vanishes.

For n copies and integer b≥1 initialize a pointer on 2(n+b)+1 cyclic sites in amplitudes

    ψ_j = binomial(2b,b+j)/sqrt(binomial(4b,2b)),    −b≤j≤b,

zero elsewhere. For each electron shift the pointer by the measured-in-control X eigenvalue coherently, i.e. sum of the X spectral projections tensored with the corresponding shift powers. Then read Y sharply on that electron. Read the final pointer coordinate K in [−n−b,n+b]. All Y readings commute with later interactions, so can instead be deferred. There is no wrap for any occupied path.

The K marginal is the initial position convolved with the sum of independent X outcomes, by tracing orthogonal X sectors. Initial mean is zero and variance V=b²/(4b−1): the squared amplitudes give the number of marked draws minus b when drawing 2b from 4b items with 2b marked. Summing indicator variances and pair covariances (two marked probability 2b(2b−1)/(4b(4b−1))) gives V.

Ignoring K, the Y outcomes are a mixture of independent measurements conditional on a common pointer Fourier angle θ. This follows by diagonalizing the cyclic shift, with probabilities the squared discrete Fourier amplitudes. Each electron undergoes exp(±iθX), rotating Y to Y cos θ plus or minus Z sin θ by the commutators. The angle law is even. Its cosine moments are

    c=E cos θ=2b/(2b+1),
    d=E cos² θ=(1+2b(2b−1)/((2b+1)(2b+2)))/2.

Indeed the first two Fourier coefficients equal overlaps of the pointer with shifts by one and two, respectively. There is no cyclic alias since the register length exceeds 2b+2. Expanding (1+t)^(4b) as two factors gives overlap binomial(4b,2b+j)/binomial(4b,2b). Thus the conditional Y mean is y cos θ/sqrt(2) and its second moment averaged over θ is 1/2+d/4; the mixed sine-cosine term integrates to zero.

## CDL3 · PROVED · Exact risk and strict finite advantage

Use the raw vector (sqrt(2) K/n, sqrt(2) sum Y_i/(nc)). It is unbiased everywhere. Its trace risk multiplied by n is

    3/2 + 2V/n + (1+d/2)/c² − x² + [(n−1)(d−c²)/c²−1] y².

This follows by the two marginal variances; the common angle correlates distinct Y readings by y²(d−c²)/2. No joint independence assumption is needed. Since (d−c²)/c²=(4b+1)/(8b²(b+1)), choosing b=ceil(sqrt(n)) makes both variable coefficients negative and the constant tends to three. Taking n=N proves with CDL1

    lim N R_N = 3,    versus 4 for individual adaptive records.

This is a 25 percent reduction of the leading worst-risk constant at the calibrated input. It is not a universal uncertainty relation. Independent batches of fixed size n dividing N may instead be averaged before final disk projection. Unbiasedness implies the same displayed upper bound for N times total risk. At N=100000 the DIC2 lower bound with k=150 exceeds 3.94/N for every individual adaptive method, including biased ones. The [receipt](experiments/pointer.txt) checks collective upper constants below 3.84 for n=5,b=2, 3.55 for n=10,b=3, and 3.005 for n=N,b=317.

Verification note. The first simplification of the angular variance ratio gave (2b+1)/(4b²(b+1)) and failed the exact moment check. The corrected ratio above follows by common denominator and is verified against binomial overlaps. The finite constants use the unsimplified moments.

## CDL4 · CONDITIONAL · Hardware and calibration boundary

In a fixed one-electron sector per rail triple, number-preserving bilinears implement the three-by-three spin generators by replacing matrix units with creation-annihilation pairs. Distinct occupied triples factor by ordered wedge products since the controls are even. Alternatively stream one stored qutrit at a time through the same pointer, read it in the Y basis and reset the electronic port. A controlled shift uses X tensor a Hermitian logarithm of the cyclic shift with eigenangles bounded by π, sign chosen for the required direction. A duration-four unit-area sine-squared pulse gives peak ≤π/2 and slew ≤π²/8 in the units of 842. A Y basis change can use a second such pulse before counting. These are abstract joint interactions, beyond passive single-copy optics. For n=10 the pointer has 27 levels (embeddable in five qubits) and needs coherence for ten consecutive couplings, preparation and readout once per batch. The one-batch asymptotic construction uses growing memory.

For an explicit sufficient tolerance suppose independent batches and total variation ≤0.0003 between actual and ideal complete ten-shot outcome laws uniformly on the disk. The raw vector length is ≤2.5 by the two coordinate bounds in the check. Bias is at most 5 times TV and its second moment increases by at most 6.25 times TV. Hence variance trace increases by at most (6.25+10) times TV since the ideal mean has length ≤1. Averaging independent batches gives N times risk at most

    3.55 + 10·16.25·0.0003 + 100000·(5·0.0003)² < 3.83.

This tolerance is assumed, not established by calibration shots. No cost has been included for learning the input frame, transferring an arriving packet, bath drift or synthesizing the joint Hamiltonian. Both comparisons give the same known input model and incident copy count, but only the collective side gets persistent quantum memory. OPEN · Price an independent calibration or derive a robust self-referenced collective comparison. No claim of a laboratory advantage, sea amplification or independent priority.
