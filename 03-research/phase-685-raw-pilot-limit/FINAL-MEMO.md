# CLOSED · Individual signs beat the comparison ceiling

## Record check

[684-1](../phase-684-parity-ceiling/FINAL-MEMO.md) reopens with individual Z signs. [Search limits](bibliography/README.md). The alternating doublets were selected by exploratory word search; the proof below is an independent exact certificate. [Rational checker](checks/raw.py), [receipt](experiments/raw.txt). The narrow bracket concerns an exact nominal model, not measured precision.

## RPL1 · PROVED · The missing state variable

Use [683](../phase-683-parity-tracker/FINAL-MEMO.md)'s nominal aligned one-label source with equal fixed toggle probabilities s, survival and detection u=.98 each, and waiting visibility .96. Begin at stationarity. Use one Z sign per pilot site, including an independent fair sign for a miss. Keep the time order. Allow any pilot stopping rule and skips, then one CHSH test on the next two untouched sites with independent fresh settings. The choice precedes both settings. Earlier Bell outcomes are not inputs to this pilot filter. Assume no feedback into the source, no extra loss record and no source messages.

Let E,P be the unnormalized empty and pending weights; H is the pending Z expectation multiplied by its weight, including survival to the next site. Start at (1/2,1/2,0). For a recorded sign y update by

    E'=(1−s)E+s(P+u y H),
    P'=sE+(1−s)P,
    H'=u(su y E+(1−s)H).

Each step omits a factor 1/2 from the likelihood. An old half measured on closure has sign mean uH/P. An emitted first half on opening steers its partner to mean u y before survival, while an idle emission conveys no sign information. Z dephasing does not affect these means. A skipped site averages the two maps. In particular |H|≤u²P by induction. The total word probability is (E+P)/2^m after m observed signs without skips.

Conditional test win probability is 1/2+c s² E/(E+P), c=(43/125)u³, by the internal 010 path in PTR1. An old pending sign by itself cannot bias the test parity. It changes the posterior through an intervening pilot. This is why forgetting individual signs matters.

## RPL2 · PROVED · Uniform all-length obstruction and attainable bracket

For a target win excess t above one half, the terminal row is (cs²−t,−t,0). A row (e,p,h) acts on the three forward weights. Prepending sign y changes it to

    ((1−s)e+s p+u²s y h, s e+(1−s)p, u(s y e+(1−s)h)).

A suffix is safe after every prefix if e≤0 and p+u²|h|≤0. Otherwise test e+p≤0 for the stationary start and recurse on both prepended signs. This covers every finite length when the tree terminates. Skips are positive averages and randomized stopping at any history cannot increase the maximum conditional mean. The checker returns failure on any unpruned depth overflow.

For a whole interval [l,r] substitute s=(l+r z)/(1+z) for z≥0. Store polynomial coefficients in ascending order after multiplying by (1+z) to the current degree. The terminal row starts at degree two. Each prepend uses the linear factors with coefficients evaluated at l,r and raises the degree by one. The checker imposes each linear inequality coefficientwise (the absolute value is two inequalities). This suffices including the endpoint at infinity by continuity. Thus the calculation covers a continuum of s and infinitely many possible histories, not a sampled grid.

At t=1/4 even the trivial bound E/(E+P)≤1 excludes s≤.878. The suffix certificate excludes every s from .878 through .91916935176597 using 95 nodes and maximum depth 24. Conversely the 28-sign word obtained by repeating ++-- seven times gives strictly positive stationary terminal value coefficientwise throughout [.91916935176598,1]. Every finite word has positive probability because missed detections can supply arbitrary signs. The infimum regularity for a conditional excess is therefore bracketed by these two endpoints. No monotonicity inside the remaining bracket is assumed.

## RPL3 · PROVED · Same detector, different retention

At s=.92 accept the next test after ++--++ or its global negative. Their total stationary probability is between .084060671 and .084060672. The conditional win probability lies between .750186027 and .750186028. These two words both give three equal within-pair comparisons, like the all-plus word. The extra constraint is the alternating sign across pair boundaries. PCL2 excludes every parity-only policy at this s, even with earlier comparison wins. The improvement requires neither another setting nor a higher resolution per electron. The measured signs must reach the scheduler before commitment.

The positive gap is small. At the same s a separate suffix certificate bounds every pilot-selected test by .750695. In a repeated design with independently stationary fresh episodes and one test per episode, retaining only pilot records and the test win, at most 50000 tests fit 100000 emissions even if pilots cost nothing. The PCL3 coin comparison applies conditional on older episodes: generate pilot histories identically under both laws, then simulate each win from the .75 versus .750695 coin by dilution. A local null can share the pilot randomness before settings. At false rejection level 10^(−6), Cauchy–Schwarz bounds power above by

    10^(−3) [1+(16/3)·.000695²]^25000 < .001067.

This last bound does not cover continuing the same hidden chain after Bell trials with their individual outcomes retained. Nor is the pilot crossing a general threshold for nonlocality. No experiment or priority verdict follows.

## OPEN

Track the post-test memory under individual setting-resolved outcomes without a stationary restart. Price transmission and storage while the scheduler waits for both signs.
