# CLOSED · Exact minimax margin on the fixed pentagon receiver

## Record check

[Design](DESIGN.md), [screen](bibliography/), [spectrum](../phase-1220-pentagon-loss-audit/FINAL-MEMO.md), [late encoding](../phase-1223-late-probe-encoding/FINAL-MEMO.md), [distance comparison](../phase-1224-sharp-distance-frontier/FINAL-MEMO.md). Fix the ten-port receiver including its private randomizations. The alternative is the ideal plus signal, cyclic active target Φ, empty auxiliaries and perfect detection. The null allows any joint state with convex Gaussian active reduction and any permitted classical deletion kernel. Maximize target mean minus worst null mean of the directional reward w·r over single-launch unit-ball vector reports from the detector record, with no access to the phase label. This is a mean separation criterion. It does not optimize testing exponents or information over different receivers.

## MW1225A · PROVED · A least favorable control for the upper bound

Write Π=|Φ⟩⟨Φ|, Π' for the conjugate cyclic ray and E=I−Π−Π' in the six-dimensional active pair sector. Use the null

    σ* = Π/2 + E/8

with the same ideal signal, auxiliary and detection as the alternative. It is convex Gaussian: take a real orthonormal basis of E for the complement conjugation of MR1212B (both exceptional projectors are invariant). Average the four half projectors onto Φ and one such basis vector, choosing a real phase for Φ. Each half projector is an equal complementary Slater mixture. No branch label is supplied.

For this pair of inputs, private coins can be averaged into reports after undoing output routing: the probe sign and swap preserve the plus ray, and the auxiliary vacuum is unchanged. All nontriples are absent. Extreme triples have no harmonic. To maximize the difference one may average reports under simultaneous translations and multiplication by two of the five labels on each side. Both inputs are invariant as densities by PL1220A. Exchanging sides reflects the signal phase, so average with the exchanged conjugate report as well. Convexity of the unit ball preserves feasibility. The affine group acts transitively on ordered distinct pairs. The stabilizer of unordered edge 01 contains j↦1−j, interchanging the two endpoints and interchanging 2 with 4. Thus on left edge 01 the five singleton reports in complex notation have the pattern

    (r₀,r₀,x+i y,r₃,x+i y),

with the conjugate pattern on right edges. Set A=−Re r₀ and B=Im r₃. Hence |A|,|B|≤1 and x²+y²≤1.

As in PL1220A, the resulting pair reward operator acts on Π, Π', E respectively by

    a=(A+B+x−y)/10,   a'=(A−B+x+y)/10,   b=A/10+x/20.

Indeed the five products on Φ in units of the cyclic numerator are −1,−1,1−i,2i,1−i, and on its conjugate they are conjugated. The projected coordinate trace is (3A+2x)/5 by the overlap 2/5−δ_jl−δ_kl, leaving four equal eigenvalues after subtracting a+a'. Thus the advantage against σ* is

    (a−b)/2 = (2B+x−2y)/40 ≤ (2+√5)/40.

This upper bound applies to the original unsymmetrized optimization because the averaging argument was only for this fixed comparison. It includes randomized rules.

## MW1225B · PROVED · Matching guarantee with correlated probes

