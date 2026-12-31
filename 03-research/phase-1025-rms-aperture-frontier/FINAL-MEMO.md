# CLOSED · Sharp RMS price of the soft phase gain

## Record check

[1024](../phase-1024-complex-aperture-information/FINAL-MEMO.md) route 1024-1 reopens with a derivative cap. Use the [interval transform](../../04-papers/02-optimal-capture-modes/main.tex) Appendix A with spectral orientation chosen so A increases. [Design](DESIGN.md), [search](bibliography/), [checks](checks/rms.py), [receipt](experiments/rms.txt). The Gaussian normalization component and scale choices below were developed during analysis. Priority OPEN.

## RAF1 · PROVED · Model and converse

Use CAI1 with unit g in H¹₀(−1/2,1/2), ||g'||₂≤D. By zero extension and Plancherel, D/T is the cap on RMS angular frequency about the Fermi level, including carrier cost. D≥π by the Dirichlet sine expansion. No hard spectral support is assumed. Let C=I−A, B=nI+(m−n)C and write

    F(D,n)=sup |⟨1,g⟩|²/⟨g,Bg⟩,    M=min(log(1/n),πD/2).

The exact signal quotient H_D with v replacing 1 satisfies |√H_D/b−√F|≤1/(8L√n) by CAI1. Optimizers exist by strong L² compactness (sine tail norm ≤D/(πk) after k terms), weak lower semicontinuity and B≥nI.

Change variables t=tanh(x/2)/2, j=dt/dx=1/(2+2cosh x), h=√j g(t). Then ||h'||≤D/4+1/2 since h'=√j(jg'+j'g/(2j)). Fourier variable s has probability density |ĥ|². C multiplies by 1/(1+exp(2πs)), so Jensen and Cauchy–Schwarz give

    ⟨g,Cg⟩ ≥ E exp(−2π|s|)/2 ≥ exp(−πD/2−π)/2.

Thus fixed D has a finite limiting F(D,0) by uniform denominator convergence. It is positive by the first Dirichlet mode. For D and L both diverging take δ=exp(−πD/2)/D. Adding δI to B changes every admissible denominator by relative O(1/D). Weighted Cauchy–Schwarz and uniform spectral measure of 1 now give

    F ≤ (1+O(1/D)) log((m+δ)/(n+δ))/(m−n) ≤ (1+o(1)) M.

The last inequality uses min(log(1/n),πD/2+log D) and m+δ≤1+δ. No relation between the two diverging parameters is imposed.

## RAF2 · PROVED · Matching construction

Let R=M−M^(9/10), z=exp(−R), ε=R^(−1/4). First work on the centered interval of length a=1−2ε. Its positive-frequency compression C_a is dilation equivalent to C because frequency sign is scale invariant. Normalize (C_a+zI)⁻¹ applied to the unit constant on this shorter interval to obtain u. Uniform spectral integration gives squared pre-normalization norm 1/(z(1+z)) and

    ∫u = √(a z(1+z)) log((1+z)/z),
    ⟨u,C_a u⟩ ≤ z(1+z) log((1+z)/z).

Extend by zero and convolve with the probability box of width ε to get q. Its integral is unchanged, norm ≤1 and derivative norm ≤2/ε by subtracting two translates. It has interior support. Its C energy cannot increase because the full-line positive-frequency multiplier commutes with convolution and the box Fourier multiplier has modulus ≤1.

Normalization alone could magnify that derivative. Supply the norm by an additional unit waveform p in the same aperture and the same mode. In x coordinates take its transformed amplitude to be the square root of a centered normal density of variance u₀=R^(−1/2), multiplied by exp(iSx), where 2πS=R+R^(4/5). Its Fourier density is Gaussian of variance 1/(4u₀) centered at S by direct Gaussian transformation. Hence

    ⟨p,Cp⟩ ≤ exp(−2πS+π²/(2u₀)) = o(z R^(−k))

for every fixed k. The Gaussian decay beats the coordinate Jacobian at both ends, giving zero traces. To check the derivative, put W=1/j. The norm squared is

    E W(X)² [ S² + (−X/(2u₀)−j'(X)/(2j(X)))² ],

with X normal of variance u₀ and the expectation over the entire product. From E exp(tX)=exp(t²u₀/2) and its second derivative, E W²=16+O(u₀), E X²W²=O(u₀). Thus ||p'||≤4S(1+O(u₀))+O(1/√u₀).

Take G=p+ε exp(iβ)q with β chosen so the two ordinary integrals add in modulus. Its norm lies between 1−ε and 1+ε. Its normalized derivative is at most

    (4S(1+O(R^(−1/2)))+O(R^(1/4))+2)/(1−ε)
    = (2/π)(R+O(R^(4/5))) ≤ D

eventually by the reserved M^(9/10) margin. Since n≤exp(−M), the n term in the B form is negligible compared with ε²zR. The triangle inequality for the C seminorm bounds the denominator on G by (1+o(1)) ε²zR, while its squared integral is at least (1−o(1)) ε²zR². Normalization cancels in the quotient. Consequently F∼M. Both components enter a single normalized linear capture, without a second measured port. The argument would fail if an unpriced carrier shift were removed from the RMS norm.

## RAF3 · PROVED · Information and paid risk

Monotonicity of the CAI1 rational quotient, nH_D=o(1) and the uniform signal approximation imply, as D,L diverge,

    J_D ∼ (2/π) e L min(log L,πD/2).

At fixed D replace the minimum by F(D,0). Thus the ratio to full local information tends to one exactly when liminf D/log L ≥ 2/π as L diverges (bounded subsequences have vanishing ratio by RAF1). A fixed budget removes the diverging relative advantage over real capture. For D≥π a real first sine mode still achieves order eL by its nonzero integral.

For independent signals and common-offset pilots with one preselected admissible mode per copy, collective processing of retained modes cannot improve the leading balanced risk 4/(N J_D) when N J_D diverges. Apply the product score argument of CSP3 with J_D and the rare-outcome construction of CAI3 to the optimizing mode. Immediate adaptive counts also obey the conditional score bound. The threshold concerns this family and this single-mode resource. Unlimited simultaneous filters with per-mode caps are not covered. No fixed-shot advantage, thermal, switching or hardware claim follows. Next test detector inefficiency, since a small vacancy floor may erase the benefit of the almost filled normalization component.
