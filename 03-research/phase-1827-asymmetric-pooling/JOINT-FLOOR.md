# Coupled lowering corrections for arbitrary branch orientations

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AZ](SPECTRAL-DONORS.md) with the joint D,V majorant of [BM1826K](../phase-1826-balanced-compressions/FINAL-MEMO.md). The scalar floor was tried first with independent cost 71/25. It failed the 0.18 endpoint comparison. The coupled price and reported example cuts were chosen after inspection. [Arithmetic](checks/joint_floor.py), [transcript](experiments/joint_floor.txt).

## AP1827BA · PROVED · Coupled price
Use the same disk center, η=4/5 and passive rank budget as AX. Suppose Q≥aI with 0≤a≤1/2 on a given site. Set

    r=a/(1−a),    M=[[68/25,2/5],[2/5,113/75]],
    H=(I+r M⁻¹)⁻¹,    k=(1,2) H (1,2)ᵀ.

In the AX local upper certificate replace 5 by k in both w and f, leaving α unchanged. This works separately for each directional quantum information, with no assumption of a shared optimal decoder.

### Proof
Use the local Hermitian primal variational expression in [BM1826A](../phase-1826-balanced-compressions/BALANCED-BOUND.md) with BM1826K's joint price. Divide energies by h. In the missed eigenbasis the D,V derivative penalty has weights q/(1−q) multiplying the positive form M⁻¹. Keep the C penalty intact. Lower bound only the D,V penalty by replacing those weights by r, then change back to the branch basis by unitarity. At q=1 retain the C equality and relax the D,V equality to this finite penalty.

For an intact input in branch A and derivative along a B orbital, the annihilator kills the input. The D output in A therefore reads one mixed pair coefficient of the estimator column, with a sign. In the corresponding V entry the input is a single in A, so again the annihilator kills it and the output reads a cross-branch single coefficient divided by two. The D row index is the removed A orbital whose complement is the remaining A single. The V input is that removed orbital. As both indices vary, each mixed output on this intact input and each cross single from A occurs once. Include the reversed branches as well. These coordinates have unit base squared cost in units h because singles weigh h/4. Hermitian conjugate single entries are counted in both orientations exactly as in the state norm. Discard the other D,V derivative penalties. The resulting base cost on these paired coordinates is I+r M⁻¹. Signed bases are used throughout.

Now apply the AX C dual rows to this strengthened base norm. For opposite-branch coefficients of squared sum z, the moved part of their local functional has squared Euclidean norm z and the single part 4z by [PD1815B](../phase-1815-pooled-deficit/FINAL-MEMO.md). Inverting the strengthened base gives squared cost at most

    (H₁₁+4H₂₂+4|H₁₂|)z = kz,

by Cauchy–Schwarz on the two lists. Indeed H=I−r(M+rI)⁻¹ has nonnegative off-diagonal. Allowing independent complex coordinates here only enlarges the dual cost. The intact Hermitian swap term is disjoint and unchanged. Equivalently, completing the remaining C penalty squares costs α times the squared exterior lift length for the chosen rows, exactly as in AX. The source score is supported entirely on intact swaps and hence has unchanged base cost. Thus all steps of AX apply with opposite-branch cost k, including null constraints. This argument uses the correlation of the two lowering tests, without identifying them with the two parameter axes.

## AP1827BB · PROVED · Extended spectral window
Assume all local spectra lie in [a,1−a]. Define

    s=a(1−a),    u=[α+2(k−α)s]/[2(αk+(k−α)²s)],
    G(a)=(1−ku)/(1−(k−2)u).

Then J≤G(a). Indeed k decreases from 5 to a value above 2 by positive definiteness and the exact endpoint calculation. Thus w(x)=x/[α+(k−α)x] is concave, f(z)=z/(1−kz) is convex, and the final fractional upper function is decreasing and concave. The two Jensen steps and chord argument of AZ apply with u the endpoint average. The reverse-pair argument of AY still applies since f' is strictly increasing. The same two-copy dilation as AZ attains the scalar comparison, not necessarily the physical information.

G decreases strictly. At fixed k the chord mean increases strictly as a increases toward 1/2 by strict concavity of w. At fixed endpoints reducing k cannot increase the optimized majorant since it reduces the row cost at every fixed trial and the dilation attains the formula. Hence there is a unique crossing of 5/9 between 17/100 and 18/100 by continuity and the exact signs in the replay. In particular the entire [0.18,0.82] window has

    J ≤ 1189456885591/2146740796241 < 5/9.

## AP1827BC · NO-GO · Floor alone
At 17/100 the two-copy dilation gives G>5/9. Even at 18/100 replacing M by (71/25)I gives a failing comparison. These statements concern the scalar relaxation only. The example is balanced and already excluded physically by BM1826L. To reach zero eigenvalues one must retain more information than the smallest derivative weight, for example the orientation of the derivative kernel relative to the mixed outputs.
