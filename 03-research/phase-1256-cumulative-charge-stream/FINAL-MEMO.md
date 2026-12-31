# CLOSED · A fixed sublinear quantum register for all cuts

## Record check

[Design](DESIGN.md), [screen](bibliography/), [previous block protocol](../phase-1255-timing-width-dichotomy/FINAL-MEMO.md), [collective risk](../phase-1241-shared-reference-risk/FINAL-MEMO.md). Same noiseless invariant experiment, fixed p>0, N launches, d/√N→λ in (0,∞), one sine reference available from the start. Count the full Hilbert dimension of the quantum register retained between launches, with one fixed representation throughout. Classical feedback, fresh sharp-weight supplies, discarded outputs and temporary gate synthesis are separate resources.

## CS1256A · PROVED · Absolute shifts and fixed multiplicity

Take B=ceil(N^(1/4)) blocks ending at k_b=floor(bN/B), α_b=k_b/N, α_0=0. Set L=N^(3/8)√log N, H=ceil(12 N^(3/8) log N) for sufficiently large N. At a surviving prefix of length n, signal weight j and reference label l, store the pair (q,l) with

    q=j+l−floor(n/2)−s,

where s is the latest classical absolute shift, initially zero. A constant offset H makes physical weights nonnegative. Initially embed l as q=l, using a sharp offset. Knowing q,l,n,s determines j. The conditional amplitudes always have phase exp(ijθ) with real nonnegative magnitudes. As in TW1255B rotate the two parents at fixed l and combined weight to the single prescribed outgoing rail floor increment, adding probabilities. Erased inputs require no action. Within block b enforce the strip

    |q−(1−α_{b−1})l| ≤ H.

Reject an out-of-strip target by a neutral flag and report uniformly. Only the binary decision is recorded. At block end draw a new shift by the diagonal instrument with probabilities equal to the bin masses of

    s' = floor(j−floor(n/2)+α_b l + L Z_b),

where Z_b is standard normal, independent in the probability calculation. Multiply amplitudes by positive square roots and relabel q'=q+s−s'. This is a homogeneous shift for each outcome. No continuous noise sample is retained. Retain successful targets in the strip with α_b and flag all others. Each successful map is injective on the pair labels at fixed outcome. The exit effect can be completed by disposal, so the actual instrument needs only finitely many successful bins. Sharp charge supplies permit the relabeling. Crucially the previous block's starting weight is never required. This differs from the incremental filters of TW1255B.

A single static representation suffices. For each signed integer q from −H to d−1+H give it the largest multiplicity needed by any strip. For q≤2H allocate d slots. Otherwise a feasible slope t=1−α must satisfy t≥(q−H)/d>q/(2d), so at most 1+4dH/q integers l can occur at that q. Use the smaller of d and the floor of that bound. Map allowed l in order to slots, with a known interpretation at each stage. Embeddings and changes of interpretation act inside the indicated weight spaces or by the flagged shifts. Thus width is d−1+2H and total persistent dimension is

    O(dH log N+d) = O(N^(7/8) (log N)²).

In particular this counts neutral multiplicity even near the final strip, where a single q may need d slots. An incoming two-rail electron and a binary flag only cost constant factors. Measurements of the block instrument are allowed as primitive operations. No bound on their physical circuit work space is asserted. The classical record can be kept as block survivor counts and successful shifts plus the current count, using O(B log N) bits: probabilities can be recomputed from this history since erased slots do not update the state. This does not bound classical scratch space, control precision or run time.

## CS1256B · PROVED · No leading coefficient penalty

First omit all strip tests. For fixed flags and total J among n survivors, the occupied slots are a uniform J-subset of survivor positions. This follows by the probability recursion with normalized bin instruments. Let F_{J,l} be the corresponding law of all absolute shifts. Given a record, adjacent endpoints (J,l),(J+1,l−1) have equal physical weight and distinct labels. The invariant partial shift between them realizes the same formula as TW1255B. The excess chord risk over collective is the flag average of

    Σ_{J<n,l≥1} √(P_n(J)P_n(J+1)) r_l r_{l−1} D²(F_{J,l},F_{J+1,l−1}),

where P_n denotes the fair binomial law, r the reference amplitudes and D² the sum of squared differences of square roots. This is pointwise in θ. Abort cases with no surviving electron have no harmonic.

For each J-subset add a uniformly random unoccupied survivor, producing the uniform (J+1)-subset. Let u_i be the fraction of unoccupied survivors in block i. Conditional on the original subset, the unrounded shift vector is a Gaussian with covariance L²I. The neighboring distribution is the mixture with the same covariance and mean translations

    h_i(b)=1{i≤b}−α_b

of weights u_i. This cancellation uses the actual launch fractions rather than the observed survivor fractions and requires no future information. Rounding and mixing over original subsets contract squared root distance by Cauchy-Schwarz. For each original subset bound this distance by the integral of the squared likelihood ratio minus one in expectation, i.e. the chi-squared divergence with the original Gaussian as denominator. Completing the square for the two translated Gaussian densities gives exactly

    Σ_{i,j} u_i u_j exp(⟨h_i,h_j⟩/L²) − 1
    ≤ ||Σ_i u_i h_i||²/L² + exp(B/L²) B²/(2L⁴).

Here every inner product has modulus at most B. Conditional on n,J and averaging flags and the original subset, the n−J unoccupied surviving slots are a uniform subset of all N slots. Each coordinate of the vector mean is therefore centered with variance at most 1/[4(n−J)] by the finite population formula in the [check](checks/strips.py). For n≥pN/2 and J≤3n/4 the average bound is O(B/(NL²)+B²/L⁴)=o(1/N). The complementary flag and edge tails are exponentially small by the Bernoulli bounds of SS1254B and Cauchy-Schwarz on adjacent binomial probabilities. Summing costs no dimension factor since the affinity weights sum to at most one.

To restore the strips, immediately after each shift the discrepancy is at most L|Z_b|+1. Until the next shift it increases by at most one plus the maximal absolute centered partial survivor count in a block. The chance some |Z_b| exceeds 5√log N is at most 2B N^(−25/2) by the Gaussian exponential moment. The chance that any centered partial count exceeds 5 N^(3/8) log N in modulus is at most 2N exp(−50 N^(3/4) (log N)²/ceil(N/B)) by the fair-bit bound. Together these imply total exit probability ε=o(N^(−2)). The actual successful masses are submasses of the untested recursion, as each projection just removes paths before adding probabilities. Their square-root amplitude vector differs by norm at most √ε after averaging records in a direct sum. A contraction changes mean chord risk by at most 4√ε, including uniform reports on failure. This adds o(1/N).

Consequently the entire stream has N times risk converging to π²/λ²+1/p with a fixed sublinear quantum register. The [receipt](experiments/strips.txt) checks finite strip and sampling identities only. The asymptotic argument above is analytic. The exponents were selected after design from the two remainder terms.

## OPEN

Width and dimension have different costs. The retained dimension bound still exceeds the order √N needed to represent the input ladder. Determine if the gap is necessary with arbitrary classical feedback. Test imperfect within-sector rotations before interpreting these asymptotic costs as a laboratory protocol. Priority pending.
