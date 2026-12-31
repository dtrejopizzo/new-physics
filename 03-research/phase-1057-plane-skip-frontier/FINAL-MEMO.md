# CLOSED · Sharp expected cost with optional symmetric first access

## Record check

[Design](DESIGN.md), [search](bibliography/), [check](checks/frontier.py), [receipt](experiments/frontier.txt). Reopen [1056](../phase-1056-plane-first-skips/FINAL-MEMO.md) route 1 by allowing all plane stops and completing the one-skip projection. Parameters chosen after analysis.

## PSF1057A · PROVED · Plane-only termination bound

Use the projected pair at nominal zero with transmission 0<d<1. Permit arbitrary finite classical trees as in [1055](../phase-1055-collective-hole-bound/FINAL-MEMO.md), including quantum memory, attaining full pointwise Fisher information. Write p₀ for probability of no partner grant. Each leaf has zero score deficit. By CHB1055A for a plane-only leaf E, both label partner directions are hidden, so E annihilates each support configuration missing either occupied-bank c orbital. Indeed the trace there is a sum of nonnegative diagonal entries with strictly positive weights on all such configurations. Positivity then kills their vectors.

Order planes before hidden modes. Project these vectors onto hidden vacuum. The one-particle occupied span (s,a) projects invertibly onto the plane (s,u), since a projects to u/√2. The line f orthogonal to c within (s,a) projects to a nonzero vector orthogonal to memory m, because m lies in the plane and in span(c,b). Taking exterior powers, configurations missing c in one label therefore project onto the entire plane subspace missing m in that label, with arbitrary plane occupations in the other. Since E acts on planes alone, it kills both such subspaces. Hence every zero-grant effect is supported on B₀=n(m₊)n(m₋). Summing and using completeness gives p₀≤x², x=3d/4. This bound requires no prescribed first direction.

Now require that whenever a direction is granted first it is the symmetric partner S. Write p₁ for exactly one grant. Then p₀+p₁<d by [OSS1054D](../phase-1054-optimal-silent-skip/FINAL-MEMO.md): grant S in advance and ignore it on the zero-grant paths. Thus the expected number of saved directions satisfies

    2p₀+p₁ < d+x².

This permits informative stops. It is a statement about exact nominal equality on one pair, not a converse for arbitrary collective coding.

## PSF1057B · PROVED · Completing the one-skip projection

Keep B₀=n(m_S)n(m_D). In the two-dimensional orbital span (c_S,b_S), let w_S be the real unit vector orthogonal to m_S, specifically (c_S−√3 b_S)/2. Use the one-skip projection

    B₁ = n(c_S)(1−n(b_S))(1−n(m_D))
         + n(w_S)(1−n(m_S)) n(m_D).

The second term is the added branch. Both terms are measurable after S access, mutually orthogonal by D occupation, and orthogonal to B₀. Use a binary test of their sum. The first kills L P by PFS1056A. For the second, the score term replacing c_S by b_D leaves both c_S and b_S empty. The term replacing c_D by b_S leaves both c_D and b_D empty, hence m_D empty. Thus B₁ L P=0 as well. These are identities on the initial support, not independence assumptions about postselected states.

The nominal weight of B₁ is d(1−x)+(d/4)x by independence across S,D and squared overlap 1/4 between w_S and c_S. Consequently B₀+B₁ has weight d. Use the two sequential weak filters of PFS1056B with common parameter e>0 below one and these new projections. Their continuing operator K is invertible and fixes L P. Measuring K⁻¹ L K⁻¹ on continuation with zero on stops therefore retains all nominal score before capping. The mean saving is (1−e)(d+x²). This proves the unattained supremum in PSF1057A.

For d=4/5 the infimum expected grant fraction is 1−(d+x²)/2=0.42. For any larger fixed fraction take e small but fixed and repeat independently. The exponential overflow argument of PFS1056B applies unchanged to costs in [0,2] and bounded scores, so absolute projected deficit vanishes. The unrestricted asymptotic infimum is now bracketed by 20 and 42 percent. The compulsory symmetric-first threshold from 1055 still applies when skipping both is forbidden.

## PSF1057C · PROVED · Thermal finite test below half rank

Keep the actual thermal comparison of PFS1056C, n=50000 pairs, known midpoint, Gaussian scale 0.005 rad truncated at ±0.1, e=1/25. Reduce the common cap to 47000. Since this is below n, check the count of surviving pairs before any S grants, then the remaining budget before D grants. Abort with estimate zero on either overflow. The uncapped total cost dominates the first count, so this abort event equals total overflow under a common realization.

B₀ remains phase invariant and B₁ is a real projection, so its probability varies by at most 2t² by the same generator norm. The worst-case mean cost margin per pair is at least 43/1250. The projected overflow bound exp(−n(43/1250)²/2) is below 10^−11. The moment bounds in PFS1056C rely only on the silent identities, real projections and e. Thus the clipped sum estimator still has J=60000, mean remainder coefficient 16n/6 and variance correction coefficient 8n/e. The [1052](../phase-1052-mixed-bank-frontier/FINAL-MEMO.md) fresh optimum now uses the lower-rank branch, 2n·2/7 + 47000·16/35 = 350400/7.

The check adapts the 1056 rational certificate, including thermal transfer 1600h²·10^−30 per comparison. It prints the maximal mean saving, cost margin, fresh information and outward risk bounds in trillionths. The stored risk is below 0.000010033001 rad² and all fresh risks exceed 0.000011104060 rad². A trial assertion of ten percent reduction failed with these bounds. The verified reduction exceeds 9.6 percent. This prices partner rank and shots only. Storage coherence, gate synthesis and initial phase calibration are assumptions. Priority remains open.

Next test first directions chosen conditionally on a plane instrument. The common missing D direction used for p₀+p₁ is then unavailable.
