# When correlated read failures reveal or hide the environment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [independent calibration](../phase-2186-redundant-flags/LAW.md), [matched jitter path](../phase-2185-rotation-chords/LAW.md), [continuous embedding and prior](../phase-2184-orbital-orbit/LAW.md), [source audit](../phase-2181-lossy-audit/LAW.md). Internal proofs. Numerical examples exploratory. No priority assertion.

## BG2187A · CONDITIONAL · Location of the common failure
Use RF2186A's independent pairs in two positive-band orbital planes, common unknown marginal s on |s|≤.15, tensor T fixed and physical throughout that ball. Write h=−tr T/3. The source test has null h≤.686 and endpoint h=.70. Each independent Bernoulli p occupation, .47≤p≤.53, triggers a z rotation π+δ+ξ_i with common |δ|≤.2 and independent symmetric site jitters |ξ_i|≤b≤.2. Write c_i=E cos ξ_i. Independent complete survival has probability .9702². Bypass click feedback. Use local Pauli tomography on complete pairs as in RC2185D, keeping all labels. For any logged detector permutation work in one fixed assignment.

Each pair has an independent common live bit of probability λ in [.95,1]. Each site also has a private live bit with probability 1−β_i, 0≤β_i≤ε≤.05, independent across sites. Both levels are independent of occupations and signals. A read at site i is the product of occupation, both live bits and an independent detector success bit of unknown probability in [.95,1]. Use at least two attempts per site. The live bits are shared across all attempts within their scope, and are redrawn for each pair. No false positives. Jitter is independent of these bits. Private gates precede the repeated observations. A separate detector bypassing them changes the model. Two attempts per site mean four reads per pair, with two ancillary pointer electrons per pair under RF2186D's idealized circuit. No timing claim is made.

## BG2187B · PROVED · A common outage is estimable
Let A_i,B_i denote the first two reads on site i, r_i=p(1−β_i). Products below denote joint events. Independence gives

    λ=Pr(A₁)Pr(A₂)/Pr(A₁A₂),
    r_i=Pr(A_i)Pr(B_i)/[λ Pr(A_i B_i)].

Indeed the within-site coincidence contains one factor r_i, whereas the cross-site coincidence contains r₁r₂ and only one λ. All denominators are uniformly positive. Frequencies give mean squared error O(1/n) by clipping denominators below at .1, using bounded Bernoulli variances. These formulas distinguish a pair-wide outage from a shared site failure. In particular if ε=0 the load p is identified for every λ. With private failures the flags alone generally identify only r_i. Put r=max(.47,r₁,r₂); then 0≤p−r≤.53ε.

## BG2187C · PROVED · A signed channel inverse and a complex load diagnostic
Let C be the unconditional post-collision state on survival, C_i the state conditional on A_i, and C_12 that conditional on A₁A₂. A click certifies occupation and carries no information on the other occupation. Thus C_i is the state for a fixed occupied site i and the original mixture at the other. Inclusion and exclusion give

    ρ=[C−p(C₁+C₂)+p² C_12]/(1−p)².

This algebraic estimator uses overlapping events. It requires no pairwise independence between read errors if the detection masks are independent of the physical process and no dark counts occur. For known p the inverse works even for general output states indexed by the occupation pattern, provided both-vacant output is the input and the conditional output given that pattern is mask independent.

For any state use its Pauli correlation matrix T to define W=−(Txx+Tyy+i(Tyx−Txy))/2. Under local z rotations by angles θ₁,θ₂ it multiplies by exp(i(θ₁−θ₂)), by expanding the two circular Pauli factors. Let k=Re W(ρ), z=−Tzz (unchanged and observable), and D=W(C_12)=c₁c₂ W(ρ). Whenever D≠0,

    L₁=W(C₂)/D,   L₂=conjugate(W(C₁)/D),
    L_i=p−(1−p)exp(−iδ)/c_i.

