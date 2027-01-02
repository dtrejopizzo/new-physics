# Full pairing profile under preassigned passive readout
## Record check
[Screen](bibliography/), [design](DESIGN.md). Reopen [RD2417F](../phase-2417-replica-drift/LAW.md) by retaining the matrix operator norm and charging the observation dimension.

## AR2418A · CONDITIONAL · Experiment
Use RD2417A with N signal and M separate trusted pilot pairs. Each trial observes the two occupations of any orthonormal output modes after passive mixing across the two copies, with optional empty modes. No intertrial mixing. Schedules may be randomized independently of the states but fixed before observing signals. Allow pilot-dependent signal design. The loss is squared ℓ² distance of the entire anomalous array modulo a common phase. On L²(I) choose a countable orthonormal basis starting at 0. Enumerate all unordered pairs, putting (0,j) at 2j−1 for j≥1 and enumerating all others in even slots. Require squared norm ≤1 and squared tail after L entries ≤L^(−2s) for every L≥1, fixed s>0. This is basis-dependent regularity, not an energy constraint. The model admits all even states meeting those conditions.

## AR2418B · PROVED · Operator noise
Use the independent upper-triangle design and Hermitian Y of RD2417C with D entries of the profile and n trials per setting. For E=Y−vxx*, unit complex u, u*Eu is a centered sum of independent bounded variables. Its sum of squared ranges is ≤64/(3n) since each of 3n Bernoulli weights per entry is bounded by 8|u_i u_j|/(3n) and the upper triangular sum of |u_i u_j|² is ≤1. Thus the two-sided tail at t is ≤2 exp(−3nt²/32): the log mgf has second derivative the tilted variance bounded by range squared over four, so integrate twice and optimize the exponential bound.

A maximal 1/4-separated unit net has ≤9^(2D) points by disjoint radius-1/8 balls inside radius 9/8. Approximating a norm-attaining eigenvector loses at most ‖E‖op/2 by triangle inequality. Therefore E[‖E‖op²]≤128(log 2+2D log 9+1)/(3n) by integrating the clipped union tail in squared threshold.

The leading positive fit yy* has residual operator norm ≤‖E‖op: negative eigenvalues are bounded below by −‖E‖op and a second eigenvalue above ‖E‖op would give a Rayleigh quotient that large in x-perp. The fit differs from vxx* by rank at most two, hence Frobenius error ≤2√2 ‖E‖op. Applying RD2417C's orbit and pilot inequalities, then extending by zeros, gives risk
    O(D^(3/2)/(b√N) + 1/(b²M) + D^(−2s))
when N≥3D(D+1)/2 and M≥3. Zero estimation always costs ≤1.

## AR2418C · PROVED · Adversarial continuum states
Use the first d+1 modes on each rail, vacuum on the orthogonal complement. For independent fair signs ε_j set w=Σ ε_j e_j/√d, j=1,…,d. In the modes 0,w take the maximally mixed two-mode density plus real coherence t between vacuum and double occupation, 0≤t≤1/4. Eigenvalues are 1/4±t and twice 1/4. Tensor the remaining d−1 active modes with normalized identity. The normal covariance is half the active projection. The only pairing entries are t ε_j/√d at (0,j) by basis rotation. Choose
    t²=min(1/16,(2d)^(−2s)).
All tail inequalities hold. This embeds finite normal states for arbitrarily large d in one fixed continuum experiment. Expected particle count grows with d.

## AR2418D · PROVED · Uniform information budget
Fix visibility b with the common twirl and relative signs of RD2417D. Compress the chosen two outputs to the active space of both rails. Diagonalize their 2 by 2 Gram matrix by rotating the two outputs. Coincidence is invariant under this rotation since double occupation projects onto the exterior square. The rotated annihilators have active parts √λ₁ c, √λ₂ d' for orthonormal c,d' and eigenvalues in [0,1]. Vacuum terms vanish in normal order. A zero eigenvalue gives zero coincidence. The original singles are sign independent by normal covariance.

Compared with t=0 the coincidence change is
    Δ=2 λ₁λ₂ b t² Re(conj(A) B),
where A,B are overlaps of c∧d' with the unit wedge 0∧w in the respective rails. Indeed within-rail number-neutral moments are unchanged by the off-diagonal perturbation, split neutral terms use the unchanged singles matrix, odd terms vanish and only the two pair transfers remain. Each overlap is a signed sum with coefficient squared norm ≤1 divided by √d by orthogonal projection. Its fourth moment is ≤3/d² by expanding and retaining only paired indices (each of the three pairings contributes at most 1/d² in absolute value). Hence E_sign Δ²≤12(λ₁λ₂)² b² t⁴/d².

All four original cells shift by ±Δ. At zero their probabilities are ≥λ₁λ₂/4: coincidence equals that value by the tracial occupations, each single mean is ≥min(λ₁,λ₂)/2, and the empty probability is (1−λ₁/2)(1−λ₂/2). Thus sign-averaged KL to zero is ≤192 b²t⁴/d² by log u≤u−1 and chi-square. Zero determinant gives identical laws. Conditioning on the design and pilots preserves the uniform sign prior. Independence adds KL, and subtracting mixture KL to zero gives mutual information at most 192 N b²t⁴/d². Signal-adaptive settings would invalidate this prior averaging.

## AR2418E · PROVED · Orbit testing
Decode an arbitrary estimate to its nearest sign orbit. Loss below t²/16 forces decoded distance below t/2 by triangle inequality. For Hamming distance h the squared orbit distance is 4t² min(h,d−h)/d. Under independent signs and record, success within h or d−h ≤d/16 has probability ≤2 exp(−d/4) by the bounded sum bound of B. Under the true joint law its probability p therefore satisfies
    p(d/4−log 2)−log 2 ≤ I
by grouping KL on success and failure (convexity of u log u) and bounding binary entropy by log 2. Choose d=ceil(32 max(1,(Nb²)^(1/(4s+3)))). Then I≤192d/32³ and p≤1/2. Worst risk is at least t²/32.

## AR2418F · PROVED · Sharp rate
Take D=floor((Nb²)^(1/(4s+3))) for large Nb² in B. The single-pair pilot alternatives of RD2417E lie in the class at index one. Combining their lower bound with E and using zero estimation for small budgets gives minimax squared orbit risk of order
    min(1, (Nb²)^(−2s/(4s+3)) + 1/(Mb²)).
Constants may depend on s. Zero budgets use infinite reciprocals. The lower construction requires a positive fraction of the early coordinates sharing a mode. No assertion for arbitrary orderings, bounded total energy, adaptive designs, collective quantum measurements or contextuality follows.

## AR2418G · NUMERICAL · Checks
[Controls](checks/control.py) exhaust finite sign moments for complex test coefficients and test cell floors and entropy constants exactly. They do not establish the asymptotic theorem.
