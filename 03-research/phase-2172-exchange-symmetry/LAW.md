# Exchange symmetry removes the isotropy requirement
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CG2171](../phase-2171-coupled-gap/LAW.md), [ES2167](../phase-2167-exchange-standard/LAW.md), [FT2169](../phase-2169-free-tensors/LAW.md). The same finite experiment is used. No priority claim.

## XS2172A · CONDITIONAL · One scalar source condition
Use CG2171A with arbitrary real correlation tensor T on the constructive side, fixed for the entire equal-marginal ball |s|≤.15. Require the two-qubit state with those marginal and correlation coefficients to be positive throughout this ball and

    h=−tr(T)/3 ≥ .65.

No symmetry, alignment or small off-diagonal entries are assumed. Keep independent pairs, common rotations π+δ conditional on occupation, independent equal-efficiency clicks e=.98, q=.99e, trusted axes and ideal storage. The two-instrument separable comparison is unchanged. The trace condition is equivalent to input singlet probability at least .7375. This is prior information on the source, not a confidence statement obtained from the same data.

## XS2172B · PROVED · Physical bounds
Write k=−(T_xx+T_yy)/2, z=−T_zz and a=(T_xy−T_yx)/2. For every axis j choose marginal s opposite j of length .15. The joint ++ probability (1−.30+T_jj)/4 must be nonnegative, so −T_jj≤.70. Since 2k+z=3h we have .625≤k≤.70 and z≤.70. Nonzero skew is possible: add T_xy=.01, T_yx=−.01 to −.65I. The unperturbed minimum eigenvalue is at least (.35−.30)/4 by the singlet decomposition, and the perturbation norm is ≤.02/4. The bound applies to the entire ball.

## XS2172C · PROVED · Ordered readings with unordered conditioning
For relative angle Δ=α₁−α₂ the rotated tensor is R₁ T R₂ᵀ. Direct multiplication gives

    E H = a cos Δ + k sin Δ,
    E H² = (1+z)/2,
    tr(R₁ T R₂ᵀ) = −z−2k cos Δ+2a sin Δ.

Here expectations condition on occupations and survival. The symmetric traceless planar part and correlations involving one axial and one transverse index disappear from these expressions.

Keep the sign in Z=B(C₂−C₁)H but condition only on the sums C₁+C₂ for each pilot pair. This preserves both the discordant count K and the clipped occupancy estimate p̂. Given sum one, interchanging sites preserves the joint distribution of flags and occupations, flips Δ and reverses the multiplier C₂−C₁. The cosine term therefore cancels while the sine term adds. The two conditional moments become

    E Z = q² k (1−p)/(1−ep) sin δ,    E Z²=q²(1+z)/2.

They are common to all discordant pairs under this conditioning. Conditioning on the full ordered flags as in the isotropic proof would leave a skew contribution. Dropping the order in the statistic would instead remove the desired sine term.

## XS2172D · PROVED · Transfer error with a clipped fraction
Use the CG2171D estimator unchanged, m=2200 pilot pairs, c=.665e and real part G=.498. In CG2171E replace .68 by .70 in the variance factor and use the two k endpoints from B for the relative distortion bound D. With r=k(1−p)/[(1−ep)c], the imaginary conditional bias for K>0 equals

    sin δ [(p̂²−p²)+(r−1)p̂²].

The sign of r−1 is fixed before sampling. Let U be the raw click fraction divided by e minus p. It is centered and E U²≤1/(8me²). Clipping preserves the direction of deviations or gives zero, and |p̂²−p²|≤2(.53)|U|. The positive part of the cross term needs only one sign of U. For either sign E(±U)_+=E|U|/2≤1/(2√(8m)e). Dropping the indicator of K>0 after bounding positive parts is valid. It follows that m times the expected squared bias on K>0 is bounded by

    (b₁²+b₂²+b₁ b₂)/25,
    b₁=2(.53)/√(8e²),  b₂=.53² D√m.

Replace B₀² in CG2171E by this expression. The random denominator, zero-count and real approximation bounds there still apply. Denote the resulting scaled transfer bound by V.

## XS2172E · PROVED · Data variance and ball budget
The terminal first moment is independent of T by the cube sign average. The individual coordinate second moments use only 1+tr(R₁ T R₂ᵀ)/3. Both squared data weights are symmetric under flag exchange. Hence the skew sine term integrates to zero even after weighting. The matched factor is 1−h≤.35 and the excess on mixed occupations is ≤4k/3. Thus the transverse second moment numerator is bounded by

    T₀=.35 S+(4/3)(.70)(1−e)/(2e),

with S as in PP2166B. For the axial weight 1+.55(1−2C₁)(1−2C₂), both occupied sites have click disagreement probability 2e(1−e). Accounting for this in FT2169E yields

    A=.35[(.47²+.53²)1.55²−2(.47²)e(1−e)2.2]
      +(1+4(.70)/3−.65)[.45²+(1−e)2.2]/2.

For the conditional bias use |s_transverse|²+s_z²≤R², charging the larger coefficient only. The resulting N-scaled worst risk is bounded by

    2N(A+2T₀/G²)/[(N−2m)q²] + N R² max(V/(mG²),.0018²).

This argument controls the indicated moments, not the full distribution of vertex outcomes.

## XS2172F · NO-GO · Exchange asymmetry
At δ=0 the conditional H mean is a on matched occupations and −a on mixed ones. If click efficiencies are e₁,e₂, direct averaging gives E Z=q² a(e₂−e₁)p(2p−1). For p=.53 and the skew example this is nonzero whenever efficiencies differ, assuming unchanged common signal survival. Thus the raw signed mean alone need not be centered at zero phase. This counterexample concerns the uncorrected statistic, not all estimators.

## XS2172G · NUMERICAL · Decision
[Replay](checks/control.py), [output](experiments/control.txt). Exact rational arithmetic with upward roots at 10⁻¹⁵. V<.415490 and the risk upper bound is below 5.764861. Against the unchanged CG2171 floor above 5.78 this gives more than .2619 percent reduction for all physical fixed tensors with the stated singlet fraction, under free allocation within the two instruments. The margin is small. The result uses 2200 calibration and 17800 reconstruction pairs, with the same costs as CG2171F. Laboratory feasibility is unverified.

## XS2172H · OPEN · Next
Test an efficiency-balanced estimator and price calibration of unequal click rates. Separately, allowing T to encode s changes the lower-bound experiment. Neither that extension nor a claim against general classical simulators follows. Independent priority remains open.
