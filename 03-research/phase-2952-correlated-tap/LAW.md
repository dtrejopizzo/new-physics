# Fisher comparison with a correlated side register
## Record check
[Design](DESIGN.md), [screen](bibliography/), [static tap](../phase-2951-static-tap/LAW.md), [disk](../phase-2941-late-axis/LAW.md). Reopen 2951-5. Test both original and analytically retuned split before data.

## CT2952A · CONDITIONAL · Source
Keep ST2951 hardware and timing. For the immediate hard experiment fix any classical history and private label. Allow any joint signal and auxiliary normal state ρ(z) affine and positive on the **unit** disk, with prescribed LA2941B signal marginal including failures. Estimate on radius R=.12. This includes fixed channels of a single Bloch disk input, and permits both coordinates in the side register. For example send a copy of the classical eigenvalue of the chosen signal axis into one of two auxiliary modes, jointly preparing the corresponding eigenstate with weights (1±ξ z_j)/2 on success. No copying of an unknown qubit is required. The failure sector can even retain the original disk qubit encoded in a pair of auxiliary modes while the signal there is fixed. Other trials remain conditionally parameter independent. Keep the honest marginal assumptions and require the honest alarm budget at the chosen split. No prior independence between registers is imposed.

## CT2952B · PROVED · Two-point comparison
At any interior estimation point and coordinate i put B=1/(1−R). The states ρ±=ρ±∂ᵢρ/B (right side using the central state and derivative) are physical by affinity since the displaced arguments lie in the unit disk. For any parameter-independent experiment, let Y denote its outcome under equal choice of these endpoints and U=±B their signed label. The central outcome law is the mixture and its coordinate score is E[U|Y], by taking the signed difference of endpoint measures. Hence coordinate Fisher information equals B² minus the minimum expected squared error for U, with predictions clipped to [−B,B]. Two experiments on a common outcome space therefore differ in this information by at most 4B² times the average endpoint total variation, since every such loss lies in [0,4B²]. The identity is local and only needs positivity of the tangent endpoints.

## CT2952C · PROVED · Informative alarms
Include the actual monitor pattern after answer lock, with a single blank symbol when no click occurs. Replace it by blank in postprocessing. At either endpoint this costs at most the alarm probability by coupling, even if the pattern is informative about the unknown parameter. The remaining law measures the reader marginal since there is no feedback. Now replace its auxiliary register by vacuum preserving the signal marginal. With endpoint reader presence p, dephasing between vacuum and its complement costs at most √(p(1−p)) in trace distance by splitting a purification and contracting the off-diagonal difference. Replacing the nonvacuum block costs at most p by its trace. If the joint state commutes with auxiliary number alone, the first cost vanishes by covariance of vacuum attenuation and partial trace. Total charge conservation alone need not imply this local symmetry.

Average over endpoints and labels. Their mean presence and alarm probabilities equal the central p and a by linearity. Apply Jensen, B and the common vacuum POVM bound LA2941B. Conditional Fisher trace is bounded by

    s/[2(1−R²)] + C(a+p+χ√p),    C=8B²,

with χ=0 for local number invariance throughout the family and χ=1 otherwise. This compares full classical records including survival flags carried by the signal. Any later processing uses a common kernel for each label. In particular no assumption that the alarm is ancillary is needed.

## CT2952D · PROVED · Priced risk
Use ST2951C with reader fraction q, monitor r=1−q, α=4q/(rη), β=q(τ+1/10!). For n=32000 targets and A the prior expected total alarms over N=72500 attempts, conditional score orthogonality and Cauchy–Schwarz bound total information plus disk prior by

    D₀ + K√A + H A,
    D₀=24/R²+ns/[2(1−R²)]+nC(β+χ√β),
    K=χC√(nα),   H=C(1+α).

[DS2947D](../phase-2947-diverted-spill/LAW.md) then yields the immediate minimax lower bound for squared error plus λ per alarm, λ=.00001. With λ'=λ−4H/D₀² positive the tangent to the reciprocal at D₀ and minimization in √A give

    4/D₀ − 4K²/(λ'D₀⁴) − (4R²+λN)ε.

Upper bounds on √β and β may replace them in D₀ before taking the tangent. The stored estimator ignores auxiliary outcomes, so the unchanged signal marginal and the separate honest alarm cap suffice for its prior upper guarantee.

## CT2952E · PROVED · Scope of the extension
The proof allows entanglement. In a parameter-independent failure block with an equal mixture of two orthogonal signal vectors, purify this mixture using two orthogonal same-number auxiliary modes. Tracing the modes restores the original block and local number invariance holds. Other blocks can be left unchanged. In the general class a coherent superposition with auxiliary vacuum and a two-particle state can replace this purification with parity preserved. These examples require the stated mixed block. They illustrate the immediate class, without imposing its alarm rate on honest storage.

## CT2952F · NUMERICAL · Comparison
[Rational replay](checks/control.py), [output](experiments/control.txt). Same ST2951 thermal allowance, disk, hardware and price. Stored upper <.000665. At q=.04 the locally invariant immediate lower exceeds .000743. For χ=1 at .04 the computed lower rounds down to .000407, insufficient for separation. At q=.001 it exceeds .000692. This retuning changes only auxiliary transmission. Validation at the retuned point gives size <.010009 and miss <.006090 under the honest assumptions. No necessity of this attenuation follows.

## CT2952G · NO-GO · Unrestricted hidden response
Keep the signal fixed to its prescribed law and independently emit one fixed auxiliary particle with probability b(1+sin(Lx))/2, vacuum otherwise. Use a normalized input with nonzero Volterra output. In the vacuum comparison the reader presence probability is d(1+sin(Lx))/2 with d=bq times squared transmission. Its Fisher information at x=0 is dL²/[2(1−d/2)], unbounded as L increases for fixed arbitrarily small b>0. With silent dark counts the alarm probability is at most b. Thus alarm control alone cannot give the uniform local Fisher bound without a response restriction. This example proves no global minimax improvement because of aliasing.
