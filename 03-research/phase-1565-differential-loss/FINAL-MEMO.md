# CLOSED · Residual phase uncertainty and false acceptances
## Record check
[Screen](bibliography/). DERIVED. Reopen [1564](../phase-1564-relational-counter/FINAL-MEMO.md). Preserve the two-electron companion, post-capture phases, 100000 slots, thermal transfer assumptions and fixed source frame. The shrinkage, circular prior and tolerance grid were selected during analysis. Allow an arbitrary path of additional relative AB phases ε_i with |ε_i|≤δ, independent of randomized settings and preparation draws. The combined angle is the signal phase difference minus the companion phase difference, not a per-rail bound. No extra pilot or nuisance record.

## DL1565A · PROVED · Sharp asymptotic mismatch floor
In the ideal transfer experiment with known nonzero response and perfect final counters, the limiting minimax squared disk risk is

    sin²(min(δ,π/2)).

For a lower bound let x=min(δ,π/2), draw θ uniformly, and choose an independent fair sign σ. Set z=exp(i(θ+σx)), ε_i=−σx. Average the shared rail phases independently and uniformly per slot. By the charge selection rule of 1564 A even the full joint state then depends on θ only, since only z exp(iε_i) survives. These are admissible nuisance choices in the joint minimax problem. Conditional on θ the target has mean cos(x) exp(iθ) and squared spread sin²(x). Thus no measurement can remove that spread. This includes a receiver given every hidden bath word.

For δ≤π/2 take the bounded randomized complex score of 1564 C divided by its known gain, without flag weights. Its mean is z exp(iε_i). Multiply its sample average by cos δ and project onto the disk. Each rotated gain is within sin δ of one since 1+cos²δ−2cosδ cos ε_i≤sin²δ. Convex averaging preserves the bound and independent shot variance is O(1/N) uniformly, at most 64/(Nt⁴v²) for fixed visibility v>0. For larger δ use zero. This ideal limit holds with known scale, fixed positive transmission and no accumulation of physical transfer errors. It is not a large-N statement about the dispersive certificate.

## DL1565B · PROVED · Remaining finite information
At nominal t,b and unit companion visibility, grant the actual word W and unrestricted collective access before count loss. In the averaged experiment the informative two-vector block of 1564 C has mass S_W/2 and coherence modulus t²/8. Its angular SLD information is t⁴/(8S_W), even for unequal diagonals by the transverse derivative argument of 1564 B. W is independent of θ, so let I be the uniform average of these six values. Products add information. By the circular prior bound of [1553 C](../phase-1553-bath-pattern/FINAL-MEMO.md), estimating exp(iθ) costs at least B=1/(1+NI). Conditioning first on θ decomposes the squared error into sign spread plus the risk for its conditional mean. Rescaling estimates by cos x when positive gives the lower bound

    sin²x + cos²x B.

At cos x=0 it follows directly. Subtract the [1564 D](../phase-1564-relational-counter/FINAL-MEMO.md) penalty P for the actual minimax floor (transfer the bounded risk of each projected strategy before granting W in the ideal lower bound). This argument uses the specified balanced companion, without an independent phase oracle. Unit visibility and perfect counters are permitted in the uncertainty box.

## DL1565C · PROVED · Loss law and robust contraction
Allow independent misses on the eight final outputs, each efficiency in [η,1] with no dark counts. Independently randomize the two output labels of each pair by a physical swap and undo it electronically. With one electron in a pair this gives mean efficiency e_i equal to the detector average. A doubly occupied pair is unchanged as an occupation word, but the decoded sign from a single survivor is fair by the swap. Empty pairs cannot pass. Thus the product score mean acquires the factor ∏e_i and the phase rotation exp(iε). Assume efficiencies independent of chosen quadrature. In a double pair the probability of one survivor is at most 2(1−η).

For diagonal source word J and bath W put p_i=t 1_{i∈J}+b 1_{i∈W}. With companion word C in {A,B}, outside C each pair must contain a signal electron, contributing at most p_i. Inside C the pass probability is bounded by 1−p_i+2(1−η)p_i. Conditional independence gives their product. The squared score effect is diagonal: the randomized one-particle pass effect is scalar and the other pair occupation sectors are one dimensional. Average over J as in 1557 and sum over C (divide by two for its probability). The code upper bounds each factor by its nominal value plus .001 per membership since |2η−1|≤1. Use the resulting doubled pass mass in the weighted bound V of 1557 D. This includes extra electrons mistaken for four-electron events.

Let l=.099² v_min η⁴, h=.101², D=.58+.42·.04 and A₀=32V/(ND²). For δ≤.5 use c=1−δ²/2 and the global estimator of 1564 C with 1/m replaced by c k. Conditional on hidden labels and flags the weighted mean gain before contraction is a convex average of g exp(iε) with g in [l,h]. Squared bias after contraction is bounded by max over endpoints of 1+c²(k²g²−2kg). The good-event variance contributes at most c²k²A₀. The two quadratics cross at 2/(l+h), below which the l endpoint dominates. The h quadratic is increasing beyond that crossing. Hence the best nonnegative k for this bound is

    k=min(2/(l+h), l/(l²+A₀)).

Add 10⁻¹² for shortage and P for transfer. This optimizes the certificate only. No loss threshold follows from its failure.

## DL1565D · NUMERICAL · Decision
[Exact grid](experiments/local.txt). At 99 percent minimum efficiency, 90 percent minimum visibility and δ=.10 rad the physical upper is .099945 versus the unknown-phase smaller floor .173951. Against the stronger phase-informed floor .093242 this grid certifies δ=.05 rad at the same settings. With 95 percent efficiency and unit visibility δ=.10 still beats the unknown-phase floor. The 90 percent efficiency rows are inconclusive. At δ=.40 rad the resolved physical minimax floor itself exceeds .1544. This is a bound on the fixed reference architecture, not a comparison theorem against every alternative. Next test whether redundancy or a joint reference code controls false four-click events at lower efficiency. Priority, timing acquisition and all four gates remain OPEN.
