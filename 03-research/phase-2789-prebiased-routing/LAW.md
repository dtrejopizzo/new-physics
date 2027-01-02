> **Correction 2027-01-01** · [Physical derivative audit](../phase-2791-priced-response/LAW.md). RETRACTED original control certificates in 2789F. Historical text below. Use the revised assumptions in PC2791B–C.

# Constant input and the cost of internal routing
## Record check
[Screen](bibliography/), [action](../phase-2788-capture-action/LAW.md), [exterior](../phase-2787-weak-tails/LAW.md), [warp](../phase-2782-pole-tails/LAW.md). Reopen 2788-7. The test strip, relaxed mixing bound and completion formula were selected during analysis.

## PR2789A · CONDITIONAL · Interface
Keep CA2788A's aggregate slew but remove B(0)=0. Start a fresh empty finite passive bank before the window, with arbitrarily long finite prehistory on the same line. Charge the entire retained field response outside [0,1], before and after together, by Hilbert–Schmidt norm l=.0000065 for either receiver. This preserves all correlations across the cuts. Keep the line connected through at least 1+.0001 with no discontinuous shutter or retained output removed before then. Use normalized time and ||B'||≤D=.191 through that strip. Bound the component of HB perpendicular to B by h||B||, with H Hermitian in ℏ/T units. This constrains only mixing relative to the instantaneous port, not common energy or the full Hamiltonian on dark slots. The 9.2 GHz proxy here caps this entire mixing norm divided by 2πT, not each matrix element.

## PR2789B · PROVED · Backward response
Let V(t) propagate the bank to the retained slots. It is a contraction and V'=V(BB*/2+iH). Write z=VB for the retained kernel, b=||B|| and HB=ωB+u by orthogonal projection with real ω, zero when B=0. Then

    z'=(b²/2+iω)z+V(B'+iu).

Assume integrable finite matrix controls and absolutely continuous B. Solving backwards from s≥t gives
||z(t)||≤||z(s)||+D(s−t)+h√(s−t).
Indeed the mixing term is bounded by h times the integral of b(v) exp(−∫ₜᵛ b²/2). The squared integrand integrates to 1−exp(−∫ₜˢ b²)≤1. Cauchy–Schwarz gives the claim even at zeros. This removes any dependence on the initial coupling magnitude.

## PR2789C · PROVED · Exterior anchor
For q=.01 there is s in [1,1+q²] with ||z(s)||≤l/q by integration. Apply B to time one and again into the aperture. By the L² triangle inequality the interior row operator R satisfies

    ||R||_HS ≤ a = l/q + Dq² + hq + D/√3 + h/√2.

No assumption of a blank bank at time zero was made. On the full line both endpoint covariances include the prehistory. As in CA2788C, compress their interior difference of norm ≤.112 and use norm ≤1 on cross and exterior blocks. The resulting state trace distance is ≤.112a²+2al+l². The calculation allows arbitrary later passive readout, including discarded ports, with no use of the discarded record.

## PR2789D · NO-GO · Mixing price
CA2788D–E and the [rational replay](checks/control.py) give [risk](experiments/control.txt) above .005292 at h=.126, covering the 9.2 GHz proxy for T≤2.172 ps. Even h=.39 gives risk above .002047. Therefore attaining .002035 requires peak perpendicular mixing divided by 2πT above 28.5 GHz under these assumptions. This is necessary only. It does not constrain arbitrary direct scattering measurements, feedthrough, simultaneous independent lines or a separate fast cutoff at time one.

## PR2789E · PROVED · Constant-port realization
Remove only the mixing cap. Choose one bright and two dark slots, constant B=b e₁ with b=3.5 on [0,1]. Let C be PT2782B's warped two-slot column with zero endpoint values and derivatives, norm ≤√12. Write W'=WCC*/2, W(1)=I. Define

    v=C/b,  Y=[v, (I−vv*)^(1/2)],  Z=Y'+(CC*Y−CB*)/2,
    iH=Y*Z−Z*Y−Y*(ZY*)Y.

Here YY*=I, YB=C and ZY*=Y'Y* is skew-Hermitian. Thus iH is skew-Hermitian and Y iH=Z. Substitution gives V=WY satisfying B's terminal equation with V(1)=[0,I]. The retained kernel is exactly WC. At zero V(0) also annihilates the bright direction, so the bright slot may already be correlated with the future input. Before and after the pulse take H=0 and ramp the same bright port up and down over at least 40 ps each, without changing direction. The dark rows have exactly zero exterior response. No access to the bright slot at readout is used.

## PR2789F · PROVED · Matched counterexample
The square root has minimum eigenvalue ≥1/7. Its derivative solves a Sylvester equation with right side −(vv*)'. Integrating the right side between two decaying exponentials of the square root bounds the derivative by 7||v'||. Hence ||Y'||≤144 since ||v'||<18. Consequently ||Z||≤144+6+3.5²/2<157 and ||H||≤471. The controls vanish at the joins for H and are piecewise Lipschitz by PT2782C and the strict square-root gap. This generous upper bound is not a device specification.

The exact warped response costs ≤2.13·.00017<.0007 by TB2781B. Differential error and exterior leakage vanish. WT2787's conservative receiver risk below .002009006 therefore applies with its trial allocation and ideal blank dark slots. Its signal-plane comparator can also spend l on either side together: WT2787B uses only orthogonality of interior and exterior input spaces. Its floor remains above .002028031 for that class. This breaks a slew-only exclusion with prebias, not the joint bound in D. Exact controls, fresh banks and source generation are assumed. No detector calibration robustness for this realization is inferred.

## PR2789G · OPEN · Next dependency
The necessary and sufficient mixing budgets are far apart. Test a rotation-invariant bound on the combined derivative B'+iHB against a directly synthesized response, including the cost of changing the bright direction. The proxy does not settle larger exterior budgets or actual circuit feasibility.
