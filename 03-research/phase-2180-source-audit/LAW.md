# Estimating the attenuation and certifying the preparation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [singlet feedback and converse](../phase-2179-singlet-feedback/LAW.md), [conditional cells](../phase-2174-coincidence-inverse/LAW.md), [isotropic states](../phase-2167-exchange-standard/LAW.md), [continuum embedding](../phase-2101-state-budget/LAW.md). Internal derivations. Coefficients, grid and reported thresholds exploratory. No priority claim for the statistical tests or the application.

## SA2180A · CONDITIONAL · Two tasks on the same source
Adopt SC2179A in full. Use 20000 independent two-register pairs in the two-orbital channel model, common marginal Bloch vector s throughout |s|≤.15, fixed physical tensor T, h=−tr(T)/3, input singlet probability S₀=(1+3h)/4. Use p in [.47,.53], rotation π+δ with |δ|≤.2, two unknown stable spectator efficiencies in [.95,1], no false clicks, logged fair assignments and independent signal survival q=.9702. Keep the trusted adaptive menu and erasure. The primary risk is 40000 times unconditional squared Euclidean error in expectation, worst over the ball and nuisances. We separately ask whether one can certify h>h₀ with probability ≥.95 at h=.70 while controlling false declaration probability at .05 throughout h≤h₀. The strongest value follows from positivity of parallel outcomes throughout the ball as in XS2172B. Even a successful test does not supply a risk guarantee conditional on selection.

## SA2180B · PROVED · A reference inside the data
Use the SC2179D allocation with α=.17 and two fixed halves of 10000 trials each. Pool signed exchange pilots across halves. All double clicks enter the data branch on double survival. Both sites were occupied, so the common rotation and common correction preserve the singlet projection. Hence a double-click data record has singlet mean S₀ and transverse mean μ₁=e^{iδ}(s_x+i s_y). In each half write K for data count, M for double clicks among them, W for mean transverse reading, L for mean singlet indicator and L₁ for the double-click singlet mean. The conditional probability π of double clicks in data is x₁x₂/w in SC2179D notation. Conditional on K, M is binomial with parameters K,π.

Set J=L₁−L. For analysis only set L₁=S₀ if M=0. Then E J=S₀−S where S is the pooled data singlet probability of SC2179D. Neither the estimator nor its gate needs the unknown S₀. With b=1.02 and t=1.019, use the transverse statistic

    [W_A(t+b J_B)+W_B(t+b J_A)]/2

rotated back by .732 times the pooled pilot mean. Average the two axial means and project onto the ball. Return zero if either K<5000, either M=0 or the pilot is empty. Conditional on allocation counts alone, pilot and half samples are independent. Do not condition the moment argument on M. Before pilot rotation the extended statistic has mean cμ, with μ=m(s_x+i s_y), m from SC2179D, and

    c=t+b(S₀−S)=t+b k(d−2B+zJ₀/2),

where J₀ denotes SC2179D's vacancy contrast, not the random calibration J. The unknown additive source baseline cancels.

## SA2180C · PROVED · Covariance of a nested sample
Let σ₀²=S₀(1−S₀), ρ=Pr(M>0|K), and condition on K≥5000. The extended L₁ has conditional expectation S₀ at every M. Its covariance with L is ρσ₀²/K since each selected record occurs once in the pooled mean. Similarly its covariance with W is −ρS₀μ₁/K because the singlet and transverse readings have zero product. Consequently

    K Var(J) = Kσ₀² E[1_{M>0}/M] + S(1−S) − 2ρσ₀²,
    K E[(W−μ)(J−E J)] = Sμ−ρS₀μ₁.

For precision the variance formula can use an even tighter cancellation than bounding ρ separately. The shifted-binomial reciprocal inequality follows from
1/j ≤ 1/(j+1)+3/[(j+1)(j+2)] for j≥1. At zero the right side equals 5/2. Integrating the binomial generating polynomial against 1 and (1−x) on [0,1] bounds the two expectations by 1/(Kπ) and 1/(Kπ)². Thus the slack at zero absorbs 2(1−ρ) in the variance formula. For any lower bounds π_*≤π and S_*=(1+3h₀)/4≤S₀, here π_* >.2 and π<.5, we obtain

    K Var(J) ≤ Z=S_*(1−S_*)[(1+3/(5000π_*))/π_*−2]+1/4.

This uses monotonicity of the Bernoulli variance above one half and positivity of the bracket. In the covariance use ρ≥.999 since (1−π)^5000≤exp(−1000).

## SA2180D · PROVED · Finite error
Write D for an upper bound on d, C for an upper bound on c, and V for an upper bound on each data coordinate second moment. With |u|≤.12 the exact multiplier in SC2179D gives

    |m|² ≥ m₂=.99(1−D)²,
    ρ Re(conj(m)e^{iδ}) ≥ H=.99(1−D)−.0022.

Indeed the unscaled real part is (1−d)cos²(δ/2)+u sin²(δ/2) and the extra .001 covers an empty reference sample. In the linear part of each half, combine c(W−μ) with bμ(J−E J). Including the axial mean, its variance times K is at most

    A=V(2C²+1)+.15² max(0,−t²m₂+b²Z+2bC max(0,.775−S_* H)).