Use the reports above with r₀=−1, r₃=i and x+i y=(1−2i)/√5. Extend by the stated symmetries and give all other records zero. Define

    a=(2+3/√5)/10,   a'=−1/(10√5),   b=1/10+1/(20√5),
    h=(a+a'+4b)/6,   g=(a+b)/2.

The negative eigenvalue requires controlling both signs. Since |a'|<b, the absolute pair operator is bounded by bI+(a−b)Π. The OP1222A averaging proof still holds: affine invariance, the signal sign reversal and the vanishing swap-odd trace of the mixed block do not use positivity. Thus LP1223A again gives the two signs of d_{k+l}(H_k−h binomial(l,2) I) on signal singles, with zero on the other signal sectors. Here H_k denotes the pair lift of this revised reward operator.

For active charge three the lift is scalar 3h by the missing-orbital argument in SD1224A, which uses only the half occupation of both exceptional rays. At charge four it is 6h. The resulting absolute local majorant, in charge order zero through four, is

    h,   h/2,   bI+(a−b)Π,   3h/4,   3h/5.

Indeed for charges zero through four the auxiliary subtraction divided by the triple multiplicity is bounded respectively by h times 1, 3/10, 6/35, 3/28, 1/14. For charge two the negative eigenvalue must be handled separately. On l=0,1 there is no subtraction. For l≥2 the negative magnitude is at most |a'|/10+6h/35<b. The positive eigenvalues can only decrease before the sign reversal. All other charges have nonnegative lifts.

Now GW1 on the unconditional active state bounds the two-particle contribution by g p₂+(a−b)√(p₀p₄). Completing the square as in LP1223B gives the ceiling g since

    (g−h)(g−3h/5) > (a−b)²/4,      3h/4 < g.

For example 0.447<1/√5<0.448 gives a<0.335, b>0.122, h<0.131 and g>0.228, sufficient for both inequalities. The state σ* attains g. Hence the exact maximized worst-case margin is **(2+√5)/40**, with a saddle pair. The previous normalized cyclic decoder had margin (4+3√2)/80 by PL1220A, strictly smaller since 2√5>3√2. The revised report reduces the target mean and cuts the null ceiling by more.

## MW1225C · PROVED · A second distance constraint and its limitation

The same majorant can be raised to a floor c=g−(a−g)²/(g−h) on charges one, three and four. In fact 3h/5<c<b<h, so use max(c,existing block) on each. The square completion then holds with equality. The resulting spectral range gives the active-distance lower bound

    D ≥ max(0,(|mean|−g)/(a−c)).

Both this score and SD1224C can be evaluated from the same launch records. For simultaneous finite confidence one must allocate a tail budget to each. For example two predeclared positive directions at 100000 launches each use a 0.009 sampling allowance plus 0.0005 gate allowance, giving joint failure at most 2 exp(−4.05)<0.05 by the union bound with no independence between scores. Apply each increasing inverse to its lower mean bound and take the larger conclusion for average conditional distance.

The scores are not interchangeable. On the ideal target SD1224C proves distance 1/2 whereas this affine bound is strictly below 1/2. Conversely take active density 3Π/5+E/10, plus signal and empty auxiliary with perfect detection. For each report its mean exceeds its own g by (a−b)/10. The original inverse lies in the first linear segment since the resulting distance is below 1/10 and the first transition exceeds 0.21. Each lower certificate is therefore

    (a−b)/(10(a−c)) = (g−h)/(5(a−h)),

using that report's own constants. The original certificate is below 0.095 and the revised one exceeds 0.096 by the [rational checks](checks/). The actual distance is 0.1 by the target fidelity bound and comparison to σ*. The reports thus give strictly complementary information. Optimization of the joint region remains OPEN. No device validation or priority claim is inferred.

## MW1225D · PROVED · An affine sharp distance witness on the same strings

Set r₀=−1 and both other report classes to i on the left (conjugate on the right). Now a=3/10, a'=−1/10, b=h=1/10. The proof of B bounds the absolute effective score operator by

    I/10 + Π/5

on the active modes, with Π extended by zero outside charge two. Indeed the negative two-charge eigenvalue has magnitude b without subtraction and at most b/10+6h/35 with auxiliary charge at least two. The other sector bounds are all at most h. Therefore for the raw mean S,

    D ≥ max(0,5|S|−1).

This follows directly from Tr Πσ ≥ 5|S|−1/2 and GW1's Gaussian fidelity ceiling 1/2. For every t in [1/2,1], the active state tΠ+(1−t)E/4 with plus probe and empty auxiliary attains S=1/10+t/5 under perfect detection. Its distance equals t−1/2 by comparison with σ* and the same fidelity lower bound. For smaller absolute scores mix the two probe signs at σ*. Thus this **single** alternative scalar has an exact affine inverse above its null ceiling, even though its target margin 1/10 is below the optimum in B. It gives the full 0.1 on the example in C. It certifies the minimum compatible distance, not equality for every state yielding that score.

For all three predeclared positive tests on the same 100000 records, a common one-sided sampling allowance 0.0092 per score suffices because 3 exp(−100000·0.0092²/2)<0.05 (exp(4)>54 from the series through order nine and exp(0.232)>1.232). Add the same 0.0005 aperture allowance. The three confidence lower bounds can then be maximized without choosing a score on independent data.
