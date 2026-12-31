# From binary decision profiles to one common normal return
## Record check
[Design](DESIGN.md), [priority](bibliography/), [1954 B–C](../phase-1954-testing-profile/LAW.md), [1828 H](../phase-1828-entropy-curvature/HYBRID.md), [2000 D–F](../phase-2000-restriction-equality/LAW.md). This is a synthesis of earlier testing and recovery results. Its generality depends on the arbitrary-type transfer in 1954. No novelty assertion.

## CR2001A · PROVED · Criterion
Let Φ:B→M be a fixed normal unital completely positive readout in Heisenberg notation, including an inclusion, and s a faithful normal state of M. Compress B to the support of sΦ as in 1828H. For any family of normal states ρ on M, of arbitrary cardinality, the following are equivalent.

1. One normal unital completely positive R:M→B satisfies sΦR=s and ρΦR=ρ for every member.
2. For each member and every rational 0<p<1 the optimal single-copy success for ρ versus s at priors p,1−p is unchanged by Φ.
3. For every member the integral over p of the success loss is zero.

Each prior and member may use its own effect, but the readout Φ must be the same. No ancillary systems, collective estimators or common final classical decision are stipulated. To undo compression extend R into the complementary output corner by a scalar state times its unit. No domination of ρ by s or finite D(ρ||s) is assumed.

## CR2001B · PROVED · Area and one pair
For Hermitian normal f put P(f)=sup_{0≤e≤1} f(e). Write Δ(p) for P(pρ−(1−p)s) minus its readout counterpart, the success difference since the default success 1−p cancels. Both success functions are 1-Lipschitz as suprema of affine success probabilities with slopes in [−1,1]. Thus Δ≥0 is continuous, proving equivalence of 2 and 3. A return pulls effects back, giving 1⇒2.

Put m=(ρ+s)/2, h=(ρ−s)/2. Then m is faithful and −m≤h≤m. By 1954C the entropy curvature drop for h at m is twice the integral on 0<z<1 of the testing drops for h−zm and −h−zm. They equal Δ((1−z)/2) and Δ((1+z)/2) respectively since P(−f)=P(f)−f(1). Hence

    K_m(h)−K_{mΦ}(hΦ) = 4 ∫₀¹ Δ(p) dp.

By 1828H there is a midpoint-preserving return R_ρ with half predual errors on BOTH states at most √(∫Δ), since their residuals are opposite and equal up to sign to the h residual. At zero area this fixes the pair exactly. This return can depend on ρ.

## CR2001C · PROVED · A common weighted estimate
Fix once and for all R_s from 1828H for Φ at s. For any normal state τ≤D s with D finite take C≥max(1,D−1), direction k=(τ−s)/C and write Δ_τ for the corresponding profile. For t≥0 let L(t) be the drop in P(τ−ts). The two profile drops in 1954C at s are L(1+Cz)/C and L(1−Cz)/C, the second defined as zero when t<0 because the sign is then definite. Also L(t)=0 for t≥D. Substitution gives

    ||τ−τΦR_s||² ≤ C² [K_s(k)−K_{sΦ}(kΦ)]
                   = 2 ∫₀^∞ L(t) dt
                   = 2 ∫₀¹ Δ_τ(p) dp / p³,

where p=1/(1+t) and L(t)=Δ_τ(p)/p. Norm here is full predual norm. The same map works for all dominated states irrespective of D. For a uniform prior grid covering [0,1] with spacing 1/n and maximum sampled loss ε, Lipschitz continuity gives Δ_τ≤ε+1/n. The last bound is at most ((1+D)²−1)(ε+1/n) because Δ_τ vanishes below 1/(1+D). This sufficient bound is not asserted sharp for finite grids.

## CR2001D · PROVED · Removing domination for the exact criterion
Assume zero area for ρ. Let T=ΦR_ρ on M be the normal unital completely positive map from B's pair construction. It preserves s and ρ. Approximate ρ in predual norm by states τ_n≤D_n s. Here is a construction. In the standard representation with cyclic separating vector Ω for s, take a unit vector representing ρ in the natural cone. Approximate it by normalized vectors A'_n Ω with A'_n in the commutant, using cyclicity for the commutant. Their vector states converge in norm by the two-vector difference inequality and are dominated by ||A'_n||²s by commuting with positive square roots.

For fixed n form Cesàro means of τ_n T^j for j=0,...,k−1. They are dominated by D_n s. Any weak-star cluster state in M* is still dominated by D_n s, hence normal by monotone convergence against s. Call it σ_n. Telescoping gives σ_n T=σ_n, and ||σ_n−ρ||≤||τ_n−ρ|| by contractivity, invariance of ρ and lower semicontinuity. The same pair return therefore fixes s and σ_n, implying all testing losses for σ_n vanish. Part C yields σ_n ΦR_s=σ_n. Pass in norm to ρ. There was no choice of R_s depending on the member, proving 3⇒1 even for uncountable families. No uniform quantitative passage with unbounded D_n is inferred.

## CR2001E · PROVED · Estimation and decision consequence
For a family containing a predual differentiable neighborhood of s, exact recovery also recovers its derivatives by bounded linearity. Pullback through tensor powers then preserves every bounded locally unbiased risk as in 2000D. More generally all shared-record strategies on any fixed copy count can be simulated by first returning the states, provided the strategy permits arbitrary normal channels with no extra implementation charge. The binary tests certify the readout, not mutual compatibility of their final optimal effects. In particular any entropy loss for finite relative entropy vanishes by data processing in both directions. The proof avoids subtracting infinities.

## CR2001F · NO-GO · Equal priors and estimation alone
Use the transverse family of 2000E with s at zero. For each single-coordinate displacement t, the difference ρ_t−s has only the X direction on that spin, so restriction to X preserves its norm. Even for the family consisting of s and all such coordinate displacements, all equal-prior comparisons to s and the full local derivative experiment along those axes agree in precision at all copy counts. Yet no common return exists by 2000E. Explicitly at p≠1/2 the weighted density pρ_t−(1−p)s has scalar coefficient 2p−1 and Bloch coefficients pt and (2p−1)b, all divided by two. For 0<|2p−1|<p|t| the success gap is (√((pt)²+(2p−1)²b²)−p|t|)/2>0. The axis family is a union of paths, not a full open neighborhood for this equal-prior assertion.

## CR2001G · NUMERICAL · Sharpness controls
For the fully erased fair classical bit s=(1/2,1/2), ρ=(1,0), the loss is zero up to p=1/3, then (3p−1)/2 up to 1/2 and (1−p)/2 thereafter. Its integral is 1/12 and the weighted right side of C equals 1, exactly the squared full norm of ρ−s. The midpoint return has half error 1/4, so B need not be tight. [Rational checks](checks/control.py) integrate the affine pieces and bracket the tilted-spin gap. [Output](experiments/control.txt).
