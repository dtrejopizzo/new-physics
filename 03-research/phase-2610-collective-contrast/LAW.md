# Exact collective cost of digitizing a phase monitor early
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DN2609C](../phase-2609-delayed-noise/LAW.md), [PM2595B](../phase-2595-mismatch/LAW.md). Reopen 2609-3. At finite contrast joint effects can correlate the observed signs. The argument bounds the joint score without assuming conditional independence of the observed signs given the early message.

## CC2610A · CONDITIONAL · Experiment
Use DN2609C with the same continuum electron statistic, one extra equatorial monitor electron per pilot, uniform latent phase, known hit probability 0<q<1 independent of contrast, and independent axes X,Y of probabilities p,1−p. The axes and scores are hidden until every early monitor has been converted to one classical transcript. No access to the realization log. Let t=r/2 and p*=max(p,1−p). Take |r|<1 as a statistical extension and restrict physical claims to achievable r. All Fisher informations are for r unless explicitly for t. The theorem is for n independent preparations, including misses.

## CC2610B · PROVED · A projection inequality for correlated signs
Fix any m-qubit state ω independent of t. Draw independent axes J. Measure the sharp Pauli observables to obtain latent signs X_i in {−1,1}. These signs can be arbitrarily correlated as allowed by ω. Conditional on X,J produce independent records S_i with P(S_i=s)=(1+s t X_i)/2. Only S,J are observed.

For any real statistic g(S,J) held fixed when differentiating, define
    D_i = E[(g(S_{−i},+,J)−g(S_{−i},−,J))/2 | X,J],
where the indicated sign is inserted at position i. This depends only on X_{−i},J. Differentiating the finite product gives
    ∂t E g = Σ_i E[X_i D_i] = Σ_i E[m_i D_i],
where m_i=E[X_i | X_{−i},J]. For each fixed X,J the centered signs S_i−tX_i are orthogonal with variance 1−t². Their inner products with g are (1−t²)D_i by the two-point law. Subtracting their orthogonal projection gives
    (1−t²) Σ_i E[D_i²] ≤ E Var(g | X,J) ≤ Var(g).
By Cauchy-Schwarz, Fisher information for t is at most Σ_i E[m_i²]/(1−t²): take g equal to the observed log derivative evaluated at the operating point, so both its frozen expectation derivative and variance equal Fisher information. All conditional sign strings have positive probability after the binary noise.

Now fix J_{−i}, X_{−i}. Their marginal does not depend on J_i because summing the two local projectors gives identity. Partial projection of ω on the other sites, traced there and normalized, gives a single-qubit state with Bloch vector u. Thus E[m_i² | J_{−i},X_{−i}]=p u_x²+(1−p)u_y²≤p*, using |u|≤1 from positivity. Consequently the joint information for t is at most m p*/(1−t²). This bound uses no product assumption on ω. More generally the same step for independently drawn unit axes a gives λ_max(E[aaᵀ]) in place of p* as an upper bound.

## CC2610C · PROVED · Sharp law for all n
For any early POVM effect E the outcome probability is Tr(E)/2^n independent of settings, hits and t before signs are given. Conditional on that outcome and the hit subset, trace the nonhit factors out of E/Tr(E) to obtain ω. Indeed the conditional probability for the hit signs is
    Tr[ω · (⊗_{i hit} ((I+s_i t σ_{J_i})/2))],
by DN2609C's conditional monitor states and uniform sign probabilities before reading the monitor. This is precisely B's classical noise representation by spectral expansion of each factor. For continuous records use effect densities with respect to the trace measure (each entry is absolutely continuous in finite dimension). Average B over outcomes and hit subsets of mean size nq and use dt/dr=1/2. Measuring every monitor along the more frequent axis attains the upper bound: each matching hit contributes 1/(4−r²), other hits contribute zero. Late measurement in the announced basis attains the full commuting-block optimum of DN2609C. Hence

    F_early = n q p*/(4−r²),       F_late = n q/(4−r²).

For 0<p<1 and r nonzero equality on the early side forces almost every normalized effect to be a product of eigenstates of most frequent axes (either axis in a tie). In fact every singleton hit subset has positive probability. For a one-site marginal u its information for t equals Σ_j p_j u_j²/(1−t²u_j²). Equality with p*/(1−t²) requires each nonzero component of positive weight to have modulus one and the weighted square sum to equal p*. This forces a pure marginal at each site. Positivity then forces product support: a projector onto the complement of each pure marginal has expectation zero, so annihilates the joint support. Conversely any resolving POVM of these product effects attains equality by conditional factorization. At zero contrast a fair tie also permits other equatorial pure directions.

## CC2610D · NUMERICAL · Controls and a storage crossover
[Exact checks](checks/control.py) compare product effects with Bell effects. For a Bell effect and two hits the equal-axis sign law is (1±s₁s₂t²)/4 and different axes give uniform signs, by its Pauli correlations. Its information for t is (p²+(1−p)²)4t²/(1−t⁴), strictly below B for |t|<1 because p²+(1−p)²≤p* and 2t²<1+t².

CC2610G · PROVED (post-design extension). If independent storage on each monitor is unital and maps X,Y to νX,νY for known ν in [0,1] with no side output, substitute νt and include the derivative factor ν². The delayed value becomes nqν²/(4−ν²r²). It exceeds immediate optimal compression exactly for ν²>4p*/[4−(1−p*)r²]. At r=0 and fair axes the amplitude threshold is 1/√2. This compares two fixed storage policies, without optimizing hybrid instruments.

## CC2610E · NO-GO · Timing and scope
For p=1 a known axis makes early measurement sufficient at every r. Disclosing the entire axis string in advance also makes the local matching measurement possible for any p. Consequently this factor of two is not a universal advantage for a freely programmed calibration task. No claim is made about unrestricted electron measurements, the efficiency of phase reconstruction at finite sample size or a violation of preparation uncertainty.

## CC2610F · NUMERICAL · Replay
[Receipt](experiments/control.txt) covers rational probabilities, contrasts and storage comparisons. Priority and independent proof audit remain open.
