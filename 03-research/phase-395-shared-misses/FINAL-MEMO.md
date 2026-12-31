# CLOSED · One missed-count nuisance on both banks

## Record check

[394-1](../phase-394-count-independent/FINAL-MEMO.md) reopens for shared detection loss. [Search](bibliography/). Priority OPEN. Preserve CIND2 control, STRP1–4 register, [JEV2–4](../phase-386-joint-envelope/FINAL-MEMO.md) input and [CMP3](../phase-388-common-phase/FINAL-MEMO.md) comparator. The [check](checks/misses.py) adapts the rational variance blocks of joint.py. The first separate gain bounds and four-bit worst variance gave .000657053496 at .0005, inconclusive. The joint gain and occupation improvements below and final rate were selected afterwards.

## MISS1 · PROVED · Two gains from one pilot product

After common vacuum transmission η in [.955,1], independently erase each occupied pilot and second-score port with unknown probability δ in [0,q], recording zero. Empty ports remain empty. Misses occur after the coherent interaction. Pointer and syndrome measurements remain unchanged. At e=.955, t=η/e and x=t(1−δ), the 4000 independent BLC4 pilot bits have probability p=.9ex. Thus (η,δ)=(1,q) and (1−q,0) have identical pilot laws for 0<q≤.045. Even infinitely many such pilots cannot identify both separately.

Keep W=U+H(1−pilot average/(.9e)), U=.995, H=.95. Its mean is U+H(1−x), variance H²p(1−p)/(4000(.9e)²). As before |W|≤2. With g(x)=x[U+H(1−x)] the two calibrated mean gains are g(x)/(1−δ) for the pointer and g(x) for the field. Thus treating both as functions of the pilot product alone would miss a factor.

On each transmission cell [lo,hi] let a=lo/e and h=hi/e. Both gains are at least min(g(a(1−q)),g(h)) by positivity and concavity. Both are at most [g(a)+|g'(a)|(h−a+qh)]/(1−q) by the tangent bound. Let b be the largest absolute deviation of these endpoints from one. Bound Var W by v at the smallest p (above one half) and E W² by A=v+[U+H(1−a(1−q))]². The summed squared conditional bias averaged over pilots is at most R²(b²+h²v), R=.35.

## MISS2 · PROVED · Occupied-weight cost

Given the second occupation string the recorded sum has mean (1−δ) times its true value and variance δ(1−δ) times the sum of occupied squared weights. On each copy the latter observable is the second quantization of I tensor F with F=D² exp(D²/52). It commutes with the pointer coupling since F commutes with D. Its expectation therefore stays 2 Tr(PF) by JEV2, including after averaging the first instrument. In that basis D² has negative off-diagonal and positive diagonal, a sign pattern preserved by all positive powers by conjugating with diag(1,−1). Hence F has nonpositive off-diagonal. Since P has positive off-diagonal and diagonal η/2, the expectation is at most Tr F ≤ u/(1−u/52)<1.26 with u=Tr D². This bound uses no independence among the true counts.

Drop the reduction of the second centered variance by (1−δ)² before averaging axis orders, so JEV3's cancellation still bounds their sum. With N=1414, λ=.501702, the pre-projection risk is at most

    A [2V(D)+extra+(52+N/400)/N+1.26q] / [4N(eλ)²]
    + R² [b²+h²(v+A(odd/N+even)/2)].

Here extra, odd, even are the JEV3 positive series bounds. For V(D) and V(D²) replace η in the positive linear term by hi and in the subtracted positive quadratic by lo, retaining the thermal remainder. The pilot is independent. The centered flip noise has zero conditional cross term. Translation diffusion is included in the first line.

Add STRP4 transfer and CIND2 charges unchanged since thinning is classical, independent of the private controls and never fed back. The [receipt](experiments/misses.txt) lists q in ten-thousandths and risk upper bounds in trillionths over 450 closed cells covering the entire transmission interval. At q=.0008 this gives .000656835365 < .000657 even granting the CMP3 competitor perfect count readout. The .001 row is inconclusive, not a failure threshold. The pilot obstruction does not establish nonidentifiability from joint data. Next test whether joint records can calibrate asymmetric errors including false positives without additional known exposures.
