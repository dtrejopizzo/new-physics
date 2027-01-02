# Late energy excludes the strong branch
## Record check
[Design](DESIGN.md), [screen](bibliography/), [gap and bright fraction](../phase-2865-volume-gap/LAW.md), [guard inverse](../phase-2863-guard-spectrum/LAW.md), [Bernstein derivative](../phase-2857-clock-floor/LAW.md). Reopen 2865-7. A first symmetric weight extrapolated poorly near the left edge. Use moment probes against the actual asymmetric gate, and price only late energy. Probe dimension and split chosen after exploration. A preliminary coefficient check used the wrong Taylor scaling and failed. The final replay bounds uncentered coefficients by 200 and centered arguments by 4.

## LE2866A · CONDITIONAL · Setting
Keep VG2865A including the aligned gate, degree at most three and global pre-gate peak 31. Let a be the two-vector pre-gate polynomial. Write a(t)=Σ v_j(t) A_j for the seven real basis functions 1 and cos, sin at angular frequencies jπ/2, j=1,2,3 centered at 1.75. Each vector coefficient has norm ≤62 by period integration. Use the right probe [1,2.5], L=1.5, s=(t−1)/L, x=s−1/2, so g=1−max(0,Lx+1/4).

## LE2866B · PROVED · Dual norm
For a real scalar probe f with clamped values and first derivatives, put H=f−τf'. Exactly as GS2863C, after testing the actuator and then the backward rows,

    (1+α)|∫f g a| ≤ z [1.007 ||H'+cH||₂ + .46 ||H||₂].

Here z=.000117 and c=6.125. Integration by parts gives ||H'+cH||₂²=c²||f||₂²+(1+c²τ²)||f'||₂²+τ²||f''||₂² and this controls c²||H||₂². With τ≤.002001 the command moment norm is at most .00013 times the probe norm with squared weights 38, 1.001 and .0000041 on derivatives zero through two. All integrals use dt.

## LE2866C · PROVED · Local evaluation
Use f_i=s^i(1−s)², i=2,…,14. Let H₀ be the exact probe norm Gram and M the rounded matrix of ∫f_i g v_j from D. The replay computes U=H₀⁻¹M and Z=(MᵀU)⁻¹ by rational elimination with nonzero pivots. For rounded evaluation column v, choose probe coefficients UZv. Their norm squared in H₀ is vᵀZv and their computed moments MᵀUZv equal v. Thus the extrapolation prices a separately chosen test at each point. It does not assume a hardware implementation of these probes.

## LE2866D · NUMERICAL · Error accounting
The [check](checks/control.py) integrates powers s^i x^k by expanding s=x+1/2, subtracting the affine ramp correction on [−1/6,1/2]. Powers and trigonometric coefficients are rounded separately at 10⁻³⁴. Taylor arguments have modulus <4 on the guard and <8 at evaluation points. The degree 71 and 99 remainder bounds are below 10⁻⁶⁰, with π checked by the Machin test of TG2864B. For each matrix entry at most 72 terms with absolute combination weights summing to four per term, coefficient ≤200 and uncombined moment ≤1.5 give error <2·10⁻²⁹ including π error. Each evaluation coordinate error is below 10⁻³³. Entries of UZ have magnitude below 10¹³. Therefore probe coefficients have magnitude at most 7·10¹³ (the rounded sine and cosine values are within one, or use 8·10¹³ for slack). Summing over 13 probes, seven columns and vector norm 62 costs below 10⁻⁹ including evaluation error, even with the larger bound. The grid values are upper bounds from B–C using upward integer square roots.

## LE2866E · NUMERICAL · From points to delivered energy
On [.2,1] the .01 grid gives a continuum envelope. Twice applying CF2857B bounds |a''| by 31(3π/2)². Linear interpolation has norm error at most that bound times .01²/8 by the scalar interpolation remainder projected on any unit vector. Add .009 to the larger adjacent bound on each cell. The [output](experiments/control.txt) gives integrated command square below 1.988590. The contribution to delivered d on [.22,1] from inputs before .2 is uniformly below 1.000001·.002 by exponential decay at rate ≥499. The remaining convolution has L² gain ≤1.000001. Thus late delivered squared integral J is below 1.994240. No central assumption on the inverse was used.

## LE2866F · NO-GO · Strong capture
Assume operator norm above .99 before loss. For the maximizing output direction of VG2865F use its normalized bright fraction s_b in backward time u=1−t. That lemma requires ∫₀¹s_b du>.31. Yet on the first .78 of backward time its first differential inequality gives s_b≤s₀+J/(2c)=m*<.162992, where s₀=.014²/(1−12.25z²) bounds the initial fraction. Integrating its second inequality there and using s_b≤1 elsewhere gives

    ∫₀¹s_b du ≤ .22 + (J+c s₀)/(c²(1−m*)) < .283548.

This contradiction excludes the entire strong branch. By VG2865D–E every allowed receiver therefore has pre-loss HS norm below .058 and worst squared risk above .0037 even with adaptive classical choices and collective readout of fresh outputs in 100000 attempts. This is a converse for the stated gated star architecture.

## LE2866G · OPEN · Consequence
A design meeting the paid risk on this grid needs degree at least four, or at least 1/T in ordinary internal frequency (about 21.28 GHz at 47 ps). This is separate from the THz command tracking bounds. No sufficiency follows. Next seek a degree-dependent cost inequality from the dual evaluation norm and integrated loss, testing its useful range against the construction instead of identifying a risk frontier with one stencil.
