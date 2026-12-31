# CLOSED · The time available for a fresh setting to leak

## Record check

[349-1](../phase-349-continuous-drive/FINAL-MEMO.md) reopens with a variable duration. [Search](bibliography/). Priority OPEN. The binary mixture comparison was developed after the Gaussian reference calculation. No measured delay or hardware speed is assumed.

## CWN1 · PROVED · Sharp Gaussian mean radius

Keep CDR1 normalized poles a in [.04,.06], b=1/3, peak P=.09 and slope S=.16 per aperture T. Measure duration D from the first possible influence of a fresh setting to irrevocable local commitment, in units T. Condition on the earlier history including command u₀ and both filter states, independent of this draw. Select the continuous command segment before fresh channel noise, with no feedback from that noise. Observe the full output in additive unit white Gaussian noise as in CPL3. All signals here are real functions on [0,D], squared norm integrated in normalized time.

The extreme feasible commands are min(P,u₀+St) and max(−P,u₀−St). Center the outputs at their midpoint trajectory, subtracting inherited states as well. The half-width in command is at most min(P,St). The response of a pole to a nondecreasing nonnegative zero-start input decreases with time constant: write it as the expectation of the input at t minus an exponential delay, extending by zero for negative times, and scale the same unit exponential. Thus the widest centered output is bounded pointwise by g, the response of the fastest cascade (.04,b) to min(P,St). Both ±g are feasible at u₀=0 with the fastest cascade. The worst-history minimax KL radius among shifts of the same white Gaussian law is E/2, E=∫g². The midpoint attains the bound and the mean of squared distances from any center to ±g is at least E. The full observation, rather than a finite pilot projection, is included.

## CWN2 · PROVED · Exact worst-history information through D=2.26

For every D in (0,2.26] the maximum mutual information in nats between the fresh setting and the entire leakage observation is

    C(D) = E − expectation log cosh(E + √E G),   G standard normal.

The maximum ranges over admissible prior states and fixed admissible pole parameters, with the same setting law as MLG2. A fair setting bit drives the two opposite clipped ramps. This concerns channel information, not necessarily what a table of local responses can exploit.

**Geometry.** For any centered output f put p=g+f, q=g−f. Both are nonnegative. The last pole in g and f is identical and its two sum/difference inputs are nonnegative by the first-pole comparison in CWN1. Hence for s≤t both p(s)≤exp(3(t−s))p(t) and the same inequality for q hold. Put m=⟨f,g⟩. Then

    E²−m² = ⟨p,g⟩⟨q,g⟩ ≤ ∫ p q = E−||f||².

To prove the inequality, split the double integral by its later time t. If p(t)≥g(t), the term g(t)p(t)∫₀ᵗ g(s)q(s)ds is bounded by p(t)q(t) P exp(3D) S/18. Indeed g(s)≤∫₀ˢ 3 exp(−3(s−v)) S v dv, whose integral against exp(−3s) on the positive line is S/18 by changing integration order. The other term g(t)q(t)∫₀ᵗ g(s)p(s)ds is at most p(t)q(t) 2DP² since p≤2g. If q(t)≥g(t), interchange the names. The two coefficients sum to less than one by the [check](checks/window.py). This uses the causal filter, since pointwise domination alone would allow many unrelated sign patterns.

**Information comparison.** Let M be the equal mixture of white Gaussian shifts by ±g. Relative to centered noise its density is exp(−E/2) cosh⟨g,Y⟩ by the Gaussian shift formula of [CPL3](../phase-347-causal-leakage/FINAL-MEMO.md). For a shift by f the divergence to M is

    (||f||²+E)/2 − L(m),   L(x)=expectation log cosh(x+√E G).

L is even with 0≤L″≤1 by differentiating the bounded first and second derivatives. Thus L(E)−L(m)≤(E²−m²)/2 since |m|≤E. The geometric inequality bounds every divergence by C(D). Averaging over the command, including independent encoder randomization, bounds mutual information because the averaged divergence equals command information plus the output divergence to M. At the fair endpoints the output is M and equality holds. The fair axis variable x in SATG1 supplies the required bit. With that bit, even an unrestricted choice of reference distribution cannot reduce the maximum divergence since the same decomposition lower bounds it by C(D).

## CWN3 · PROVED · Certified crossings

For k=.005622 the Gaussian mean radius crosses k strictly between 2.2376 and 2.2377. The true worst-history information crosses k strictly between 2.2454 and 2.2456. Both are continuous and strictly increasing on the proved interval. Indeed E increases since g(t)>0 for t>0. For the binary experiment the posterior odds are exp(2⟨g,Y⟩). Any positive extra length adds a conditionally independent observation with distinct laws for the two signs and nondegenerate prior given the first observation, hence strictly positive conditional information. Continuity follows by dominated convergence on compact E intervals.

**Certificate details.** For d=P/S the ramp response before clipping is

    R(t)=S(t−a−b)+A exp(−t/a)+B exp(−t/b),
    A=S a²/(a−b),   B=−S b²/(a−b),   a=.04.

Substitute in the cascade with zero initial states, then g(t)=R(t)−R(t−d) after clipping. The [program](checks/window.py) integrates each squared affine-plus-exponential piece directly. Each exponential is evaluated by the degree 360 Taylor polynomial with absolute error ≤100³⁶¹/361! then rounded down on a 10⁻¹⁸ grid, total error below 2·10⁻¹⁸. The energy error allowance 10⁻¹⁴ is conservative: each piece has two constant-exponential and two slope-exponential contributions plus four exponential products. In expanded form each of the four cross contributions has at most three monomials and each of the four product contributions at most eight, counting the clipped coefficient differences. Each monomial has coefficient below 10 in modulus from |A|,|B|,P,S,S(a+b),a,b<1 and length <3, and at most three exponential factors bounded by one. Telescoping over factors gives error ≤2·(12+32)·10·3·2·10⁻¹⁸.

For real z, log cosh z lies between z²/2−z⁴/12 and that polynomial plus z⁶/45. On z≥0 integrate tanh′=1−tanh² with 0≤tanh z≤z to get tanh z≥z−z³/3. Squaring where the lower bound is positive and using nonnegativity elsewhere gives tanh² z≥z²−2z⁴/3. Integrate twice and use evenness. The check takes Gaussian moments through order six (even standard moments 1,3,15 by integration by parts) to obtain the [brackets](experiments/window.txt).

## CWN4 · CONDITIONAL · Timing interpretation

With pre-exposure pT before the nominal aperture and delay lT after it, the sufficient condition is p+l≤1.2454 for D=1+p+l. Use fresh settings independent of the complete preceding history, the isolated channel and MLG2 commitment rules. Schedule the next fresh draw after commitment and any required audit, so leakage windows do not overlap. A shorter observation can be padded by an admissible continuation. For every history the channel information bound transfers by data processing to the local response table. Thus [MLG2](../phase-344-matched-leakage/FINAL-MEMO.md) preserves size ≤10⁻⁹ and conditional power above .626433 under its independent truthful benchmark. There is no analog tap requirement in this trusted model. Running at the largest exposure can cost more wall time per shot. A schedule drawing new settings every T with overlapping commitments is outside this transfer.

Above 2.2456T a permitted single exposure can exceed the stipulated channel information budget. This is not a local simulation or proof that the test fails. Neither crossing determines an electron capture time.

## OPEN

How much of the channel information can local tables convert into a higher expected audit score? A binary extremizer for information need not maximize that decision reward.
