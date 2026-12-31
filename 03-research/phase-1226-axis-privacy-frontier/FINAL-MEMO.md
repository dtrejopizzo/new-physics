# CLOSED · Axis privacy is a priced resource

## Record check

[Design](DESIGN.md), [screen](bibliography/), [affine report](../phase-1225-optimal-pentagon-witness/FINAL-MEMO.md), [late encoding](../phase-1223-late-probe-encoding/FINAL-MEMO.md). Use the fixed ten-port experiment with arbitrary joint input, fresh signal dephasing, private auxiliary signed permutation, private routing and deletion as in LP1223. The source may learn a classical variable L before committing. Conditional on L and past history the phase axis is X with probability p and Y with probability q=1−p. Conditional on the axis the sign is fair. Neither the state nor deletion kernel has additional current information. The local null means convex Gaussian active reduction conditional on L and history. The signal and active state may be entangled. The exact frontier uses the ideal packet model, with gate errors priced separately.

## AP1226A · PROVED · Sharp conditional support

For the affine report MW1225D let S be its conditional raw mean and D the half trace distance of the conditional active marginal to the convex Gaussian hull. Write e=min(p,q). Then

    |S| ≤ g(p) + (2e/5) min(D,1/2),
    g(p)=max(1/5,2q/5).

Equality is attainable for every distance budget up to 1/2.

Indeed the private sign removes the phase-independent part of each probability. The X harmonic now has weight 2p and the Y harmonic 2q relative to uniform quadratures. This is exactly the old uniform calculation with the real and imaginary report components multiplied by those factors. The effective coefficients in MW1225A are A=2p, B=2q, x=0, y=−2q. Thus the pair eigenvalues on Π, Π' and E respectively are

    a=(p+2q)/5,    a'=(p−2q)/5,    b=p/5.

The auxiliary average is unchanged since the modified report still has affine symmetry and the side exchange conjugates it. Its trace scalar is h=b. On the pair sector the absolute effective operator is dominated by

    a Π + c(I−Π),        c=max(b,|a'|)=a−2e/5.

Here and below Π denotes the target projector extended by zero. For clarity, at auxiliary charge zero or one this follows directly from the spectrum and the triple denominator. At auxiliary charge l≥2, the negative magnitude is at most (c+b binomial(l,2))/binomial(l+3,3)≤c, and the positive part cannot increase. At active charges zero and one the auxiliary term costs at most b. At charge three the lift is 3b I by the half-occupation identity in SD1224A, and at four it is 6b I. Their positive contributions are bounded by 3b/4 and 3b/5, while the negative terms are bounded by b. Signal vacuum and double give zero. Therefore the same operator bound holds on all charges after tensoring with identities, including arbitrary steering of the signal sign.

GW1 gives Tr Πσ≤min(1,1/2+D) by comparison with the nearest free state. Since (a+c)/2=g(p), the claim follows. For attainment at d in [0,1/2] put weight 1/2+d on Φ with plus probe. For p≥1/2 put the remaining weight on a real unit ray in E with plus probe. For p<1/2 use the conjugate target with minus probe. Take empty auxiliaries and perfect detection. The second component then earns c. The active mixture has distance exactly d by comparing with equal weights, a convex Gaussian mixture by MR1212B, and using the target fidelity lower bound. In particular the ideal target margin is exactly e/5. At p=0 or 1 the target is reached at zero distance.

## AP1226B · PROVED · Leakage law and budget

Suppose the unconditional axis is fair within each history. Let T be the total variation distance between the two conditional laws of L given X and Y. Bayes' rule gives E|2p−1|=T and E e=(1−T)/2 (integrate against the half-sum of the laws). Since g(p)=a−e/5, the sharp average null ceiling and target margin are

    null = 1/5 + T/10,       margin = (1−T)/10.

Conditional extremizers prove sharpness. For arbitrary inputs the excess above that null ceiling is at most E[2e D/5]. In the ideal model this yields a lower bound of five times the positive excess on the mean conditional distance. It concerns distances before averaging away L.

If the sign also leaks, let δ be the conditional average absolute deviation of its posterior plus probability from 1/2 given L and axis. Replacing the sign by a fair coin at fixed L and axis changes the joint law by total variation δ. The reward range gives an additional 2δ upper allowance. This is a sufficient bound only. The tight axis calculation does not assume that an arbitrary sign leak has this worst effect.

For a concrete audit take T≤1/4 per history, δ=0 and the finite gate of LP1223C. The null drift is at most 0.2255. Under the ideal plus target with conditional triple survival at least 4/5 for every L, the drift is at least 0.8 times the unconditional a minus 0.0005, namely 0.2395. The common aperture bound applies after conditioning because it is uniform over states. At threshold 0.2325 both margins are at least 0.007. Thus 100000 single-launch rewards give each error at most exp(−2.45) by the range-two bound. To achieve below 5 percent under the same shot cap, require instead survival ≥0.81 and threshold 0.234. Then both margins are at least 0.0085 and each error is at most exp(−3.6125)<1/20. These budgets require an external bound on leakage. No data were taken.

## AP1226C · NO-GO · Public axis permits full-record replication

Even perfect sign secrecy does not suffice if the axis is known. Prepare an equal mixture of Φ and its complex conjugate on A with vacuum B. The first component has a plus probe. The second has a plus probe on X and a minus probe on Y. The conditional active marginal is always the same convex Gaussian state by MR1212B. Only the signal correlation changes. The two private dephasing operations leave the chosen probe rays unchanged.

For either sign on X the encoded signal is real. On Y changing the initial probe sign conjugates the encoded signal. Thus in both cases the second branch is the complex conjugate of the ideal target input up to global phase. PT1219 uses real V and real signal columns, so every occupied output determinant amplitude is conjugated and every probability agrees. B is empty. The equality holds for every disclosed sign and every private coin, also after identical classical capture noise and deletion. Consequently no statistic of the available counts and settings distinguishes this allowed local-null preparation from the ideal target at full axis disclosure. This is a local Gaussian null, not a claim that the whole joint input is a mixture of Gaussian states.

## OPEN

The result requires classical leakage fixed before source commitment and trusted private controls. Quantum side information, calibration of leakage and optimized protocols with a globally Gaussian null are separate questions. Priority is open.