Each ratio replaces one occupied transverse multiplier by the unconditional multiplier. This exposes an internal calibration on the open set Im(L₂−L₁)≠0: the line through L₁,L₂ intersects the real axis at p=(Re L₁ Im L₂−Im L₁ Re L₂)/Im(L₂−L₁). The denominator can vanish for equal attenuations or zero offset. This diagnostic is not a uniform inverse.

## BG2187D · PROVED · Sharp reconstruction rate with two outage levels
For h≥.65, k≥.625 by XS2172B, so |D|≥.625×.98². The quantities L_i have real parts below .08. At either site,

    (1−|L_i|²)/(2(1−Re L_i))
      = p−(1−p)²(c_i⁻²−1)/(2(1−Re L_i)).

This proxy errs by O(b²) since c_i≥1−b²/2. The estimate r in B instead incurs bias at most .53ε. A separate m-sample Bernoulli p calibration gives mean squared error O(1/(m+1)) with a default for m=0. Choose the best bound using b,ε,m, clip p to its allowed interval and use C. All observable entries are bounded conditional moments with uniformly positive event probabilities. Empirical Pauli reconstruction has mean squared error O(1/n) as in RC2185E. Denominator clipping or closest feasible moment fitting (at most twice the empirical discrepancy) preserves that order for the indicated Lipschitz maps. Correlation between estimates does not affect this norm argument.

The minimax squared marginal error has order

    1/n + min{b⁴, ε², 1/(m+1)}.

For necessity use the unrotated input prior bound OO2184G and the path in F at p=.50 in the high-quality model, c=1−min{b²/4,ε/2,.01/√(m+1)}. Here p−r'=(1−p)(1−c)/(2c) with r' the other load. The private failure probability (p−r')/p is at most ε, and arccos c≤b. Both loads are allowed. Every signal and read law agrees, and RF2186C's Bernoulli square-root estimate gives total variation below .01 for the m additional samples. The marginals may be separated by .15(1−c). Nearest-point testing gives the lower order, with zero second term covered by the prior alone. This worst-case result includes the singular set of C. Arbitrarily many repetitions behind the same private gates cannot remove it.

## BG2187E · PROVED · A source score that does not require identifying p
Define

    u=max{cos b, .47/(.47+1.06ε)},
    Δ=.70(1+2u²)/3−.686.

On |D|≥.5 put f_i=max{1, |L_i−r|/(1−r)} and form the observable score (z+2 Re D f₁ f₂)/3. To handle all nulls multiply the score by a cutoff which is zero below |D|=.5, linear to one at .6 and one thereafter. Set the result to zero on the zero region. This is Lipschitz on the compact observable parameter set. In particular at the endpoint the cutoff equals one since k=.70 by whole-ball positivity and c_i≥.98.

Put d=p−r. By the triangle inequality and its reverse,

    1 ≥ c_i f_i ≥ max{c_i, (1−p−dc_i)/(1−p+d)}
                 ≥ (1−p)/(1−p+2d) ≥ .47/(.47+1.06ε).

The upper bound uses c_i≤1. The second lower bound is the intersection of the increasing and decreasing functions of c_i. Clipping f_i at one is essential. Hence c_i f_i≥u. For k≥0 the score before cutoff is at most h, and for k<0 at most z/3≤.70/3. Thus under the null the clipped score is at most .686. At h=.70 we have z=k=.70, so it is at least .686+Δ. For Δ>0, test halfway between. The same bounded moment estimates as in D, now with the cutoff, give uniform squared score error O(1/n) with constants independent of Δ. Chebyshev gives size ≤.05 and power ≥.95 for n≥C/Δ² for some uniform finite C, as well as consistency at fixed positive gap. This is an order bound and does not assert a particular feasible count.

## BG2187F · NO-GO · Matching every repeated read and the quantum output
Take p=.53 (or .50 in D), and choose c with cos b≤c≤1. In model A take isotropic T=−.70I, symmetric independent offsets ±arccos c at δ=0, and the same private failure probability at both sites

    β=(1−p)(1−c)/(2pc),   r'=p(1−β).

In B take p'=r', no private failures, zero phase noise, and incident parameters s'=Ls, T'=LTL with L=diag(c,c,1). Both use identical common gates and detector coins. In the uses below r'≥.47. Both sources are physical on the whole ball: the unpolarized dephased state has minimum eigenvalue .075 and the marginal perturbation has norm at most .075.

Condition on the two latent products occupation times private live bit. Their laws are independent Bernoulli r' in either model. On product one, A multiplies transverse components by −c and B applies −1 to an input already multiplied by c. On product zero, the vacancy probability in A is g=(1−p)/(1−r'), satisfying g−(1−g)c=c. B leaves the attenuated input alone. Axial components agree and the same maps act on both tensor indices. Consequently every conditional post-collision state agrees before any terminal operation. The common outage and all repeated flags can now be generated identically. This equality also covers arbitrary collective processing after the fixed collision.

