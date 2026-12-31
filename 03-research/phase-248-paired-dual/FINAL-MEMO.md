# CLOSED · A uniform plateau for freely oriented estimate pairs

## Record check

[247-1](../phase-247-fourier-readout/FINAL-MEMO.md) reopens with both pairs free and arbitrary qutrit encoding. Use [DPH1–2](../phase-245-dephasing-price/FINAL-MEMO.md) for the storage cut and [EPL1](../phase-246-effective-plateau/FINAL-MEMO.md) for the replacement idea. [Search](bibliography/). Priority OPEN.

## PDI1 · PROVED · A two-endpoint price for the same omitted effect

Keep the ideal b=1/2 qutrit trial and restricted decoder. The pre-pilot pass score of any fixed strategy is (1−v)D+vI for complete dephasing and intact memory scores D,I. Use C=3√3/8 and Q=1/√2. The signal encoder is any channel, the four-effect memory POVM arbitrary and its labels any two antipodal pairs. No record or retained ancilla crosses the cut.

We use the following extension of EPL1. If all estimate vectors lie in a translate of the image of the unit disk under a real two by two matrix L, the pre-pilot payoff is at most ‖L‖_F/2. Translation contributes zero by the traceless signal harmonic. In the EPL1 basis the payoff for vector Lu has only middle-to-outer entries Lu/4 and their adjoints. A common majorant has middle entry h>0 and outer block LLᵀ/(16h), by the Schur complement since uuᵀ≤1 as an operator. Minimize its trace over h. This works even for singular L and for estimates pulled back through any channel.

Let S be the sum of diagonal row maxima before measurement at zero visibility. We have D≤S≤C. If S≤5/8, use I≤Q directly. Otherwise three distinct labels win by the binary bound. Write their vectors as ±a,b and the omitted one as −b. Let z be the operator norm of the effect for −b, between zero and one.

**Dephased endpoint.** For t=2/5 or 1/2 put

    R_t = √(1+(1−t+t²)²)/2.

Replacing any one winning estimate by its mixture with weight t on the omitted label gives payoff at most R_t. For winner b the new label (1−2t)b is in the convex hull of ±a,b. More precisely the modified payoff is a mixture of weight 1−2t of the original and weight 2t of a binary rule (replace b by zero). Its bound (1−2t)C+t is below R_t for both choices. For either paired winner the two unchanged vectors are the negatives of the two being mixed. In rotated coordinates the remaining points are (±s,c) and the mixture (±(1−2t)s,−c), with s²+c²=1. Subtract (0,t(1−t)c). All three lie in the image of the disk under diag(s,c) times √(1+(1−t+t²)²), by squaring the two coordinates before scaling. Apply the majorant.

Thus each row gap to −b is at least (S−R_t)/t when positive. The sum of omitted diagonal probabilities is the effect trace, at least z. Hence

    C−D ≥ (C−R_t) min(1,z/t).

Indeed for S≤R_t this follows immediately, and otherwise maximize S−(S−R_t)z/t on [R_t,C].

**Intact endpoint.** For 0<β≤1 shorten only the omitted estimate to −β b. The four estimates now lie in the ellipse centered at (1−β)b/2 with columns

    (1+β)a/(2√β),  (1+β)b/2.

The two b labels are endpoints and the squared disk coordinates for ±a sum to [4β+(1−β)²]/(1+β)²=1. The omitted effect pulled back to the input lies between zero and z times identity by unitality of the adjoint. Its directional payoff is at most z/4 by the positive trace of the signal quadrature. Therefore

    I ≤ (1+β)^(3/2)/(4√β) + (1−β)z/4.

This uses the same effect as the diagonal bound. At β=1/2 the bound is C+z/8. At β=1 it is Q.

## PDI2 · PROVED · A global interval for the transition

Define v_L=(C−5/8)/(Q−5/8). Then

    0.2986239 < v_L < v_c ≤ (√57−3)/8 < 0.5687293045.

For v=v_L and S≤5/8 or z≥1/2 (using t=1/2 in the latter case), D≤5/8 and I≤Q suffice. For z≤2/5 use t=2/5 and β=1/2. The inequality (1−v)(C−R_t)/t > v/8 makes the combined score at most C, strictly below for z>0. For 2/5≤z≤1/2 use t=1/2 and β=3/4. The required inequality

    (1−v)2z(C−5/8) > v[(7/4)^(3/2)/(4√(3/4))+z/16−C]

is affine in z and holds at both endpoints. The [rational check](checks/dual.py) verifies all strict comparisons. This proves the plateau through v_L.

For strict separation, the first case cannot attain C at v_L: equality would require I=Q and D=5/8 simultaneously, whereas DPH2 gives D≤2/(3√2) at I=Q. The compact set of strategies with D≤5/8 thus stays strictly below C in a neighborhood. Both other strict coefficient tests persist by continuity, including the non-strict comparison at z=0. This gives v_c>v_L without assigning a numerical size to the extra margin. The upper endpoint uses FRO1.

## OPEN

No choice of encoder or paired angles can win below the lower bound. The gap to the fixed-square witness remains. Price the joint feasible region of D and I near the intact optimum or construct an earlier crossing. Priority and physical calibration remain open.
