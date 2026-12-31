# Exchange during a finite parity contact
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PV2071B–F](../phase-2071-parity-preview/LAW.md), [AA2070A–E](../phase-2070-adaptive-access/LAW.md), [AR2068B–E](../phase-2068-angle-risk/LAW.md). Reopen 2071-1 with continuous thermal exchange. The common-offset bound and channel simulation were developed during analysis. Priority open.

## TC2072A · CONDITIONAL · Two operating regions
Keep the AR2068 experiment, continuous phase and sign-specific gain and background box. Introduce the matched baths in B. With total exposure t=τ+L including contact τ and finite switching delay L, a sufficient box is
    λt ≤ .0005,  βt ≤ .0001,  γt ≤ .0005.
Retain the .04 radian contact tolerance and .0005 tag error of PV2071. Then worst risk is below .024126 with 22000 phase requests and one additional pointer per shot. Conversely when exp(−(λ+γ)t)≤.24987 the .0244 target is impossible even with unrestricted final access in the finite-memory model below. The intervening region is open. These are model specifications, without measured material parameters.

## TC2072B · PROVED · Evolution during storage
Use the commuting Z-pointer Hamiltonian of PV2071B with arbitrary absolutely continuous control rates of the stated areas, zero during L. On both stored modes use independent loss and injection Lindblad terms α D[a_j] and β D[a_j†], with D[J]ρ=JρJ†−{J†J,ρ}/2. Put λ=α+β. Add dephasing γ(Δρ−ρ) with Δ endpoint occupation pinching. Rates are constant and common to both settings, unknown to the estimator. Pointer, bath and selection records are fresh each trial, bath outcomes inaccessible. Measure the pointer at τ, keep the classical tag and allow only passive storage until the final axis choice. There is no direct signal readout before t.
In each remote block the diagonal register populations after tracing the pointer obey two independent classical two-state chains conditional on initial occupations. Indeed the diagonal Hamiltonian induces only pointer commutators on each such block, and each jump changes one bit with its given rate. Conditional final means are e n_j+q for initial bits n_j, e=exp(−λt), q=β(1−e)/λ (zero if λ=0), by solving the scalar rate equation. The product transition follows by commuting single-bit generators. Pointer measurement when ignored does not affect this marginal.

## TC2072C · PROVED · Exactly surviving phase
For the pointer-valued 10,01 block the jump gains vanish because the two bit strings disagree at each site. Anticommutators give −λ times the block and pinching contributes −γ times it. Left and right pointer rotations therefore act as in the isolated calculation with a scalar factor p=exp(−(λ+γ)t). The reported odd contrast is exactly PV2071C with ed replaced by p. No other block feeds imaginary coherence. An initially diagonal register stays diagonal even conditional on a tag, so any singles produced by exchange have zero imaginary-axis expectation. Thus w≥.998 by H. This does not commute the tag distribution past a loss channel.

## TC2072D · PROVED · Mean and moment with refill
Use the unmodified statistic U of PV2071D and its notation N,A,T,B,L₁,c,l,k. From B,
    E n=eN+2q, E cn=e(2bL₁+sb)+2qL₁, E[n(n−1)]/2=e²A+eqN+q².
The mean is (w+l/2)B+l(1−e)N/2−lq. Subtract l(1−e)·.18/2−lq in the proof only. Its signed sample contribution cancels exactly by equal quotas. This requires matched storage across signs even though input calibration differs. With z=.0005 and Q=.0001, e≥1−z, q≤Q. Since i² is at most the final singles indicator, E i²≤T+4zA+2Q. Hence
    E U² ≤ T+4zA+2Q + l²[L₁−(1−z)(2bL₁+sb)+(N+2Q+2(A+QN+Q²))/4]
             +2l w(b−.5)B.
This uses the raw second moment to bound variance, unaffected by centering.

## TC2072E · PROVED · Uniform risk and request count
Apply PV2071E with centered bias using (N−.18) in place of N and D's second moment. The same endpoint convexity holds. The bias and its first two derivatives remain bounded by 2,3,2 using |N−.18|≤.18 and PV2071E's derivative bounds. Extra moment terms have scaled second derivative below .001 by the same bounds and the original scaled moment bound below one leaves ample slack in curvature 40. H gives grid ceiling .024 plus interpolation .000125.
A jump during the pulse can alter the tag even if the final register is empty. From initial populations the probability of any exchange is at most 2λτ by the total rate bound. The no-exchange contribution to the tag is bounded above by the isolated probability since each occupation's no-jump attenuation is scalar and ≤1. Thus the report rate is at most T+.04²+.0005+2λτ<.202. The AA2070F overflow argument costs at most 2.56 exp(−2·1800²/100000)<10⁻¹⁸ in risk. Extra pointer costs remain as in PV2071F.

## TC2072F · PROVED · Sharp pulse time
For a zero-endpoint rate with absolute peak Ω and almost-everywhere slew bound S, the upper envelope is min(Su,Ω,S(τ−u)) at time u. Integrating it gives Sτ²/4 up to τ=2Ω/S and Ωτ−Ω²/S thereafter. The envelope itself attains the bound and scaling it down realizes smaller areas. Thus for positive area a the exact minimum duration is
    τ*(a)=2√(a/S) for a≤Ω²/S, and a/Ω+Ω/S otherwise.
Run both contacts in parallel at the larger required duration. This is a peak and slew limit, not strict band limitation. In arbitrary time units Ω=4, S=16, L=.25 permit nominal π pulses at τ=1.04. Rates λ,γ≤.00038 and β≤.00007 then suffice subject to β≤λ. This example specifies actual areas π. To accommodate every allowed area under the same caps use τ*(π+.04) and recheck the exposure.

## TC2072G · NO-GO · Strong noise by stochastic simulation
For fixed input-independent apparatus parameters simulate the entire output, including the tag and final register, using AA2070B. Before each input draw an independent coin with probability p from C. Request full access on heads and real access otherwise. Both options can measure the initial charge without disturbing the block input. On sectors zero and two apply the true channel irrespective of the coin. On singles, no exchange has probability e independent of the state, since total departure rate there is λ. With no exchange the independent dephasing process has no pinching event with probability exp(−γt). On heads apply this joint no-event channel normalized by p, namely ideal pointer evolution and report processing. On tails sample the complementary conditional channel using endpoint populations alone. This works because any first exchange or pinching kills the 10,01 block even with the pointer attached. Equivalently its channel contribution on that block is zero by C. Diagonal probabilities are identical for real and full access. Degenerate coin branches of zero probability are omitted.
Thus every allowed subsequent finite-memory strategy is reproduced with uniform expected cost 100000p. By AA2070E an expected budget ≤24987 cannot reach .0244. This proof does not give the simulator hidden input calibration. For F's caps, if λ+γ≥1.1 then even the minimum permitted area π−.04 makes p<.24987. The exclusion assumes the same storage time for both settings and no early phase extraction.

## TC2072H · NUMERICAL · Replay
[Source](checks/control.py), [output](experiments/control.txt). PV2071H interval controls with updated moments and offset. The timing check bounds π by alternating arctangent sums using π/4=4 atan(1/5)−atan(1/239), obtained by tangent doubling twice and subtraction in the first quadrant. A positive Taylor partial sum lower bounds the exponential for the exclusion. Rates are illustrative. No laboratory data or hypothesis of a protected contact enters the certificate.
