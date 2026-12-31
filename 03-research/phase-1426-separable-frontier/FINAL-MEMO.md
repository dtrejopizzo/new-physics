# CLOSED · A finite separation across triples
## Record check
[Search](bibliography/). DERIVED. The simulation in 1425 motivates a different control for [1413](../phase-1413-common-attenuation/FINAL-MEMO.md). No inference about optimal decoding of the Bell receiver. Compare worst expected squared Euclidean error on the closed disk of radius f=1/10 at known r=−9/10. The same separation holds with worst case over the original r interval since it contains this point and the clock certificate is uniform. Use the same predetermined or independently randomized known coordinate signs, triple channel, timing and input model as 1413. Allow the control noiseless readout of all returned modes within each triple, arbitrary classical processing and any POVM separable across triples. Local charge pinching preserves all probabilities by 1412 and leaves an ordinary tensor product of local charge blocks. Separability refers to these blocks. Inter-triple coherent mixing or shared quantum memory inducing nonseparable effects is outside the control.

## SF1426A · PROVED · Conditional trace budget
Grant the correlated initial word and the classical branch labels of [1412 B](../phase-1412-spectator-access/FINAL-MEMO.md). Their law is parameter independent. Conditional on them the state factors. Each informative factor has diagonal a,b with a+b=1 and off-diagonal √(ab)(x−iy) up to known signs. For a positive effect E with diagonal u,v, probability p and origin probability p₀,

    ||∇p||² ≤ 4ab uv,   p ≥ (1−f)p₀,
    uv ≤ (au+bv)(bu+av).

These follow from positivity, twice the geometric mean bounded by the sum, and ab(u−v)²≥0. Thus the local trace Fisher contribution is bounded by the positive linear functional 4ab(bu+av)/(1−f). Null effects on the support can be dropped. Constant factors cost zero.

Refine each separable effect into positive products. Coarsening decreases Fisher information by Cauchy. In the refined trace Fisher sum, terms involving distinct slots i,j sum to zero for each coordinate. They contract the identity resolution with the two state derivatives and all remaining states, giving a product containing zero traces. Each diagonal term is bounded by contracting the same resolution with the local linear functional and the other states, hence costs at most 4ab/(1−f). This also covers arbitrary outputs by finite binning of disk-projected estimates with uniformly vanishing risk error. No independence of the unconditioned observations was assumed.

Vacuum has weight P=(1+r)²/8 and intact signal. Only b-only and c-only contribute further, with (mass,w) equal to ((1−r)²/8,1/4) and ((1−r²)/8,3/4). With t=0.98505² the filtered branch has α=1−w+tw, β=tw, a=α/(α+β), probability (α+β)/2. Remaining intact mass is (1−t)w. Consequently for n attempts the averaged trace is at most nJ/(1−f), where

    J=P+Σ mass [2αβ/(α+β)+(1−t)w].

## SF1426B · PROVED · Biased minimax floor
For θ=(x,y) use density 3(1−||θ||²/f²)²/(π f²) on the disk. The squared scaled radius z has density 3(1−z)². Prior trace information is 16 E[z/(1−z)²]/f² = 24/f². The likelihood score is conditionally centered so prior and likelihood informations add. Integration by parts against the joint law gives expected inner product of estimate minus θ with joint score equal to two, since the boundary density vanishes. Projection onto the disk only reduces loss. Cauchy and worst risk dominating average risk give at n=101000

    risk ≥ 4/(nJ/(1−f)+2400) > 0.000160366.

## SF1426C · CONDITIONAL · Receiver separation
Under CA1413C clock assumptions including independent faults, prescribed operations and 50 pauses, 100000 attempts give risk ≤0.000134598 by summing the two uniform bounds. Thus worst risk falls by at least 16 percent against every such separable receiver even with 101000 attempts. [Arithmetic](experiments/local.txt). This compares bounds, neither optimum is determined. It does not establish a Bell violation, a hardware gain or a continuum result. Next test whether bounded positive-energy pulse overlap and calibration preserve this gap. All gates OPEN.
