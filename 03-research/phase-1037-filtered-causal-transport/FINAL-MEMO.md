# CLOSED · A finite-linewidth source at the compact frontier

## Record check

[1036](../phase-1036-causal-transport/FINAL-MEMO.md) routes 1036-1 and 1036-2 reopen with a stationary filter. Keep [1035 CSL3](../phase-1035-compact-source-leakage/FINAL-MEMO.md), [1033 ATF](../phase-1033-absolute-transport-frontier/FINAL-MEMO.md) and [085 CACT1](../phase-085-capture-action/FINAL-MEMO.md). [Design](DESIGN.md), [search](bibliography/), [checks](checks/filter.py), [receipt](experiments/filter.txt). The input-side idle subtraction and the translation proof were selected during analysis. Priority OPEN.

## FCT1037A · PROVED · Causal inverse design

Use retarded dimensionless time. Let x be memory amplitude, y the auxiliary level, i incoming and o outgoing field, γ any fixed strictly positive amplitude decay rate. Choose complex hopping u of compact support:

    x' = −conj(u)y,     y' = ux−γy+√(2γ)i,     o=i−√(2γ)y.

The memory is free outside the drive. The auxiliary is coupled to the line throughout. This is a passive Markov dilation of a source with a finite response time 1/γ. Use the stable incoming solution at minus infinity. The differential flux identity for |x|²+|y|² has right side |i|²−|o|². For square-integrable inputs y vanishes at both infinities by exponential convolution and compact drive (first approximate by compact inputs on the free tails). Solving backwards with o prescribed changes −γ to +γ and imposes the stable terminal condition. Thus the scattering map is unitary between the memory plus line spaces.

Write R for convolution with exp(−γt) on t>0, zero otherwise. The idle line operator W=I−2γR is a Fourier multiplier of modulus one. Use the scattering map composed on the INPUT with diag(1,W*). This is a comparison convention, with no anticausal filter in the circuit. It preserves the emitted column and the incident stationary thermal state. It multiplies input frequencies of the driven-minus-idle line kernel and the memory row by phases only. Without removing the idle response the difference from identity is not Hilbert–Schmidt: W−I is a nonzero multiplication operator on a nonatomic band, hence noncompact by testing disjoint normalized indicators on a subband bounded away from zero.

Let g be the normalized CSL3 time waveform, p between q and 3q. For zero line input and initial unit memory prescribe

    y=−√(p/(2γ))g,    z=y'+γy,    B=1−p∫_{−∞}^t |g|²−|y|²,
    x=√B exp(iφ),    φ'=−Im(conj(z)y)/B,    φ(−∞)=0,    u=z/x.

Below B≥1/2 for sufficiently small e. Since B'/2=−Re(conj(z)y), we have conj(x)x'=−conj(z)y, proving both equations. The emitted column is exactly √p g, the terminal auxiliary for this input is zero, and the memory survival probability is 1−p.

## FCT1037B · PROVED · Control bounds

Put M(g)=∫|ξ| |ĝ(ξ)|² dξ and a=e/(2cq), as in DTL1. For the CSL3 family τ=aH diverges with τ=o(L), M(g)=O(a), with o(a) above |ξ|=1/L². Also

    ||g||∞+||g'||∞+||g''||∞ = O(√(aL)),
    ||g'||₂²+||g''||₂² = O(a).

Here and below constants may depend on γ and fixed construction parameters. To check these extra bounds, on the unit time interval the inverse chart Gaussian has derivatives through order two bounded by polynomials in τ: differentiating uses inverse Jacobian factors bounded by constants times exp(|chart coordinate|), absorbed by the Gaussian of variance O(τ^(−1/2)). It extends smoothly by zero. Rescaling to length H supplies H^(−1/2−j) for derivative j in sup norm and H^(−j) in L². Since H=τ/a and L grows only logarithmically in 1/e these terms meet the stated bounds. For the uncut time tail the frequency L¹ norm is O(√(τL)) in unit coordinates. After rescaling this gives O(√(aL)) and its physical band ends at 1/L². Its squared L² derivative norms through order two for j≥1 are bounded by the first moment O(a) because of that band. Multiplying by the smooth time cutoff adds bounded derivative factors O(1/H) and O(1/H²). Normalization tends to one.

