# CLOSED · Strong disk source with no one-body phase

## Record check

Reopen [1159-2](../phase-1159-disk-shot-ceiling/FINAL-MEMO.md). Use [1156](../phase-1156-passive-branch-calibration/FINAL-MEMO.md) exchange and [1153](../phase-1153-calibrated-disk-aperture/FINAL-MEMO.md) aperture. Change the preparation and capture efficiency for both receivers. [Checks](checks/) and [screen](bibliography/).

## TDS1160A · PROVED · Source and invariance

Take D=256 and M=D²−1. Alice has one head h and M tail modes. Bob has D modes. Use orthogonal positive-band orbitals and identify the one-electron-per-bank space with the ordered wedge. Write H y=h⊗y and V y=Σ_j |j⟩⊗U_j y/√M using all **nonidentity** shift-clock Weyl matrices. Both are isometries with orthogonal ranges. Set a=3/4, b=1/4, t=√(ab) and

    ρ_x = (a HH* + b VV* + t x VH* + t conjugate(x) HV*)/D,   |x|≤1.

The repeated two-dimensional block is positive exactly by the determinant condition. This t maximizes coupling at fixed blocks for the entire disk. On the circle the source is the uniform mixture of vectors √a H y + x√b V y over basis y. Interior points mix opposite phases. This specifies states, not a laboratory synthesis.

Every U_j has zero trace and Tr U_i* U_j=D δ_ij by cyclic shifts and geometric summation. Hence Alice has marginal a|h⟩⟨h|+b I_tail/M and Bob I/D. Interbank one-body entries vanish by fixed numbers. The complete one-body density, including a common independent sea, is constant. This says nothing about joint occupation statistics of several modes. Access to one bank alone on every independent shot gives minimax squared disk error one by averaging antipodes.

## TDS1160B · PROVED · Plane converse

First take vacuum residuals, equal transmission p=1/2. Allow a preselected arbitrary Alice plane of rank ≤2 per shot with all Bob modes. Trace the remaining Alice modes before readout. Allow arbitrary measurements, ancillas, and inter-shot classical adaptation of the plane and measurement. No coherent operation coupling discarded modes to Bob or a memory before compression. This is a comparator restriction. It is not the full fixed passive class of [1104](../phase-1104-occupied-aperture-bound/FINAL-MEMO.md).

On the circle the surviving two-electron block has subnormalized vector factors p(P⊗I)(√a H y+x√b V y)/√D for projection P. When P mixes head and tail, tracing the discarded Alice modes can leave phase dependence in the Bob-only block. Include this contribution by enlarging the receiver.

Grant transmission flags. Patterns where at least one bank fails transmission before compression have constant states by A. For joint transmission grant the following enlarged observation. Thus the more informative experiment may simply keep the whole Alice span S=span(P,h) coherently and discard its complement. It simulates the requested plane by tracing S minus P, and the complement has no phase. S contains at most two orthogonal tail directions.

For each retained factor ψ_y=p(S⊗I)(√a H y+x√b V y)/√D (S also denotes projection), the derivative of an effect probability is twice the real part of ⟨ψ_y,Eψ'_y⟩. Cauchy–Schwarz over y and outcomes gives Fisher cost ≤4Σ_y||ψ'_y||²≤8p²b/M using A. Adaptive classical scores add in second moment by conditional mean zero. Thus [1159A](../phase-1159-disk-shot-ceiling/FINAL-MEMO.md) gives risk ≥1/(1+8Np²b/M)>0.567 at N=100000. This bound covers randomized planes including signal-informed choices from previous trials.

## TDS1160C · PROVED · Counted adaptive reconstruction

Use one filled auxiliary, ideal storage and passive exchange. For each sign, j and Bob eigenvalue λ the retained block in 1156A now has prefactor p²/(4DM) and diagonal a,b with lower entry txλ by the same two branch amplitudes. Thus success probability is P₀=p²/2=1/8 independent of x. Require trusted success flags, zero scores on failure and bounded terminal scores in [−1,1]. Let G map the real and imaginary components of twice the normalized lower entry after removing λ to the two mean score changes conditional on success, averaged over uniform branches. Assume stationary linear quantum readout with ||G−I||≤1/5 in operator norm, allowing branch-dependent errors. Ideal quadrature measurements give G=I.

On signal shots choose a fair sign multiplying w and multiply the score by that sign. Mean vector is P₀ 2t Gx. For pilots dephase w then mix as in 1156A with a fair sign and ξ=1,i. Multiply score by the sign. The two mean columns are P₀(a−b)G. No separate offset runs are needed. Allocate n=16666 shots to each of six scalar means, ignoring four shots. Divide by respective factors to estimate Gx and G. Each raw signed score has second moment ≤P₀. Hence total squared mean errors in vector and matrix are bounded respectively by

    2/[n P₀ (2t)²],    4/[n P₀ (a−b)²].

Project the matrix estimate in Frobenius distance onto the closed convex operator ball about I of radius 1/5. This cannot increase distance to G by the projection variational inequality (differentiate along the segment to G). Invert the result on the vector estimate and project onto the disk. Inverse norm ≤5/4. Thus worst risk is at most

    2(5/4)² [2/(4ab)+4/(a−b)²]/(n P₀) < 0.029.

## TDS1160D · PROVED · Transfer and limits

Use [1108B](../phase-1108-shared-collector-separation/FINAL-MEMO.md) with K=1+M+D=65792, k=8K, C=96K, TW/(2πℏ)=64K. Its positive mass ≥1/2 allows the filler construction at p=1/2. The residual nonvacuum probability is ≤2K 4^(−8K)<10^(−10) by the negative mass bound. The sharp sea is gauge invariant so the vacuum is a mixture component. Over N shots the probability of any contamination is ≤10^(−5). Disk loss ≤4 changes either risk by ≤0.00004 for any fixed protocol. Therefore the calibrated upper remains below 0.029 and the plane lower above 0.567.

This is a large **normalized squared-error** separation within specified receiver classes. The mode count and aperture product are very large. No slew, delay, synthesis or thermal feasibility is established. The comparator cannot use the full Alice array. This is not a gate IV verdict, a Fisher ratio against all controls or a nonclassicality certificate.

## Next decision · OPEN

Reduce the mode count by tightening the plane bound or redesigning the tail, and confront all fixed global passive arrays with the same auxiliary. Price storage and source preparation before any macroscopic hardware claim.
