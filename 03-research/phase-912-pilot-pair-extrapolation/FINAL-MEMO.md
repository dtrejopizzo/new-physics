# CLOSED · Causal extrapolation from paired pilots

## Record check

[911](../phase-911-pilot-budget-converse/FINAL-MEMO.md) PBCV2–3 bracket deterministic budgets by 6 and 1040. Keep [910](../phase-910-paid-phase-tracking/FINAL-MEMO.md) PPTC1's Gaussian constant detuning, deterministic endpoint schedule, independent losses and initial energy eigenstate. Unlike PPTC1, run a single memory through all 100000 trials. [Search](bibliography/), [program](checks/pairs.py), [receipt](experiments/pairs.txt). Grid and anchor sizes chosen after design.

## PPEX1 · PROVED · A pilot stack bound for adaptive schedules

Allow choosing the next trial type from previous invariant records before its independent availability is known. At most three pilot requests on every path cannot attain 0.48. This allows known phase choices by feedback but each successful pilot is a fresh four-rail uniform-amplitude preparation, with no other asymmetric input except the unknown independent data. The receiver must report immediately.

Grant the receiver exact detuning, and presample three independent availability flags for pilot requests. Give it all k successful raw pilots at the beginning, before routing and in phase zero. Conditional phase rotations commute with charge, and the fixed-offset encoder and partial trace are covariant. Thus this stack simulates all adaptive requests by consuming tokens on demand. The flags for data are drawn separately on demand with the original law. No unspent data preparation can serve as a pilot: after averaging past independent unknown phases the history-inclusive processing before a given trial is covariant. Restricting to data branches is a covariant trace-nonincreasing map and contracts the first mode in trace norm by the dilation argument of SDRC1 in [909](../phase-909-shared-drifting-burst-clock/FINAL-MEMO.md). This argument bounds unconditional contributions, not normalized postselected states.

For k raw pilots the first-mode norm equals the adjacent square-root overlap of the sum of k independent uniform charges on 0,...,3. Indeed each pair of successive total-energy components contributes a rank-one block between orthogonal sectors, whose norm is the product of the two component lengths. Multiply by at most 0.54 for each data trial including independent arrival. Average over k distributed as Bin(3,0.72), granting extra successes by thinning to simulate the actual availability. Integer square-root upper bounds give mean below 0.477182. Thus at least four requests in the worst case are necessary. The six-pilot obstruction of PBCV2 still applies to schedules fixed in advance.

## PPEX2 · PROVED · One phase origin across the stream

In the comparison receiver without guards, write Z_t for the raw report phasor on pilot t, zero on a miss. Conditional on the auxiliary φ and detuning ξ of PPTC1 these variables are independent with means m_t exp(i(φ−tξ)), 0.532<m_t≤0.54. After rotation by the negative of that direction each law is conjugation symmetric: the zero-phase received matrix is real and its canonical angle likelihood is even. Corrections are purely classical and never fed into the sum instrument.

Schedule pilots on multiples of 300 throughout. Additionally in the first eight blocks of length 2500 use the first 80 slots in block one and first 26 slots in each of the next seven. These sets are disjoint from the grid, giving 333+80+182=595 paid attempts. Through time 20000 apply the PBCV3 block estimator, ignoring grid pilots when forming the estimate. This is valid without resetting since conditional on ξ each block starts with a uniform auxiliary angle when previous observations are marginalized. The estimator only uses that block's prefix. Subtract at most 0.54 per displaced data trial.

For data time i>20000 put k=floor(i/300). Use all disjoint pairs of indices j and k+1−j for 1≤j≤floor(k/2). Average the products Z_(300j) Z_(300(k+1−j)) to form P. Both factors have already arrived. Every product points in expectation along 2φ−300(k+1)ξ. Subtract the argument of the first 80-pilot mean from arg P to predict the current direction. Subtract that prediction from the raw data report. A vanishing mean or product average uses a fresh independent uniform direction. Reuse of pairs across predictions introduces correlations but does not change any marginal guarantee.

## PPEX3 · PROVED · Direction error and guarded memory

For n independent unit-disk variables with centered second moments at most v and average mean of modulus at least a, PBCV3 gives angular deficit at most V/2+3U/2 with

    V=v/(n a²),   U=(4nv+3n(n−1)v²)/(n a)^4.

For P use n=floor(k/2), a=0.532², v=0.72²−a². The angular error is symmetric with zero sine mean by conjugation symmetry. For the first 80 pilots use n=80, a=0.53 and v=0.72−0.532² on |ξ|≤0.001 as in PPTC2. The mean anchor angle is φ−t_* ξ for some t_* between 1 and 80. The residual extrapolation time |300(k+1)−i−t_*| is at most 300. Thus the anchor deficit including drift is at most

    V/2+3U/2 + 300σV + (300σ)²/2 + 4 exp(−0.001²/(2σ²))

by the PPTC2 sine bound and Gaussian tail. The two errors are conditionally independent. Their deficits add as an upper bound because the pair sine mean vanishes and 1−xy≤(1−x)+(1−y) for x,y≤1. Each data score is at least 0.532 minus 0.54 times its deficit bound.

Use the 17046-level guard and centering of SDRC2. A sharper joint argument than a sum of per-step trace errors is needed. Purify the unguarded and all-success projected evolutions with identical input purifications, retaining report histories coherently. Their inner product equals the classical charge walk survival probability. Indeed when tracing the cross operator over a report, Fourier orthogonality forces the same incoming energy on both sides. Thus its diagonal evolves by the classical shifts with the guard indicator on one side. The same recursion holds for the projected norm squared. Common drift cancels on the diagonal. This works conditional on the availability schedule, ξ and the input phases since the charge probabilities do not depend on them. No outcome-dependent quantum feedback is used. By SDRC2 the failure mass p is below 1/70000. The difference vector has norm √p, hence the successful subnormalized record differs from the comparison in trace norm by at most 2√p. Adding the abort branch costs at most p. This controls the full scored record including all reused pilots.

The rational sum gives mean cosine above 0.481893 after all costs. This is a sufficient fixed budget, not an optimum. The guarantee assumes a constant detuning shared by the full stream. Time-dependent drift need not cancel in the pair products.

## OPEN

The fixed budget lies between 6 and 595, the adaptive worst-case budget between 4 and 595. Test nonconstant drift, conditional availability before pilot selection and tighter adaptive timing bounds. No hardware or priority claim. All gates open.
