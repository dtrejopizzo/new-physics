# Exact two-point frontier after empty capture
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2882-20](../phase-2882-uniform-design/LAW.md), [sector SLD](../phase-2875-short-sea/LAW.md). The changed resource is a general fixed POVM after capture. The transfer and incident states do not change.

## PF2883A · CONDITIONAL · Tasks
Keep UD2882P–S. At input diag(1−p,p) estimate p locally, at diag(1−q,q) estimate the coefficient of σ_y/2 locally. Write s=U(1−p)+Vp, w=U(1−q)+Vq, t=Vp/s=1−Vq/w, k=1−2t in (0,1). Use R=(J₁−H)/G and L=J₂w/(UV), where H=(V−U)²/[s(1−s)], G=UV/[sp(1−p)]. Keep one fixed measurement, separate copies and known apparatus. Count the vacuum flag separately. This is without loss for upper bounds because all states and derivatives are number block diagonal, and retaining the sector label can only increase Fisher information by cellwise Cauchy.

## PF2883B · PROVED · All empty POVMs
In the single sector let μ be half the trace measure of the POVM. Its matrix density is I+n·σ with |n|≤1 and ∫n dμ=0. Indeed each entry is absolutely continuous by positivity, the density has trace two, and positivity follows by testing a countable dense set of vectors. With z=n_z the two normalized state densities are 1+kz and 1−kz. Inserting the derivatives from UD2882P gives

    R=∫ (1−k²)z²/(1+kz) dμ,      L=∫ n_y²/(1−kz) dμ.

Put dν=(1+z)dμ, a probability measure, and x=(1−z)/(1+kz). Since ∫z dμ=0, 1−R=∫x dν. Positivity implies

    L ≤ ∫ (1−z)/(1−kz) dν = ∫ f(x) dν ≤ f(1−R),
    f(x)=(1+k)x/(1−k+2kx).

The final step uses concavity by differentiation. Both denominators are positive. If a sector label was discarded the refined point dominates the original, so the decreasing upper frontier still bounds it.

## PF2883C · PROVED · Attainment and implementation
Take an atom at −e_z of μ-weight c/(1+c) and two atoms at (0,±√(1−c²),c) each of weight 1/[2(1+c)] for 0≤c≤1. The mean is zero. The retained ν has constant x, giving

    R=(1+k)c/(1+kc),      L=(1−c)/(1−kc).

This spans the entire upper frontier. In the interior strict concavity forces constant z except at −1 and equality requires n_x=0, |n|=1 almost everywhere. Normalization fixes these three effects up to splitting and null outputs. They need no state-dependent setting. Factor each rank-one effect as a row outer product. Stacking the rows gives a three-by-two isometry by completeness. Complete its columns to a unitary and feed the third input with vacuum. Counting three output ports realizes this POVM on vacuum plus one electron. This adds an output port and coherent mixing, with no claim about its bandwidth or loss.

## PF2883D · PROVED · Optimal sum
Maximize 1−x+f(x) on [0,1]. The derivative is −1+(1−k²)/(1−k+2kx)², so strict concavity gives the unique maximizing x=√(1−k)/(√(1+k)+√(1−k)). Here R=L=1−x and c=1/(1+√(1−k²)). The projective ceiling one is strictly exceeded for k>0. The optimizing measurement is chosen from the specified pair of tasks before any data.

## PF2883E · PROVED · Filled upper bounds
Now use U=.005,V=.19,a=.79,t=.001 and 0≤E≤εI with ε=10⁻⁹ in A=aX+E. For either input let x,z be captured diagonal masses, b=az, e=1−a−x−z+b, T=a+x+z−2b. Actual double mass is b+δ with 0≤δ≤ε by UD2882Q (a+ε+x+z<1). Vacuum is at least e−2ε. The actual single block M differs from M₀=diag(a+x−b,z−b) by E−δI, between ±εI.

At p the original σ_y counts have single probabilities at least T/2−3ε. The double slope differs from aV by at most ε(U+V). Vacuum and single slopes therefore differ from U−(1−a)V and (V−U)/2−aV respectively by at most that error. Substitution bounds R for the original readout.

At q let l=√(UV). The transverse double slope d has |d|≤εl by trace duality on adj E and the vacuum slope is identical. The single slope is lσ_y/2−dI. With m the smaller diagonal of M₀, M≥(1−ε/m)M₀. By the variational SLD formula its information is at most

    [l²/T + 2d²/m]/(1−ε/m).

Indeed in the diagonal basis the Sylvester solve gives l²/T for the off-diagonal term and d² tr(M₀⁻¹) for the diagonal, with zero cross term. The scalar sectors add at most d²(1/b+1/(e−2ε)). This bounds every one-copy filled POVM even with ancillary measurement space, since for an effect Π the squared derivative (Re tr ΠρL_sld)² is at most tr(Πρ) tr(Π L_sld ρ L_sld) by Hilbert–Schmidt Cauchy. At p all filled POVMs have R≤1 by IO2881's directional SLD bound, which uses the same weak joint budget.

## PF2883F · NUMERICAL · Comparison
[Exact replay](checks/control.py) and [output](experiments/control.txt) bracket the optimal empty sum strictly between 1.9386 and 1.9388. Even c=.94 gives R=15651/16151 and L=1500/1547, both above .968. The actual filled σ_y design has R<.791 and L<.268. Allowing arbitrary filled POVMs still gives R+L<1.268, using R≤1. The latter is an upper bound, not an assertion of joint attainability.

## PF2883G · NO-GO · Interpretation
The separation in UD2882S is real against fixed projective mixtures but fails against general terminal POVMs. Even with the enlarged readout available on both sides, the empty optimum wins the specified normalized sum. This does not establish uniform Fisher domination on the entire unknown ball, a finite-risk comparison, or a hardware advantage. The setting now includes a third port. Next test whether a single empty POVM dominates the original filled analyzer for every interior input.
