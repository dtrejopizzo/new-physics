# CLOSED · Bisector rigidity breaks the original-pair relaxation

## Record check

[969-2](../phase-969-pair-transport-recovery/FINAL-MEMO.md) exhausted constraints on the original pairs separately. Here all auxiliary predictions use the same state and the same [953 channel](../phase-953-general-modular-recovery/FINAL-MEMO.md). [Design](DESIGN.md), [sources](bibliography/), [rational control](checks/bisector.py), [receipt](experiments/bisector.txt). No priority claim.

## TBR1 · PROVED · A two-question deficit forces a third prediction

Use the arbitrary von Neumann memory model of PTR1. Write g(n) for optimal sign bias, f for the root fidelity of the common recovery on this state and h(z)=[(1+√(1−z))/2]^(3/2)+[(1−√(1−z))/2]^(3/2). For directions n±=C e ± S v with e,v orthonormal, C,S positive, C²+S²=1 and d=S²≤1/12, put t=(g(n+)+g(n−))/2. For any 0≤z≤1,

    f ≤ h(z)  implies  t ≤ √(1−dz) − (1−g(e))/5.

### The four sign sectors

Take optimal memory symmetries U,V for n+,n−. Set J=(U+V)/2 and K=(U−V)/2. They anticommute and J²+K²=I. Their absolute values commute with both and can be written cos β,sin β for a common operator β in [0,π/2]. On the interior the polar signs of J,K are anticommuting symmetries by functional calculus. The trusted Pauli along e times the first sign and the trusted Pauli along v times the second sign are commuting joint symmetries. Measure their signs i,j=±1 and β as a mathematical test. At either endpoint replace the missing sign by an independent fair coin. Under the product reference conditional on β the signs are uniform on four outcomes: each sign and their product have zero trusted trace. At endpoints this follows by the coin rule. The angle law ν is identical under signal and reference since β belongs to memory.

Write p_ij for the conditional signal probabilities, well defined by the four Radon–Nikodym derivatives against ν. The measured inequality of GMR2 gives

    f ≥ ∫ Σ p_ij^(3/2) dν,    t=∫ Σ p_ij (i C cos β+j S sin β) dν.

For continuous β use finite partitions by the ranges of the four conditional probabilities and pass to uniform step limits. Coin splitting leaves the measured moment invariant. Write P=p(+,+)+p(+,−), the mass of i positive. Its signed mean integrates to 2∫P dν−1≤g(e), since the sign of J extended by zero on its kernel is a valid prediction contraction.

### Cost of the wrong longitudinal sector

Let T=√(1−dz). On [C,1] define H(u)=h((1−u²)/d). By PCF3 it is increasing convex with supporting slope m=H′(T)≥3C/(4√2 d), using one-sided slopes at endpoints. At each angle put q=min(p(+,+),p(+,−))/P when P>0 and zero otherwise. Write u=√(C²+d(1−2q)²). The score contribution t_β is at most P u+(1−P)S by Cauchy–Schwarz on the positive sector and the maximum on the negative sector. Its cost obeys

    Σ p_ij^(3/2) ≥ P^(3/2) H(u)
      ≥ P H(u) − (1−P)/2
      ≥ H(T)+m(t_β−T)+(1−P)[m(T−S)−H(T)−1/2].

The middle step uses the tangent at one of P^(3/2) and H(u)≤1. Since T−S−3/(2m)≥C−S−2√2 d/C>2/5 throughout the specified range, integrating gives TBR1. This proof does not require equality in a recovery theorem.

## TBR2 · PROVED · A recursive joint certificate

Take three equally likely directions at azimuths 0,120,240 degrees with common positive longitudinal component and transverse radius s in (0,1/3]. Put d=3s²/4, the squared sine of any pair half-angle, and let t be their mean bias. The three normalized pair sums form a second trine with reversed transverse directions and radius s/(2√(1−d)). Denote successive squared pair sines by d_k and mean biases by t_k, starting at d,t. Then

    d_(k+1)=d_k/[4(1−d_k)],   d_k/4≤d_(k+1)≤d_k.

If f≤h(z), averaging TBR1 on the three edges yields

    1−t_k ≥ 1−√(1−d_k z) + (1−t_(k+1))/5.

All these inequalities are simultaneous because the state and channel never change. Iteration gives a convergent series with nonnegative omitted terms. Keeping the first radical and using 1−√(1−x)≥x/2 on the rest gives

    t ≤ √(1−dz) − dz/38,     t² ≤ 1−(21/20)dz.

Indeed the tail coefficient is half the geometric sum of (1/20)^k for k≥1. Squaring uses 2√(1−dz)/38−dz/38²>1/20. The rational control checks all constants.

## TBR3 · PROVED · Strict improvement and scope

Let D=21d/20. For t≥√(1−D) the common channel guarantees

    f ≥ h((1−t²)/D).

For f≥h(1) invert the preceding inequality using z=h^(-1)(f). Smaller f is excluded even at the threshold by the strict squaring estimate at z=1. The guarantee applies uniformly to families with this minimum bias. For √(1−d)≤t<1 it strictly improves the exact original-list pair relaxation of PTR4 because h decreases strictly. The factor 21/20 improves the geometric coefficient, not fidelity by five percentage points.

For example at s=7/25 and bias 99/100 the old lower bound is h(199/588), the improved lower bound is h(995/3087) and the Bell upper comparison for the minimax value is h(199/784). Thus a gap survives. This is a common-state deduction about counterfactual question choices, not a simultaneous sharp joint measurement. Next test whether a tighter accounting for negative-sector cost closes the remaining coefficient gap to 4d/3. All global gates remain open.
