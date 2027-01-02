# Finite thermal carrier with internal blank subtraction
## Record check
[Screen](bibliography/), [stationary comparison](../phase-2720-stationary-replicas/LAW.md), [accepted addition](../phase-2634-packet-windows/LAW.md). Reopen 2720-1 and 2720-4. Replace white spectator factorization by positivity on the input and price pointer back action.

## TC2721A · CONDITIONAL · Resources
Use a chiral quasifree line in units ℏ=k_B=1, nominal multiplier F(ν)=1/(1+exp((ν−μ)/T)) with finite μ and 0<T<∞. L=1−F is known on a positive incident band B. Allow unknown stationary off-band occupation changes preserving positivity. Charge N independent accepted additions, no external pilots. Local trace cost is N times summed variances at zero signal and nominal bath, locally unbiased also against bath drift. Compare arbitrary separate measurements with feedback to collective storage of four modes per copy in any fixed bounded open interval. No hardware bandwidth cap.

## TC2721B · PROVED · Finite construction
Take two orthonormal smooth time bumps in a subinterval and a disjoint translated pair inside the aperture. Modulate all at carrier Ω. Write P for the four-column isometry in frequency space, J for inclusion of the first two coordinates. Set ε=1/100. Choose R finite so the sum of the four unmodulated spectral tail masses outside [−R,R] is ≤ε²/100 (sufficient: sum of squared time derivative norms divided by R² at most that threshold by Plancherel). Take Ω>R with Ω−R≥μ+T log(100/ε²), B=[Ω−R,Ω+R]. Then tr(P*FP)≤5ε²/100≤ε. Filter PJ by a smooth cutoff equal to one on B and supported in a slightly wider positive band B' on which F≤ε²/100 (choose strict margin and take B' as the actual known injection band). The filtered columns differ by ≤ε/10 in operator norm. Their polar isometry differs from PJ by ≤ε/5 since polar correction costs at most the largest singular value deviation.

Rotate these two incident columns to diagonalize U*LU, applying the same rotation to both captured pairs. This preserves translation up to common phase and the norm estimates. For ρ=(I+θ₁X+θ₂Y)/2 on the unit disk inject UρU*. Acceptance d=tr(U*LU)/2≥1−ε²/100 is constant on this entire chart. For A=P*LU/√d we have ||A−J||≤ε by the triangle inequality (filter error ε/5, blocking ≤ε²/100 and rescaling ≤2ε²/100). All chosen incident functions have finite energy and finite temporal second moment.

## TC2721C · PROVED · Separate oracle
Even a full-field outcome event pulls back before division by d to a positive two by two matrix by positivity of the inserted functional on every pure input. After division these matrices sum to U*LU/d of trace two. Write each as c(I+v·σ), |v|≤1. At the center probabilities are c and derivatives c(v₁,v₂), so Fisher trace ≤sum c=1. For general outcomes use the trace measure and matrix densities. Conditional scores add under classical feedback. The score covariance bound and arithmetic-harmonic inequality imply cost ≥4, including with free exact bath knowledge. No white-spectrum assumption enters.

## TC2721D · PROVED · Exact response
The one-body covariance on P is P*FP+AρA* by Wick expansion. Let D_j be the difference of single-sector Pauli observables j=X,Y on first and translated pairs, zero locally on empty and double sectors. Their means are traces against diag(j,−j) on one-body space. Stationarity cancels the bath exactly. Subtract the known injection intercept at θ=0. The resulting map Mθ has ||M−I||≤q=2ε+ε²: for a unit tangent the input Pauli combination divided by two has trace norm one, and each unit output combination has operator norm one, so expand A around J. Thus the chart is identifiable from these means over the whole disk.

At the center the translated nonvacuum probability is at most p=ε+ε² by its mean number. Each D_j² is bounded by I plus three times that nonvacuum projector (the two local operators commute). Also the sum Z of both longitudinal single-sector Paulis has |mean|≤z=ε+q by the same trace estimate and zero ideal mean.

## TC2721E · PROVED · Joint pointer cost
Apply the [Gaussian pointer](../phase-2718-matched-packets/LAW.md) to the sum of D_X with variance s²=αN, then sharply read summed D_Y. Divide both by N and correct the second by exp(1/(2s²)). The nonselective map averages common rotations by u normal of variance 1/(4s²), replacing D_Y by cos(2u)D_Y ± sin(2u)Z. Hence both means are exact after correction. First scaled variance is ≤1+3p+α. For the second the expected conditional single-copy variance tends to Var(D_Y) by bounded continuity. The scaled variance of the conditional mean tends to mean(Z)²/α since N E sin²(2u) tends to 1/α, N Var cos(2u) tends to zero by the fourth Gaussian moment, and the cross term vanishes by symmetry. Correction tends to unity. Invert M after centering. With α=z the limiting trace cost is at most

    [2(1+3p)+2z]/(1−q)² < 9/4.

Thus even the separate oracle incurs strictly higher cost. This is a local asymptotic bound, not a finite-shot guarantee.

## TC2721F · PROVED · Interpretation
The sufficient carrier is finite for every fixed positive temperature. The same construction works at smaller ε with the upper bound tending to two. It suppresses the sea in the selected modes, so it cannot establish a benefit caused by Fermi correlations. Arbitrary occupation changes inside the incident band would invalidate the known intercept and response. Finite device cost and near-edge extraction remain open.

## TC2721G · NUMERICAL · Control
[Rational checks](checks/) test response, variance and residual bounds. B–F DERIVED. Priority open.

### TC2721E supplement · PROVED · Post-design finite-shot check
For N≥1000 at ε=1/100 the bound remains below 9/4. Indeed the rotated difference still squares to at most I plus three times translated nonvacuum, since the rotations preserve local number. Also |mean(D_Y)|≤q at the center. Use sin²(2u)≤4u² and Var cos(2u)≤4 E u⁴. Thus the second scaled variance after correction is at most

    exp(1/(αN)) [1+3p+z²/α+3q²/(4α²N)].

Use exp(x)≤1/(1−x) for 0≤x<1 by the power series and the worst endpoint N=1000. Adding the first bound and dividing by (1−q)² gives the [rational certificate](experiments/control.txt). This prices copies but assumes a coherent pointer spanning them all.
