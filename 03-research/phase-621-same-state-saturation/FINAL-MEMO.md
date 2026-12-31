# CLOSED · Same-state saturation

## Record check

[620-1](../phase-620-bell-information-cost/FINAL-MEMO.md) reopens at a common test and estimation point. [Search limits](bibliography/README.md). The tilted plane, general entangled-state extension and finite-window tolerances were selected after design. [Exact arithmetic](checks/quartet.py) checks each central directional Fisher sum in Q(√2) and [receipt](experiments/quartet.txt) checks bounds. No priority clearance.

## SSS1 · PROVED · One quartet attains both maxima

Use [618](../phase-618-collision-contrast/FINAL-MEMO.md) with one electron per rail pair and outcomes ±1. Reparameterize the two unknown local phases by ξ=α+θ/2 and ζ=β+θ/2. Up to global phase and local phase rotations the state is

    ψ=exp(iθ Z⊗Z/4)|++⟩.

Choose axes in frames centered at the nominal ξ,ζ and hold them fixed when differentiating. Equivalently start at ξ=ζ=0. This change of variables adds nuisance directions to the target derivative and leaves efficient information unchanged. Write c=cos(θ/2), s=sin(θ/2), take 0<θ<2π, and put D=(Y+Z)/√2. The local means point along X with length signed by c. The nonzero correlation entries are XX=1 and YZ=ZY=−s, as follows by expanding ψ=cos(θ/4)|++⟩+i sin(θ/4)|−−⟩.

Take independent fair settings with

    A₀=X, A₁=D, B₀=(X−sD)/√(1+s²), B₁=(X+sD)/√(1+s²).

Here s is the nominal value. The CHSH combination E00+E01+E10−E11 is 2√(1+s²). This is maximal: write the sum and difference of Bob's unit vectors as 2 cos t u and 2 sin t v with orthogonal unit u,v. For correlation matrix T the result is bounded by 2√(‖Tu‖²+‖Tv‖²) by Cauchy–Schwarz. Since T*T has eigenvalues 1,s²,s² the bound follows. At π this yields 2√2.

For any pair a,b of these axes, let P be the rank-one projector for signs x,y. The horizontal derivative at fixed centered phases is i Z⊗Z ψ/4. Direct Pauli anticommutation gives

    Re ⟨ψ,P (Z⊗Z)ψ⟩ = xy(a_z b_z − a_y b_y)/4 = 0.

Indeed single-axis terms involve vanishing local Z means, and the transverse product uses only XX. The last equality uses a_y=a_z and b_y=b_z. Thus each outcome derivative amplitude is a real multiple of its state amplitude when the latter is nonzero. All probabilities are positive: for A₀ they factor as (1+xc)(1+xy/√(1+s²))/4. For A₁ they are [1+y(c ± x s²)/√(1+s²)]/4, strictly positive since (1+s²)−(|c|+s²)²=s²(1−|c|)²>0.

Consequently the classical directional Fisher is four times the squared horizontal derivative norm, 1/4, separately in each setting. The classical cross information with any nuisance derivative equals four times the real derivative inner product, by the same real-multiple property and completeness. Both vanish because the nuisance generators are local Z rotations and the local Z means vanish. Hence efficient information is 1/4 even with unknown offsets. This is the unrestricted upper bound CCT2. In particular at π, each probability equals (1+xy(−1)^(ij)/√2)/4, with derivative −[x(1−i)+y/√2]/8 for setting indices i,j. The independent sum in the receipt uses these probabilities.

## SSS2 · NO-GO · No positive pointwise price from CHSH alone

The quartet is used on every trial. Every target S in (2,2√2] occurs in SSS1 with zero efficient deficit, even when S is optimal for its state. Thus no strictly positive deficit depending only on that same-state violation follows in this model. No dark outcome or vanishing allocation is required. The pointwise design uses nominal axes and does not solve global acquisition. For example some other local phases rotate the axes out of the equality plane. [BIC2](../phase-620-bell-information-cost/FINAL-MEMO.md) remains a uniform cross-state obstruction. The universally saturating product-axis premise of RCF4 is absent.

## SSS3 · CONDITIONAL · Finite strip and full-sample evidence

Use the fixed π quartet throughout, the [CCT3](../phase-618-collision-contrast/FINAL-MEMO.md) finite collision and vacuum capture, and 50000 independent identically prepared pairs. Assume |θ−π|≤0.2, |ξ|,|ζ|≤0.01 relative to the nominal frames, ideal axes, identical transmission p between 0.95(1−1/256²) and 0.95, and fresh independent fair settings. Missing or double local counts give zero. No selection or fitted orientation. At zero offsets the infinite-strip lossy CHSH mean is p²√2(1+s). Here s≥0.995. Rotating a local observable by either offset changes its norm by at most 0.01 in difference, so each product expectation changes by at most 0.02. Use the looser 0.04 per product. Strip TV distance below 1/2000 costs another 0.001 per product. Thus the mean exceeds 2.30.

Average 4(−1)^(ij)xy over all trials and reject the local bound at 2.10. Under a setting-independent local hidden variable with fresh private choices and no remote current input, the conditional mean is at most two by the deterministic sign bound and convexity, even with past memory. Conditional Hoeffding gives false rejection ≤exp(−15.625). This is a model assumption about measurement separation, not an experimental closure of loopholes.

On the same trials average 2 times Alice's signed result times the indicator of i=0. Its mean differs from 0.95 c by at most 0.001+1/256²+1/20000 by strip distance, loss and the cosine of ξ. Divide by 0.95, clip to [−0.15,0.15] (containing the true c) and apply twice arccos. With sample mean error ≤0.05 the angle error is <0.12 radian by derivative bound 2/0.98. Hoeffding for the two sample averages and a union bound give joint failure below 4 exp(−15.625)<10⁻⁶ under the stated alternative. This local confidence guarantee requires prior centering. No ideal Fisher equality is claimed for losses, nor is the simple marginal estimator claimed efficient.

## OPEN

Can the required axes be learned from the same budget with no nominal phase information, retaining Bell validity and quantifying the cost near weak entanglement? A drifting detector and filled sea remain outside SSS3.
