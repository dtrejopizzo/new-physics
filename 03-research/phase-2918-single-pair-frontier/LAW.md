# Loss makes retaining one more mode valuable
## Record check
[Design](DESIGN.md), [source](bibliography/), [plane reduction](../phase-2915-plane-ceiling/LAW.md), [finite decision](../phase-2917-finite-order/LAW.md). Reopen 2917-7. Remove the infinite train, random time origin and dilution. The result concerns access dimension at a specified loss interface.

## SF2918A · CONDITIONAL · Contract
Fix four orthonormal positive-band wave packets on a chiral line, ordered a₁,a₂,b₁,b₂, exterior vacuum. Exactly one pair is supplied per trial. On A=a₁ wedge a₂ and B=b₁ wedge b₂ its density is (I+xX+yY)/2, x²+y²≤1. The pure x=1 endpoint is [known](bibliography/). This is the emitted two-particle coherence, not a single-electron position or energy. The one-body matrix is I/2. Independent uniform vacuum attenuation of probability transmission η occurs before arbitrary decoding. No particle-loss flags. Retain any k-dimensional one-particle subspace by passive selection, then allow any POVM on that output. Passive selection commutes with this loss by rotating vacuum inputs. Extra independent vacuum directions cannot help: project the selected columns to the four input modes, take their polar decomposition and complete the range to k modes. A vacuum contraction simulates the original selection. No active encoding before restriction or joint intertrial memory. Known input frame and η. The objective is the trace of the per-copy classical Fisher matrix at the disk center.

## SF2918B · PROVED · Qubit score
For a qubit with Bloch vector (v x,v y,z), allowing fixed orthogonal changes of transverse coordinates, any POVM has center trace ≤v². Write its effects as weights w times I+n·σ, with |n|≤1, Σw=1 and Σwn=0 (use the normalized trace measure for general outcomes). The trace is at most

    v² Σ w(1−n_z²)/(1+z n_z) ≤ v² Σ w(1−z n_z)=v².

The second inequality follows from |z|≤1. Zero probabilities at the center have zero slopes by positivity on a neighborhood and may be dropped. A transverse Pauli measurement attains the bound. A fair recorded mixture of X and Y attains it isotropically. For a direct sum with parameter-independent weights one can first read the block, so the optimal traces add with those weights.

## SF2918C · PROVED · Three modes
Write the discarded vector as √t a₁+√(1−t)b₁ after separate basis rotations in the A,B planes, absorbing determinant phases in the transverse coordinates. Keep h=√(1−t)a₁−√t b₁ and a₂,b₂. At unit transmission, tracing the discarded orbital gives two blocks of mass 1/2. In the two-particle sector h is occupied and the relative amplitudes on a₂,b₂ are multiplied by √(1−t),−√t. In the one-particle sector the factors are √t,√(1−t). The sectors have opposite coherences.

Now attenuate the three modes. Write l=1−η. The two-particle block has weight η²/2 and normalized transverse radius v=2√(t(1−t)). The singleton on h has weight ηl, the vacuum has weight l². The single-particle block on a₂,b₂ has weight η(2−η)/2 and transverse radius ηv/(2−η). Indeed its matrix is η times the original single block plus ηl times the original two block with h removed. The opposite coherences leave a factor η². These weights sum to one. B therefore gives optimal trace

    v² [η²/2 + η(2−η)/2 · η²/(2−η)²] = v² η²/(2−η).

Take t=1/2. The two informative sectors use the same transverse analyzer on a₂,b₂, reversing one reported sign conditional on the h count. Thus passive compatible number counts suffice.

## SF2918D · PROVED · Two modes
For orthonormal selected modes let A₀,B₀ be the two complementary minors of their unit wedge on A,B. As in PC2915C, (|A₀|+|B₀|)²≤1. Before loss the central double mass is d=(|A₀|²+|B₀|²)/2 and its slope norm is b=|A₀ B₀|. Thus b≤d≤1/2−b. The output is diagonal for every parameter by fixed one-body covariance and number symmetry. Its center trace is

    η² b² [1/d+2/(1/(2η)−d)+1/(l/η²+d)].

For fixed b the maximum is at one endpoint by convexity in d. After substitution each term is increasing in b on [0,1/4] since it is proportional to b²/(c±b) with c≥0 and positive denominator in the interior. At b=0 all slopes vanish. The maximum at d=b=1/4 equals η²/(2−η)². Take (a₁+b₁)/√2 and (a₂+b₂)/√2 with a tunable phase on one b component. Both quadratures can be sampled.

## SF2918E · PROVED · Exact frontier
One mode has constant occupation. With four modes only the no-loss sector carries coherence, since after one loss the reduced one-particle matrix is fixed. Its weight is η². To implement the logical transverse measurement, rotate the pairs (a₁,b₁) and (a₂,b₂) independently into balanced bases. There is one electron per pair before loss, and the product of the two signed differences measures the logical quadrature on the code. Vary one phase for Y. Including η=0 by direct inspection, the optima for k=1,2,3,4 are therefore

    0,   η²/(2−η)²,   η²/(2−η),   η².

Each of the last two access increments multiplies the optimum by 2−η for η>0. At η=1 even two modes suffice for this center objective. The statement is about trace, not joint attainability of both scalar quantum Fisher bounds. Conditional scores add under classical feedback.

## SF2918F · NUMERICAL · Controls
[Checks](checks/control.py) and [output](experiments/control.txt) test the central outcome laws and the attenuation weights at rational points. The all-plane optimization is analytic. This formula must not be extrapolated to other particle numbers or to a hidden origin.

## SF2918G · OPEN · Finite comparison
Test the four-mode procedure under finite capture, calibrated polarity and unknown loss against every adaptive three-mode choice, including biased estimators. Separately determine which physical assumptions could give access to the lost branch.
