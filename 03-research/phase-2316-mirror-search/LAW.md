# A reflected carrier is searchable

## Record check
[2315-9](../../05-meta-and-planning/ROUTES-INDEX.md) asks for restricted profiles. Local search including context for carrier bisection and sideband search gave no prior solution. [Screen](bibliography/). This changes the allowed modulation, leaving the original complex lower bound intact.

## MS2316A · CONDITIONAL · Setup
Use [2315A](../phase-2315-hidden-carrier/LAW.md) with known unit gains and efficiencies, fixed known θ>0 and the first independent blank per attempted block. Put M_s(t)=exp(2πist). Let integer K≤k≤2K, δ=ε/K for fixed known small ε>0. Consider either F=1+2δ cos(2πkt) or F=exp(2iδ sin(2πkt)). The type may be unknown. Both have bounded slope ≤8πε and fit corresponding profile classes with slack. The control is F=1+δ M_{−k}. Use physical drive F b and row conjugate(F b) times exp(−∫_t^{1/2}|Fb|²/2).

## MS2316B · PROVED · Thermal comparator
Choose a nonzero real smooth compactly supported envelope u inside I. Command b=c M_{−s}u/K with K≤s≤2K and fixed c>0 small enough for peak and slope caps since s/K≤2. Set

    D(x)=∫ C(ξ+2πx)|û(ξ)|² dξ

using unitary angular Fourier transform and decreasing thermal multiplier C. D is strictly decreasing by pointwise comparison, D(0)=||u||²/2 by symmetry. For x≥K it is O(K^−m) for every fixed m by splitting at −πx and using smoothness and the positive-frequency thermal tail.

Uniformly in k,s the survival factor is 1+O(K^−2). Both conjugate profiles are 1+δ M_{−k}±δ M_k+O(K^−2) in sup norm by Taylor expansion. Applying √C to the row therefore leaves cε√C M_{s−k}u/K² up to O(K^−3) in norm since the other two shifted envelopes are superpolynomially suppressed. Thus the blank click probability satisfies

    K⁴ p = c² ε² D(s−k)+O(K^−1).

For the one-sided control only shifts s and s+k occur to first order, hence p=O(K^−6). The same control estimate holds for the bounded three positive row shifts of 2315C. This comparison uses a continuum thermal sea and the exact survival law.

## MS2316C · PROVED · Adaptive resolution
For candidate integer interval [a,b] split at j=floor((a+b)/2), s=j+1/2. Compare K⁴ times the empirical click frequency with the midpoint of c²ε² D(±1/2), choosing the upper half for larger readings. The gap between these two constants is strictly positive. For large K the true scaled mean is at least one quarter gap from the threshold on the correct side. Each conditional block has independent Bernoulli blanks at the chosen setting. With ceil(K⁴ log³ K) repetitions the scaled average has variance O(log^−3 K) since p=O(K^−4). Chebyshev and a union bound over at most ceil(log₂(K+1)) splits give uniform error O(log^−2 K) in O(K⁴ log⁴ K) attempted blocks. No accepted-source conditioning is used. The one-sided control instead has vanishing probability of any click over this schedule by the union bound.

## MS2316D · NO-GO · Scope of failure
A common history reference close in total variation on average over these mirrored frequencies cannot persist to this budget. Under any k-independent reference the average probability of outputting the right k is 1/(K+1), whereas under the true laws it tends to one. Average total variation thus tends to one. This kills direct transplantation of the common-reference step to these single tones. It does not show that identifying k identifies the source sign, that dense spectra are searchable, or that arbitrary predictable drift permits the comparator.

## MS2316E · NUMERICAL · Control
[Exact enumeration](checks/control.py) checks the noiseless split and depth only. It supplies no continuum or statistical evidence beyond that finite check.