Thus B is bounded below as claimed, ||x'||∞=O(p aL)=O(a), ||u||₂=O(√p), and ||u||∞+||u'||∞=O(√a). Also M(u)=O(pa). Indeed M(z)=O(pa) by the displayed L² estimates and |ξ|³≤ξ²+ξ⁴. The multiplier 1/x is bounded with increments ≤C min(1,a|r|). In the CAT10362 difference integral the extra cost is O(a)||z||²=O(pa). In particular a fixed positive peak and slew cap on u is eventually respected. These bounds are not uniform for γ tending to zero.

## FCT1037C · PROVED · Separate moments and transfer

Let G(t,s) be the memory-to-memory entry of homogeneous propagation from s to t≥s. Its modulus is at most one by flux. By variation of constants around the idle auxiliary response the driven-minus-idle line map is

    2γ R A R,    A(t,s)=u(t) G(t,s) conj(u(s)) 1_{s<t}.

Indeed subtract the idle auxiliary √(2γ)Ri. Its contribution drives the memory by −√(2γ)conj(u)Ri, and the resulting memory drives the auxiliary through R. We have ||A||_HS≤||u||₂²=O(p). The two outer Fourier multipliers satisfy sup_ξ |ξ| |R̂_multiplier(ξ)|²≤1/(2γ). Hence the relative line kernel K=2γ R A R W* has both separate absolute moments finite, each O_γ(p²). This addresses the obstruction of CAT10363 on a stationary reference.

For the sharper transfer bound denote translation by r with a subscript r. The joint shift of G corresponds to replacing u by u_r. Uniformly in s,t,

    |G_r(t,s)−G(t,s)| ≤ C_γ ||u||₂ ||u_r−u||₂.

To see this, integrate x'=−conj(u)R(ux) from s with initial x=1 and truncate convolution below s. The integral operator on bounded x has norm at most ||u||₂²/γ by Cauchy–Schwarz and the convolution bound. This tends to zero. Subtract the two equations and absorb the difference term, bounding the two coefficient differences by the displayed product. Thus the Hilbert–Schmidt norm of the jointly translated A minus A is ≤C_γ √p ||u_r−u||₂ by expanding its three factors. The step does not move under joint shifts. R and W* commute with translation. CAT10362 then gives

    ∫∫ |ξ−ζ| |K̂(ξ,ζ)|² dξ dζ = O_γ(p M(u)) = O_γ(p²a).

The separate estimates alone would not imply this asymptotic price.

## FCT1037D · PROVED · Return charge and operational law

In the relative unitary write the memory row as (α,√p h*) and the outgoing column as (α,√p g). Then |α|²=1−p, ||h||=1 and h=−(I+K)*g/α by column orthogonality. By |ζ|≤|ξ|+|ξ−ζ|, Cauchy–Schwarz in ξ and the transfer estimate,

    M(K*g) ≤ 2||K||²_HS M(g)+2∫∫ |ξ−ζ| |K̂(ξ,ζ)|² dξ dζ = O(p²a).

Here K*g denotes adjoint application. Thus M(h)=M(g)+O(pa), with o(a) above 1/L². The thermal vacancy averaged in h equals 1/2+O_k(a). All entries depend continuously on p by the explicit drive and propagation estimates. The memory vacancy therefore equals the required q for some p between q and 3q, with p=2q(1+O_k(a)).

As in CAT10364 the memory legs and line contribution give S=pM(g)+o(pa) and P=(3/2)pM(g)+o(pa). This relative unitary meets even the original separate-moment domain. The strict CSL3 slack absorbs the errors. Hence for log(1/ε)/τ tending to β in [0,π/2), the leading optimal fraction 1−2β/π of the signed ATF information is attained at every fixed γ>0 within the stated compact and thermal regime. The converse is CSL2. The paid phase-offset risk requires diverging total information as before.

This proves a finite-response source statement relative to an always-on resonance. The auxiliary still sees a Markov line. It does not prove finite total cycle time, receiver storage, or operation at 100000 shots. The comparison does not charge the idle device as a switchable component. Next test whether truncating the idle history and resetting the auxiliary preserves the contrast when no infinite preparation or readout tail is allowed.