This uses SA2180C and |m|≤1. The average of the two linear parts is orthogonal to the centered products of opposite halves by independence and centering. Jensen bounds the product variance by 2b²VZ/(K_A K_B). Put f=(1+3/(10000q²w))/(10000q²w). By independent half counts the total variance contribution before scaling is at most Af/2+2b²VZ f². This bound survives the independent pilot rotation.

Use SC2179F's squared chord and pilot bound with .732 replacing .724 and the new α. The endpoint argument remains valid since the positive logarithmic derivative of c is ≤1.02×.70×.64/(2t)<.24. In the gain bounds omit the old .775−S₀ allowance. On each rectangle use π_*=(x_min²−v_max)/w_max. The two data means exceed 8400 counts each, pilot mean exceeds 1500 and double-click mean in each half exceeds 1800. The exponential bounds of SC2179F give total failure probability below 10⁻¹². On omitted M=0 events charge the zero output separately while bounding the extended error unconditionally. No independent calibration budget is assumed.

## SA2180E · NUMERICAL · What suffices
[Exact replay](checks/control.py) and [tables](experiments/control.txt). The risk rows give 1000h₀, scaled ceilings in millionths and worst zero-based rectangle indices on a 76 by 76 outward cover of p and mean efficiency with unequal efficiencies allowed as in SC2179F. The same estimator works without h₀ as input. At h₀=.686 (S_* = .7645), its ceiling is 3.091282 against the adaptive separable floor 3.095374. At .695 its ceiling is 3.023637. At .685 and .65 the bounds overlap. These are sufficient conditions for this comparison. They do not characterize a necessary amount of entanglement or imply an optimal threshold.

## SA2180F · PROVED · Exact ideal testing frontier
At s=0 take the allowed T=−hI. In the Bell basis each pair has probabilities S₀,(1−S₀)/3,(1−S₀)/3,(1−S₀)/3. For independent pairs the product state is diagonal. The diagonal of any joint declaration effect is a randomized classical rule on the Bell strings. Conditional on the singlet count the strings have a law independent of h. Any common apparatus, independent ancillas, losses or feedback can be included in the effect by averaging their conditional outcome probabilities. Hence at fixed identical nuisances the ideal binomial experiment dominates every actual test on this subfamily.

For n pairs let P_j and Q_j be binomial masses at h₀ and .70. Their ratio Q_j/P_j increases strictly in j. Take the upper tail above a cutoff j and randomize at j to reach size .05. For any competing rule of no larger size, subtract its power from this rule's power. After subtracting Q_j/P_j times the size difference the sum is nonnegative termwise by the ratio ordering. The size difference is nonnegative as well. The rule controls the composite null by coupling Bernoulli trials with common uniforms. In the ideal input measurement this power is attained even away from the center by counting the pair singlet projections, since their probabilities only depend on h. This ideal permission is used for the upper bound and does not implement the noisy terminal.

The oracle rows give n, 1000h₀, boundary j and lower and upper power in millionths. They use integer binomial weights starting at count n and the exact ratio of successive masses. At n=20000 the optimal powers lie in [.351774,.351775] at .695, [.948710,.948711] at .687 and [.970167,.970168] at .686. Thus even ideal certification at the two stronger thresholds fails the .95 requirement. The .686 ideal comparison leaves room for a practical test.

## SA2180G · NO-GO · Double-click records alone
For the double-click subexperiment allow all ancillary flag and survival records and full readings on the double-click pairs, with no state-bearing outcomes from other trials. Their number N₁₁ has mean at most ν=20000q²(.53)². The probability of more than 6000 is at most exp(−(6000−ν)²/12000)<10⁻⁸. Indeed exponential Markov and 1+x≤exp x give the exponent −[k log(k/ν)−k+ν] at k=6000, whose magnitude is at least (k−ν)²/(2k) by integrating log(t/ν)≥(t−ν)/t.

Force rejection of the quality claim on overflow. This truncated test has no larger size and can be simulated from 6000 ideal pairs plus parameter-independent flags at fixed nuisances. The replay gives optimal power below .611583 at .686, hence the original double-click procedure has power below .611584. This rules out simultaneous 5 percent size and 95 percent power for that restricted record even though its estimated baseline improves reconstruction. The result excludes any additional use of the other signal outcomes from this particular converse.

## SA2180H · PROVED · A coarser audit on the same records
If at least 3400 double-click pairs survive, declare h>.65 when at least 2551 of the first 3400 give singlets. Otherwise make no declaration. Conditional on availability this is binomial, with null tail below .046305 and alternative tail above .999699 at .70 (last replay row in millionths). The lower mean μ=20000q²(.4465)² gives availability failure ≤exp(−(μ−3400)²/(2μ))<10⁻⁶. Thus unconditional power exceeds .999698. An initial replay demanded exponent 20 on this lower tail. The arithmetic failed that check, so the bound uses the verified exponent 16 instead. This audit is compatible with the estimator but cannot validate its stronger .686 premise. Next test the entire lossy record against the ideal frontier without requiring separate source copies. Priority and physical implementation remain open.