If Δ≤0 choose c=√.97. Both the jitter bound and β≤ε hold by the definition of u. B has h=.686 whereas A has h=.70. Any size .05 test then has power at most .05 on this alternative, without extra calibration. Thus the impossibility region requires BOTH

    b≥arccos √.97,    ε≥(.47/1.06)(1/√.97−1).

The second threshold lies strictly between .006804431 and .006804432. The criterion is for uniform certification with unknown rates. It does not say that every instance at or above the threshold is ambiguous.

## BG2187G · PROVED · Cost of approaching the boundary
For Δ>0 choose c=u at p=.53 in F. The simulated B input has h=.686+Δ and z=.70. Compare it at s=0 to a null with the same load, deterministic collision, no private failure and identical other nuisances, changing only k to (3×.686−.70)/2. Its zero-marginal minimum eigenvalue is still .075. A test of the observed laws can be simulated by the same channel on the two B-side inputs. The latter are Bell diagonal with probabilities

    (S,.85−S,.075,.075),     S=(1+3h)/4.

Put S₀=.7645, S₁=S₀+.75Δ. The one-pair square-root overlap is
A=√(S₀ S₁)+√[(.85−S₀)(.85−S₁)]+.15. By Cauchy–Schwarz on sums and differences of square roots, the classical total variation on n independent inputs is at most √(1−A^(2n)). Every joint measurement is a randomized rule on these diagonal strings. Required power minus size is at least .90, hence A^(2n)≤.19 is necessary.

Also the squared distance of the two square-root vectors is ≤2(.75Δ)²/(4×.075). Since 1−A^(2n)≤2n(1−A), necessity gives nΔ²≥.216. Together with E, the optimal sample size for the fixed test guarantees is Θ(Δ⁻²) as Δ decreases to zero. No sharp leading constant is inferred. These statements allow arbitrarily many downstream copies of the same classical occupancy flag, without external calibration or access before the private gate.

## BG2187H · NUMERICAL · Finite exclusions and limits
[Replay](checks/control.py) and [results](experiments/control.txt) use b=.2 for the count rows. Since cos(.2)≤1−.2²/2+.2⁴/24<.981, the rational private-gate term dominates for each positive-gap row. One basis point is .0001. At 55 basis points the necessary count is at least 129489 pairs. At 60 it is at least 342995. These are lower bounds even with ideal signal survival, not achievable budgets. The previous 88000-pair construction assumed no private gate. It cannot be extended uniformly to these cases at this jitter allowance.

For A the replay rounds each square root down at scale 10²⁴, then uses repeated squaring with downward rounding. A reported count N only asserts that the lower enclosure of A^(2(N−1)) exceeds .19. An earlier search bracket stopped too soon near 68 basis points. The replay now checks the upper bracket and uses a rational increment in the irrational threshold enclosure, replacing an inexact floating increment. The grid checks exercise identities, while the continuum proofs are in B–G.

Next test an independently monitored private gate or a second detector path outside that gate and price the extra observations. The shared-outage inverse relies on independent occupations and fresh pair gates; persistent outages and correlated loading remain outside it. No timing, independent priority or universal uncertainty claim is made.
