# CLOSED · A passive gain for the unequal receiver

## Record check

[278-1](../phase-278-strong-exchange/FINAL-MEMO.md) reopens with unequal contrasts. Use [UPR1](../phase-272-unequal-risk/FINAL-MEMO.md), [SPR1](../phase-276-separable-readout/FINAL-MEMO.md) and [ERP2](../phase-269-reference-probe/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN. Metric and probe constants were selected after exploration. The same metric is applied to both competitors.

## UEX1 · PROVED · Three directional bounds in one metric

Use the single-pass local Fisher matrix F on the Euclidean zero-sum phase plane at zero. Relabel physical indices as (1,0,2) by SXG2, so the contrasts in new order 01,12,02 are a,b,c respectively. Define L by mapping e₀−e₂ to (D,0) and e₀−e₁ to (x,y). Thus e₂−e₁ maps to (x−D,y). Write B=L F Lᵀ. All separable strategies of SPR1 satisfy tr B≤1 for the choices below.

Here is a sufficient test. Form the three edge images multiplied by their contrasts. Require lengths at most one. For each unit vector take their squared projections in sorted order i≤k≤h. Require

    (1−i)(1−k) ≥ i k h.

Indeed repeat UPR1 with derivative along Lᵀ times the unit vector, without any additional scaling. For the normalized qubit effect the squared derivative entries are the projected squares times the corresponding squared Bloch components. In the determinant proof keep the two slack terms belonging to i,k, dropping the third. Their arithmetic-geometric bound dominates the cubic determinant because the third Bloch component has modulus at most one. The linear determinant term cancels by the cyclic sum of phase differences as before. Thus l²+||L∇l||²≤1. SPR1's product-effect summation gives the claim even with a reference.

## UEX2 · PROVED · Four-port separation

Use SXG1 with g=cos(2α)=.47 and t=.6. Put N=2+t, r=1+cg+t/2, z=√t sin(α)(a−b), T=cD sin(2α). Multiplying probabilities and transformed gradients by N, the second pair gives 1−cg and (T,0). The cross groups give

    (r+σz)/2,    [−(T,0)+σ√t cos(α)(a(x,y)+b(x−D,y))]/2.

These follow by weighting the three interference terms in SXG1 separately. Probabilities are positive since r>|z| here. Apply weighted Cauchy across signs to the horizontal gradients and separately to the vertical gradients with their signs reversed. This yields

    tr B ≥ [T²/(1−cg)+(T²+t(1+g)(a+b)² y²/2)/r]/N.

The [check](checks/metric.py) certifies the following settings using [rational bounds](experiments/metric.txt).

* On the entire physical UPR1 box use D=1/.945, x=.39, y=1.18. The lower bound exceeds 1.00435.
* At CAT2 use D=1/.939890, x=.3916, y=1.1899. It exceeds 1.03153.
* At CAT2 one may instead saturate all edge lengths by D=1/c, x=(D²+a⁻²−b⁻²)/(2D), y=√(a⁻²−x²). The lower bound exceeds 1.03.

The projection test covers all directions up to sign by normalizing (1,s) and (s,1) for −1≤s≤1. On each closed hundredth interval the squared numerator is bounded at endpoints and the denominator from below by its minimum. For uncertain components take all rectangle corners by separate convexity. Cap at one by the length test. Sorting preserves componentwise upper bounds. This is a covering proof. The conjugate setting of SXG2 again removes real contrast cross information.

## UEX3 · PROVED · Improvement in the original phase coordinates

Fix the true CAT2 point for local design and the saturated metric. Write S=L Lᵀ. For positive definite F the Euclidean inverse-information trace is tr(S B⁻¹). By matrix Cauchy it is at least (tr √S)²/tr B. Among separable strategies equality at trace one requires B₀=√S/tr √S. We show this is attainable in the interior of the triangle of three edge designs.

In the orthonormal basis along the SXG1 vectors d,f the columns of L are (D,0)/√2 and (2x−D,2y)/√6. Thus

    S₁₁=D²/2+(2x−D)²/6,  S₁₂=(2x−D)y/3,  S₂₂=2y²/3,
    B₀=(S+√det(S) I)/(tr S+2√det(S)).

The optimal single-edge probes give the three unit edge outer products by the CPH1 zero-crossing calculation. For u=(B₀)₁₂ and v=(B₀)₂₂, assign the two sloping edges probabilities

    v λ/(ay)²,   v(1−λ)/(by)²,    λ=(yu/v+D−x)/D.

Give the remainder to the horizontal edge. These match the off-diagonal and lower diagonal by substitution, hence the trace fixes the last entry. Indeed −x<yu/v<0 and D>2x by the registered enclosures, so 0<λ<1. Also v lies between 1/2 and S₂₂/tr S and both are below (by)². All three probabilities are strictly positive. The edges are affinely independent by their distinct slopes and the horizontal vertex.

Let B₁ be the four-port information in this metric and δ=tr B₁−1>0. For sufficiently small positive p the trace-one matrix

    [(1+pδ)B₀−p B₁]/(1−p)

is still in that triangle by interiority. Use its edge mixture with probability 1−p and the exchange setting with probability p, recording the choice. This passive readout design has Fisher matrix (1+pδ) times the optimal separable matrix even in the original coordinates. Its inverse trace is strictly smaller. No three-percent inverse-risk gain follows from the weighted trace alone.

## OPEN

Quantify the improvement for an implementable fixed mixture under finite calibration and drift. This result assumes entangled preparation for the exchange shots and local design. It does not establish a finite-sample risk advantage of passive readout.
