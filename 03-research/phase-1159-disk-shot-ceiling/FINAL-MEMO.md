# CLOSED · Continuous risk before calibration

## Record check

[1152](../phase-1152-continuous-coherence-budget/FINAL-MEMO.md) allowed labels and bounded endpoint testing. Here take the unsigned disk, the fixed [1158](../phase-1158-blind-count-correction/FINAL-MEMO.md) collection map and independent copies. No alternate encoding of the missing rails. [Checks](checks/) and [screen](bibliography/).

## DSC1159A · PROVED · Circle test for disk recovery

Restrict x to exp(iθ) with uniform θ. In a two-dimensional subnormalized block with constant diagonal A,B and lower entry c exp(iθ), take the Hermitian score S with zero diagonal and lower entry 2ic exp(iθ)/(A+B), omitting zero blocks. Direct multiplication gives ρ′=(Sρ+ρS)/2 and Tr ρS²=4|c|²/(A+B). Use direct sums over orthogonal blocks and zero score for spectators. For independent copies use the sum of local scores since Tr ρS=0. Thus the quadratic cost adds. For any collective effect E, the derivative of its probability is Re Tr E Sρ and its square is at most Tr Eρ times Tr ESρS by Hilbert–Schmidt Cauchy–Schwarz. Summing gives classical Fisher information at most the total cost F. For general POVMs use the effect density relative to their trace measure on the finite input space. Parameter-independent channels pull measurements back to that space.

For any disk estimate v let R be its circular average squared error. Projection onto the disk costs nothing. Write u=(cos θ,sin θ), u′ its unit tangent and s the classical likelihood score. Periodic integration of the derivative of the likelihood times v·u′ gives E[v·u]=E[s(v−u)·u′]. Zero probabilities have zero derivative. Hence

    1 = E[(u−v)·(u−s u′)] ≤ √(R(1+F)).

So the worst disk risk is at least 1/(1+F), including biased estimators. Ignoring all data gives worst risk one.

## DSC1159B · PROVED · Collector ceiling

Use a=3/4, t=δ/128, p=1/4, M=D², b=q+τ(1−1/M) from [FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md). In the full unsigned source two independent rail pairs each contribute D blocks with entries (a,b,t exp(iθ))/(3D). Thus cost ≤8t²/(3a). Grant a flag for residual vacuum versus nonvacuum after the signed permutation average (seed erased). The latter, of probability ε≤1/1000, costs at most this full-source amount by pulling back any readout. Equivalently grant the untouched source on that flag. This includes the dilute aperture construction. Do not infer a classical flag from a coherent vacuum superposition without the averaging.

On vacuum residuals only head 3 to tail 2 survives. When both banks arrive the cost is 4p²t²/[3(a+b)] by the same blocks. When Alice arrives but Bob is lost, normalized register trace of each nonidentity Weyl vanishes. The remaining head and identity tail form a block with entries p(1−p)(a,q,t exp(iθ)/√M)/3 because the normalized diagonal tail weight is q and the partial trace of VV*/D on tail is I/M. Other sectors have zero derivative since losing Alice traces orthogonal orbitals. The total cost for N shots is bounded by

    F ≤ N·4t²/(3a) [p²+p(1−p)/M+2ε].

This grants arbitrary collective access to all captured modes before exchange, with fixed encoding and erased randomization. Replacing some shots by independent blanks or applying downstream adaptive controls cannot improve the bound.

For the narrower [1156](../phase-1156-passive-branch-calibration/FINAL-MEMO.md) record retain only accepted branches and a failure symbol. The failure probability is phase independent. Each vacuum branch has cost 4t²p²/[12DM(a+Mq)] by its displayed block. At most 2MD branches remain, so replace the first two terms in brackets by p²/2. This grants arbitrary terminal POVMs on retained states. It does not grant coherent access to the discarded branches.

## DSC1159C · PROVED · Finite-budget verdict

For N≤100000 the following are strict lower bounds on worst squared complex error, rounded down.

| Access | δ≤0.1 | δ≤1 |
|---|---:|---:|
| All captured modes, any D | 0.973 | 0.267 |
| All captured modes, D≥2 | 0.988 | 0.452 |
| Accepted exchange record and failure | 0.996 | 0.734 |

Thus in the weak regime even a perfect collective receiver at D≥2 can remove less than 1.2% of the unit worst risk. This excludes a large absolute disk-risk reduction there independently of the nuisance estimator. It does not exclude a large relative Fisher ratio, a different loss or a redesigned source. The full-strength bounds leave room for substantial improvement.

## Next decision · OPEN

Optimize source coherence under positivity and fixed marginal budgets rather than only refining readout. Compare with a matched signal-plane receiver and check whether the phase is invisible to one-body marginals. The identity Weyl leakage in B is a warning. No universal thermodynamic ceiling or hardware claim follows.
