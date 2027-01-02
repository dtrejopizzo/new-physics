# Parity information after private mode routing
## Record check
[Design](DESIGN.md), [screen](bibliography/), [four-port law](../phase-2932-direct-twirl/LAW.md). Extend the response law to all arm counts. Distinguish the decoded occupation record from a record retaining its routing keys.

## PS2933A · CONDITIONAL · Experiment
Let k≥2. Use two orthonormal modes per arm, ordered by arm, one electron per arm. The logical words choose every first rail or every second rail. In that basis let the density be (I+xX+yY)/2, θ=(x,y) in the open unit disk. Enable with probability p>0, otherwise vacuum. Before readout transmit each particle independently with probability η>0. Write s=pη^k. This embeds in continuum CAR by taking disjoint lanes with normalized temporal columns and the linear transfer of [2925 B–D](../phase-2925-thermal-emitter/LAW.md) in its vacuum comparison, repeated for 2k lanes. The results below are exact for that comparison. For a thermal field the vacuum approximation cost scales with the number of lanes as in 2925E. No claim that 2927 prepares arbitrary k.

Choose equatorial rail measurements with angles summing to φ, write d=(cos φ,sin φ). On a transversal (one click per arm) define D as the product of first-minus-second bits, zero elsewhere. Before further noise each transversal has probability s(1+D d·θ)/2^k: the two logical amplitudes have relative overlap D exp(−iφ) in the probability cross term. Losing any electron traces an orthogonal rail and kills the coherence. Thus every smaller pattern is θ-independent, with uniform surviving signs. The parameter is continuous many-body coherence.

## PS2933B · PROVED · All charge sectors
Apply independent fair mode signs and a uniform permutation as in DT2932B before an arbitrary fixed POVM reporting a subset of the 2k sites. The apparatus has no side information. Undo the permutation and discard the random keys. Sign averaging diagonalizes every effect on the used Fock space. The resulting kernel K(y|x) depends only on the two sizes and intersection size by permutation transitivity. No number conservation of the apparatus is required.

For size-k input let p_j be the probability of a size-k output with j replacements. For any fixed transversal input there are binom(k,j)^2 such outputs, of which binom(k,j) are transversals, with sign ratio (−1)^j. Set

    λ = Σ_j (−1)^j p_j/binom(k,j),     t = Σ_j p_j/binom(k,j).

The transformed signed input vector at output y equals λD(y). For transversal y this follows by the same shell count in reverse, since equal-size orbit weights are symmetric. Otherwise an empty or double arm permits a swap fixing y and reversing every contributing input sign. The same involution gives the backward identity E[D_out|x]=λD(x) for every input. At k=2 this recovers A+B−C/2.

## PS2933C · PROVED · Exact sufficient statistic
Let B be the probability of reporting a transversal. The baseline distribution at θ=0 is invariant under independent arm swaps, hence constant on transversals. By B the probability of each such y is (B+sλD(y)d·θ)/2^k. All other probabilities are independent of θ. Also B≥st≥s|λ|. Thus the three marks +,−,0 have probabilities (B±sλ d·θ)/2 and 1−B. A reverse simulation draws uniformly within each sign, and from the baseline conditional distribution off transversals for zero, omitting null events. Hence the entire decoded record and the marks are equivalent for fixed nuisance parameters. Identifiability on the disk requires λ≠0 and spanning directions, sufficient by the two means. Unknown fixed signed scale cancels against a known nonzero reference projection at population level. The reverse simulation need not hold uniformly over unknown detectors.

## PS2933D · PROVED · Sharp local design
For B>0 the Fisher matrix per trial is

    (sλ)² B ddᵀ / [B²−(sλ d·θ)²].

Sum the two sign probability derivative outer products divided by their probabilities. For B=0 the information is zero. For N attempts even with adaptive axes, the maximum over designs of the infimum over θ of the smallest eigenvalue is N(sλ)²/(2B) when B>0. At zero the trace is fixed and the smaller eigenvalue is at most half. Scores of successive conditional draws have zero conditional means, so information adds in expectation for parameter-independent policies. Independent fair choice of two perpendicular axes attains the bound since every directional coefficient is minimized at zero. Equality requires isotropic expected design at zero, sufficient for nonadaptive designs. This is a known-interface equatorial optimum only.

Relative to ideal loss-only information the ratio is sλ²/B≤t≤1. Equality at one requires t=1, |λ|=1 and B=s, and conversely. Since interior binomial coefficients exceed one, only identity and complement shells may occur, with no false transversals from lower sectors. For even k any mixture works. For odd k only a pure choice works and equal mixing erases the signal. An arbitrary coherent unitary on complement blocks induces just these two shells after averaging, subject to the lower-sector condition.

## PS2933E · PROVED · Routing keys can carry the entire signal
At k=2 let the apparatus apply a fixed known site transposition before perfect readout, with no loss or dilution. Random conjugation fixes a pair with probability 2/6 and changes one site otherwise. Thus λ=0, t=2/3. The decoded occupation alone has zero Fisher information in every direction. Keeping the permutation lets the estimator invert the transposition for every trial and recover the ideal equatorial law. Even for a general detector the information difference is positive semidefinite: differentiate each marginal probability to obtain its score as a conditional expectation of the joint score, then take the expected conditional covariance (on common positive support). This comparison charges identical quantum operations. Implementing the ideal routing uses at most 2k−1 transpositions and 2k sign shifts as in 2932A, with 2k sensed bits. A fixed-length permutation index needs ceil(log₂((2k)!)) additional stored bits per attempt, five for k=2. No benefit from sign-key inversion is assumed.

## PS2933F · NUMERICAL · Shell check
[Enumeration](checks/control.py) and [output](experiments/control.txt) count all middle-layer outputs for a fixed input and check complement signs for k=2 through 9. The first run failed because the local interpreter lacks int.bit_count. Counting ones in binary fixed compatibility. The proof is B, not extrapolation.

## PS2933G · NO-GO · Upward calibration
Take k=2, p=1, η=1/2. Vacuum and singleton total probabilities are 1/4 and 1/2. Two detectors preserve every pair. The first maps vacuum to full and singletons to empty. The second maps vacuum to empty and each singleton to full with probability 1/2, otherwise empty. Complete both identically on unused inputs. Both are diagonal permutation-invariant POVMs. Their entire output laws agree at every angle for every θ, even with keys and enabled reference pairs. Yet the conditional vacuum-to-full probabilities are one and zero. Mixing each with the same ideal reader scales the ambiguity to arbitrarily small levels. Thus equatorial data cannot generally certify charge-resolved upward rates. A known disabled preparation distinguishes these examples. Next price independent standards and compare key-retained information with unknown detector response.
