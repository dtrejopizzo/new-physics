# Electronic posterior comparison over an adaptive frequency interval

## Record check

Reopen [737-10](EDGES.md) by exploiting the conditional likelihood rows. [FDO2–3](../phase-039-training-cost/ORDER.md) already contains the replacement argument for one affine parameter. Here the comparison experiment is synthetic, dominates an entire frequency interval and survives a common translation of four input coordinates. [Search limits](bibliography/README.md), [check](checks/order.py), [receipt](experiments/order.txt). Choices of cut, interval, witness, translation and paid schedule followed exploration. No priority claim.

## FBR13 · NO-GO · The simple joint minorant still falls short

At frequency 1.25 let K_ij be the squared norm of the edge vector in FBR11. The explicit simultaneous minorant of FBR12 equals 4 Σ_{i<j} π_i π_j K_ij. Split the 68 indices by parity except for moving vertex 67 to the even side. The original parity split failed the desired bound. The check uses FBR11's closest Bernoulli parameters with error ε times the larger absolute non-intercept row input sum. Every same-side K is below .00332 and every opposite-side K below .01337. For independent indices of law π the probability of crossing the cut is at most half. Hence the minorant is at most .01669 for every prior. This limits this specific formula, not FBR12's recursion.

## FBR14 · PROVED · A virtual repeated click bounds the full posterior

Use the FBR11 input points x,y at indices 8,27 and physical disk targets z,u. On θ(s)=(1−s)x+sy for 0≤s≤1 consider a synthetic click of probability P+gs with P=.021329 and g=.0009964. Let an available physical row have probability p+hs. It suffices to verify

    h² (P+gs)(1−P−gs) ≤ g² (p+hs)(1−p−hs)

at s=0 and 1. Both quadratic terms cancel, giving the inequality throughout. This implies quadratic Bayes dominance for every prior on the segment and every bounded vector target U(s). Indeed the decrease of expected posterior squared error from a physical click is

    ||Cov(U,s)||² h² / [(p+h E s)(1−p−h E s)]

by conditioning on its two outputs. The virtual decrease is at least as large. To compare N independent virtual clicks with an arbitrary adaptive physical policy, replace the last remaining physical click at each step. Condition on earlier physical history, private seeds and the subsequent independent virtual outputs, giving one common prior before comparing the replaced click. Iteration yields a lower bound on physical risk from the optimal virtual posterior. No assertion of stochastic simulation is needed.

The check verifies all four physical rows at every frequency in [1.25,3] with the [FBR7](MIXTURE.md) 24000-cell allowance. In a frequency cell of length L use E=.0000004+L²/32. For nominal endpoint row a, upper-bound |h| by |a(x−y)|+E||(x−y)[1:]||₁ and lower-bound each endpoint mean by its nominal value minus E times the corresponding absolute signal and gain sum. These tests extend between endpoints by convexity of squared shift and concavity of variance at the interpolated lower mean, since actual means lie below half. The check retains the common row in the shift, avoiding two independent quadrature errors. Forty cells cover the interval.

For equal mass at x,y let A_k,B_k be the binomial probabilities of k virtual clicks in N=100000 trials under P,P+g. Direct conditional variance gives the exact virtual Bayes error

    ||z−u||²/4 Σ_k 2 A_k B_k/(A_k+B_k).

Dropping all but 1300 through 3100 and using positive successive binomial ratios gives a lower bound above .017060. This exceeds the .017022 mixed upper certificate even at the frequency where both FBR11 and FBR13 fail. This conclusion uses the full virtual posterior rather than its affinity.

## FBR15 · PROVED · Continuous input law and three paid changes

Independently translate both endpoints in (d,η,ηz) by the same random vector (D,G,−S,T), uniform on the product

    [.00029,.00035] × [0,.0001] × [0,.02] × [.10,.14].

Select either translated endpoint with equal probability. This law has a density in all four input coordinates and a two-dimensional disk marginal, since gain is positive. All box vertices satisfy the calibration inequalities and the convex cone ||ηz||≤η, hence so does the hull. Give the rival the translation for free. For each fixed translation the physical click slope is unchanged and the intercept increases: c≥0, |X|≤.014 and Y≥0 by the same cell enclosure, so D+Gc−SX+TY≥.00001. Means stay below half by the load bound. Thus the same virtual click still dominates, even for policies using the revealed translation.

Write Z=z−u and η_x,η_y for the two gains. Before adding G the new target difference has projection on Z at least ||Z||² plus

    (1/η_x−1/η_y)(.10 Z₂−.02 Z₁),

with both components positive. Increasing gain by G changes either target by at most .0001/.9 since it was in the disk. Subtract 2||Z||·.0001/.9 from the displayed increment to obtain m>.00025. By Cauchy the squared separation increases by a factor at least (1+m/||Z||²)². Consequently Bayes risk under this single continuous law exceeds .01710 for every policy adaptively choosing both pulse and frequency anywhere in [1.25,3]. The same bound holds for worst disk risk. This uses an oracle only to lower-bound the rival's risk. There is no promise of two known states to the actual receiver.

With 100 slots lost at each change, the FBR4 counts become (28544,33928,29292,7936). Including overhead these sum to 100000. The FBR8 count ratio scales the upper bound to below .017075. The rival gets all 100000 clicks without overhead. Settling must restore the known stationary transfer. No conversion to seconds is assumed.

## Arithmetic and limits

The check uses 48-digit decimals and the FBR11 error margins. The frequency test includes 10⁻¹⁹ slack on squared probability shifts, with products evaluated on bounded operands and denominators above .01 for virtual variances. The binomial recurrence starts at (1−P)^N or (1−P−g)^N, within decimal exponent range. Its positive operations and final positive sum accumulate relative error below 10⁻³⁸ even charging 10⁶ roundings at 10⁻⁴⁶ each. The printed base risk exceeds .017060 by more than 4·10⁻⁷. The lower and upper certificates bound different optima and give no exact gain estimate.

FBR6 remains OPEN. The common translated law need not be hard for frequencies outside this interval. Combining separate interval minima after the seed is drawn would change the prior. Seek a joint comparison with several virtual rows and a common full-band input law.
