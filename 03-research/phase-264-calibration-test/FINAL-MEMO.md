# CLOSED · A calibrated two-inequality test

## Record check

[263-1](../phase-263-noisy-frame/FINAL-MEMO.md) reopens by charging for calibration. Use [SWT1](../phase-261-swap-transfer/FINAL-MEMO.md) and [DFE1](../phase-262-late-erasure/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN. The probes, thresholds and power point were selected analytically after exploring designs. No experimental observations.

## CAT1 · PROVED · Composite vacuum null

Keep SWT1 with vacuum, independent stationary attempts, unknown m>0, R=r/m in [0,1], unknown depolarization ξ in [0,1]. Trust the fair swap and inverse, herald before coding, code preparation, reference access for testing only, and ideal readout. Use the same channel without a setting label for all coded trials. Condition on heralds. Measure three means in separate groups.

* S=L/m. Choose j uniformly in {1,2} and independent fair sign z. Input (|0⟩+z|j⟩)/√2 and multiply the output X or Z sign respectively by z. Sign averaging extracts the real off-diagonal element and averaging j supplies the half in the transfer definition.
* J is the central Bell projector probability on code zero. The unconditional central distance is at least 1−mJ by this test, with equality for Bell-diagonal pass output and orthogonal failures. This is a fidelity witness even without that equality.
* R is the XX correlation with the reference on an uncoded pass before depolarization by SWT1. This bypass must sample the same link.

Set R₀=8/17, w=1.981515. For H with diagonal 2.796,3.425 and off-diagonal −0.932, v₀=(0.21053,0.132), set U=(tr H⁻¹+v₀ᵀHv₀)/2. Put W=S+wJ−U−w(1+R₀)/2.

Every early strategy satisfies at least one of W≤0 or W−w(R−R₀)/2≤0. Indeed SWT1 twirling preserves both linear scores. For Pauli probabilities a,b,c as there, NFR2's tangent at v₀ gives

    S ≤ ξ[U+w((1+R₀)(a+b)+2R₀c)/2],
    J = (1+ξ(1+2R))/4 − ξ((1+R)(a+b)+2Rc)/2.

The [check](checks/calibrate.py) compares all three affine coefficients. At R₀ this implies W≤0. Its slope for fixed code is wξ(1−a−b−2c)/2. A negative slope can be made positive by appending Z and reversing the first outer code sign, preserving S and increasing J for R≥0. The resulting slope lies between zero and w/2. This proves the disjunction even when different early codes are chosen for different links.

## CAT2 · CONDITIONAL · Power at a fixed alternative

Use t=.96,u=.06, ξ=.999, copy error .002 and the NFR2 central errors with mirrored polar receivers fixed at these nominal values. These are more favorable settings than phase 263. With p=(16−15·.002)/17, q=1−p, use the NFR2 square-root sum at p,q times ξ for S and the displayed J at a=0,b=.172,c=.04375. Then R=R₀ and both contrasts exceed .0497. This is pointwise power, with no fitting of the receiver on the test data.

For scale d=1 or 2 allow 100000d attempts. Accept early by default on fewer than 3n passes, n=16500d. Otherwise use n passes per group and reject early only if the empirical contrasts in order exceed .022 and .027 respectively. The groups can be assigned after heralding by pass index. Independent marks conditional on pass are independent of the herald sequence.

Under the null at least one true contrast is nonpositive. For contrast j=0,1 with cutoff b the upper tail is bounded by exp(−nb²/[2(2+j)]) since individual ranges before averaging are ≤2. Indeed the centered log moment has second derivative equal to tilted variance bounded by squared half-range, so integrate twice and optimize Markov. Under the alternative the same argument for heralds of mean .51 costs exp(−45d). Add both lower tails by the NFR2 moment proof applied across independent groups with total variance ≤nv, v=2−S²+j(1−R²), centered terms bounded by two. Each costs at most

    exp(−ng²/[2(v+2g/3)]),   g=.0497−b.

The [receipt](experiments/calibrate.txt) uses positive exponential series through degree 30. Each error is below .16 at d=1 and .025 at d=2. The larger design exceeds the target budget. This tests process transfer with trusted probes, not phase reconstruction from unknown electrons. No bound on preparation error, drift or nonvacuum contamination.

## OPEN

Can joint concentration or better probes certify both errors below .05 within 100000 attempts?
