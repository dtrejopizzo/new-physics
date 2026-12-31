# CLOSED · One classical record for two unknown phases

## Record check

[Design](DESIGN.md), [search](bibliography/), [check](checks/joint.py), [receipt](experiments/joint.txt). Reopen [1060](../phase-1060-shared-one-grant/FINAL-MEMO.md) routes 1 and 2. Keep its physical input, memory convention, access classes and transmission, but set the two arm phases to u+v and u−v. Neither u nor v is disclosed. The origin and prior scales are known. Use radians and squared error on the specified local chart. Priority OPEN.

## JCP1061A · PROVED · A simultaneous refinement

Use the projected pair at the origin, 0<d<1. Let B be the one-grant stop projection of SOG1060B, K=I−B. Its two tangent cancellations imply B L_i P=0 for each individual arm score i=+,− by taking half sums and differences. With the original arm labels the local score sends an occupied c_i to i times √3/2 times the empty b_i (the first i here is the imaginary unit). Other occupied orbitals f are spectators.

Take the real orthonormal support basis x of occupations of c₊,c₋,f₊,f₋ with a fixed wedge order. Put I_x equal to the set of occupied c labels. The vectors Kx are mutually orthogonal with

    a_x² = ‖Kx‖² = 1−(9/16) 1_{|I_x|=2}.

Indeed the compression of B is (9/16)n(c_S)n(c_D) on support by SOG1060B, and double occupation is invariant under changing label basis. For i in I_x define e_xi=L_i x / g, g=√3/2. Each vector replaces one c by its b with the fermionic ordering sign and imaginary phase. They form an orthonormal family across all (x,i): the unique b label determines the replaced orbital and hence the original input. They are orthogonal to every Kx since they are orthogonal to support and annihilated by B. Set e_x0=Kx/a_x.

On continuation use the four effects per x given by outer products of

    w_xε = (e_x0 + Σ_{i in I_x} ε_i e_xi)/2,     ε₊,ε₋ in {−1,1}.

The sign sums cancel all cross terms. These effects sum to the projector onto the stated span. Add the complementary effect in the continuation space and give it and stops zero score. All effects preserve charge. For each recorded (x,ε) assign the two arm scores l_i=g ε_i 1_{i in I_x}/a_x. Indeed

    ⟨w_xε, K L_i y⟩ = l_i ⟨w_xε, K y⟩

for every support basis vector y. The complement kills both sides and B kills each tangent. Thus the very same final record satisfies the two score equalities, including null outcomes, and therefore every real linear combination. No joint spectral measurement of separately chosen score extensions is assumed.

Report U=l₊+l₋ and V=l₊−l₋. At zero the conditional weight of each sign pair given x is a_x²/4. Averaging the sign products gives arm Fisher matrix (3d/4) I₂ and hence the full matrix (3d/2) I₂ for (u,v). The [integer and rational check](checks/joint.py) verifies the sign sums and matrix for d=4/5. SOG1060A bounds any such tree since it must in particular attain the common marginal score. Thus probability 9d²/16 of closing after one grant remains sharp with classical retention. This construction removes the need for quantum memory after readout, while requiring coherent control within each pair. A calibrated classical estimate from the record does not assign simultaneous sharp values to canonical observables.

## JCP1061B · PROVED · Two-dimensional thermal comparison

Take d=4/5, n=50000 pairs, cap 85000 and independent centered normal coordinates u,v of scale h=0.005 truncated separately to ±0.1. Process pairs sequentially, reserving one grant per remaining pair. If the 35001st second-grant request occurs, abort and report (0,0). Otherwise keep only classical sums. This ordering does not need cross-pair quantum storage when pairs arrive consecutively. The ideal filter and within-pair memory are assumed, without a control cost bound.

Write r²=u²+v². In the direction (u,v) the generator has spectral diameter |u+v|+|u−v|≤2r. The real stop projector has an even probability under simultaneous sign reversal. Two commutators give stop probability at least 0.36−2r²≥0.32. At fixed parameters the projected pairs are independent, giving overflow probability at most exp(−40) by the bounded tail calculation of APC1053C. This uses the uncapped joint law before thermal transfer.

For either coordinate t=u or v let A be the corresponding uncapped score sum. The absolute local score is at most 2g/√(7/16)<3. Sign reversal conjugates each outcome effect to the one with both signs reversed, since the tangent vectors are imaginary and the center vectors real. The local first moment operator is imaginary and has norm at most 3, the second real with norm at most 9. The matrix result gives zero cross derivative and diagonal derivative 6/5. Taylor expansion along the ray by three and two commutators respectively yields

    |E[A|u,v]−Jt| ≤ L r³,    Var(A|u,v) ≤ J+W r²,
    J=60000,    L=24n/6,    W=18n.

Here and below variance uses the full POVM second moment. With s=h² the product prior has E r²≤2s, E r⁴≤8s² and E r⁶≤48s³ by expansion and the truncated normal bounds of [1052](../phase-1052-mixed-bank-frontier/FINAL-MEMO.md). Thus

    E[tA] ≥ Js(1−40·10^−80)−8Ls²,
    E[A²] ≤ J+2Ws+J²s+16JLs²+48L²s³.

Use both sums divided by J+1/s and clip separately to the prior interval. The check integrates the resulting quadratic bounds, adding 1600s times the overflow probability and 1600s·10^−30 for transfer by RCF1051D, separately per coordinate. The two-coordinate stream obeys the same trace bound since the parameter rotations follow the common input preparation.

For each fresh comparator even disclose the other coordinate before measurement. Its fixed rotation can be undone on every granted plane since the rotated memory is always accessible, leaving the respective one-direction ceiling of SOG1060C. These ceilings hold conditionally at every disclosed value. Independence preserves the remaining prior, so the integrated scalar lower bounds of MBF1052B apply and survive thermal transfer. The receipt prints the matrix followed by cross coefficient and outward risk bounds in trillionths.

| Coordinate | Same classical record, MSE below | Fresh with other coordinate disclosed, MSE above |
|---|---:|---:|
| u | 0.000010036504 | 0.000010494752 |
| v | 0.000010036504 | 0.000010263929 |

These are simultaneous Bayes guarantees in rad² for the same capped protocol. Exact matrix equality is at the projected origin before capping. The thermal claim is finite risk only. The argument covers neither arbitrary unknown calibration drift nor full orbital tomography. The next dependency is whether available electronic controls can realize the joint sign POVM, or whether it demands interactions outside passive mode mixing and occupation counting.
