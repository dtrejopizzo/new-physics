# Finite collection with flag normalization
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LB](../phase-2411-local-bins/LAW.md), [WT](../phase-2410-weighted-tolerance/LAW.md). Gaussian mixture widths, pulse windows and the inverse-count estimate were chosen after design. The construction implements the grouped measurement, not an all-local wiring solution.

## GC2412A · CONDITIONAL · Interface
Keep LB's two arrays, target disk, four known phase settings, D=1024, ω=6/D, Γ=.24, γ≤10⁻⁸, T=28802, N=15000. The initial phase is encoded before the flight. Longitudinal motion on each guide is P²/(2K) on H²(R) with K=700000 and P=−i∂ on H¹. Assume a common longitudinal state independent of sites: a mixture of product minimum Gaussian packets of position variance one with mean positions in [−2,2] and mean momenta in K+[−20,20], allowing correlated means. Per electron the initial mean kinetic energy is at most ((K+20)²+1/4)/(2K). No positive-momentum projection is imposed. After collection use independent repetitions of an unknown joint survival flag law with probability p of both particles surviving, independent of sites, settings, phase and jump trajectories. Within-trial losses can be correlated. Assume p≥.85² for the prospective risk bound only. Keep phase and clock calibration, empty matched receiving guides and ideal final pointer reading. No thermal dark counts in this branch.

## GC2412B · PROVED · Finite instrument
Use LB's 30 active symbols plus overflow and a distinct erasure. At each station couple each of the 1025 incident guides to its own matched receiving guide for two time units after the mixing ramps. The resonant generator is the exchange matrix X on that pair multiplied by (π/2)min(s,2−s), 0≤s≤2. With uniform spatial profile the pulse area π/2 swaps the electron exactly up to a common phase. Apply the loss channel after this transfer. Use a 32-state pointer initialized to |0> (erasure) at each station. For symbol b=1,…,31 let P_b project onto the received sites of its bin and couple by
    Σ_b P_b ⊗ (|b><0|+|0><b|)
with a second identical two-unit envelope. Vacuum gives zero generator. On the one-particle sector this direct sum has norm one before the envelope. A pointer basis measurement thus gives the grouped projections and preserves orthogonal site labels inside each bin. The two pointer outcomes together need ten bits. In the uniform model further diagonal phase pinching after mixing cannot change these probabilities. No full index need be recorded. A shared pointer across a bank is an extra interaction resource, including for the 934-site overflow bank.

Make the mixing Hamiltonian compact by multiplying it by a mask equal to one on [−18,T+18]. For transfer and pointer use a common mask equal to one on [T−18,T+22]. Both have unit-width cubic shoulders as in AT. The support lengths are 28840 and 42, respectively. Thus acquisition ends at T+4, excluding preparation and pointer reset. Each station has mixing norm and temporal slew at most three and per-pulse peak and slew π/2. The masks are stationary. All additions are bounded operators on the kinetic domain, so the unitary propagators exist by the time-ordered series in the free frame.

## GC2412C · PROVED · Whole-record comparison
Under the uniform comparison, condition on random phase kicks and flag losses, or purify them with unchanged spatial motion. The ideal packet center differs from time t by at most 2+20(T+4)/K<3. Its position variance is 1+t²/(4K²)<1.01 by free Heisenberg evolution X(t)=X+tP/K and zero initial symmetrized covariance. Hence in every active interval the plateau contains the mean with margin at least 15. The outside norm is bounded by √2 exp(−225/(4·1.01))<2 exp(−55), by the two-sided Gaussian tail. This holds componentwise for the specified mixtures. It is an ideal-trajectory bound, not a support claim on the interacting state.

Duhamel against the uniform evolution costs at most the outside norm times the integrated control norm per guide array. Channel dilations or conditioning on the phase kicks preserve the estimate, since pinching is an average of site phases and masks leave the longitudinal free state unchanged in the comparison circuit. For losses one can route the whole guide to an unobserved copy, conditional on the flag. The sum over both arrays gives total variation ≤4 exp(−55)(3T+π) per trial by pure-state trace distance and convexity. For the projected estimate the squared loss is ≤4, so the N-trial risk penalty is bounded by 16N exp(−55)(3T+π), even when the actual aperture introduces extra missed flags.

## GC2412D · PROVED · Unknown efficiency
Let M be the number of trials in which neither pointer reports erasure. Overflow is a detection and contributes zero score. Average 2 exp(iθ)v/J over these M trials and project to the disk, with output zero when M=0. Here v and J are the exact active-cell score and information of LB. This divides by the empirical joint efficiency using the same N trials. Under the ideal comparison, conditional on the flags the selected inputs have their original distribution. The guarantee is unconditional and charges all attempts, including M=0. This normalization is for estimation, not a postselected locality test.

Let q=10⁻⁸T, δ the WT harmonic bound, and β² the squared gain bias bound of LB2411C. Conditional on M>0 the risk is at most β²+4[J(1+δ)+2q]/(MJ²). For integers m≥1,
    1/m ≤ 1/(m+1)+3/((m+1)(m+2)).
Integrating E[t^M]=(1−p+pt)^N against 1 and 1−t on [0,1] and extending the substituted integral to [0,1] yields
    E[1_{M>0}/M] ≤ 1/((N+1)p)+3/((N+1)(N+2)p²).
The zero event adds at most (1−p)^N. These terms with C give worst disk risk below .020 at the stated floor. No pilot budget for efficiency is required under the erasure assumption. Arbitrarily low p cannot be covered: at p=0 every record is empty and opposite inputs force minimax risk one.

## GC2412E · PROVED · Observable precision certificate
For any observed M>0 the same conditional second-moment bound before projection, or Markov's inequality applied after projection, gives a 1−α confidence disk about the estimate of radius
    sqrt((β²+4[J(1+δ)+2q]/(MJ²))/α).
Use the entire disk for M=0. In the ideal experiment this has coverage conditional on M without a lower bound on p. In the compact experiment subtract at most N times C's trial variation from unconditional coverage, not conditional coverage on a rare count. In particular M≥10800 suffices for the ideal conditional mean-square bound below .020. This does not identify site-dependent loss or calibrate signal-only phase shifts.

## GC2412F · NO-GO · Physical modes
On any r-dimensional bin at fixed longitudinal input, deterministic lossless transfer into a single particle mode with identical residual state would send r orthogonal vectors to parallel vectors, impossible for r>1 by preservation of inner products. More generally the output subspace including the environment must have dimension at least r. Thus the 32 classical outcomes are not 32 lossless quantum modes. The pointer construction retains the original spatial degrees of freedom. A dissipative absorber may export this distinction to an environment.

## GC2412G · NUMERICAL · Scope
[Exact certificate](checks/control.py) reproduces the LB cell bound and charges the aperture, zero event and inverse count. No experimental or priority certification.
