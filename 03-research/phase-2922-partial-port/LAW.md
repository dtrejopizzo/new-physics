# One passive partial count cannot lift the triple frontier
## Record check
[Design](DESIGN.md), [screen](bibliography/), [fixed sectors](../phase-2918-single-pair-frontier/LAW.md), [destructive count](../phase-2920-adaptive-triple/LAW.md), [finite risk](../phase-2921-phase-budget/LAW.md). Reopen 2921-7. The proof keeps coherence in the undetected output.

## PP2922A · CONDITIONAL · Access
In AT2920A allow arbitrary passive mixing with independent vacuum before a first number count. Pulling the counted mode back gives a signal component √t d for a unit four-vector d and 0≤t≤1. After either outcome choose any two modes of the remaining system, including vacuum auxiliaries, and any POVM on them. Uniform loss η is upstream. No further selection based on a second result. For η=0 all statements about information are trivial. Write k=η/(2−η), w=η²/2, θ the transverse pair coordinate and R₀=||θ||<1.

## PP2922B · PROVED · Filtered score majorant
For an effect of the form s(I+n·σ)/2 on a qubit with Bloch vector b=(vθ,z), v²+z²=1, the trace contribution at θ is bounded by

    (s/2) v² (1−n·b)/(1−R₀²).

Indeed (n·b)²≤n_z²+R₀²||n_transverse||² by Cauchy. Multiplying b by a factor k in [0,1] preserves the inequality with numerator k²v²(1−kn·b). Summing over effects totaling T gives a bound proportional to tr[T(I−b·σ)]/2. This is a bound for unnormalized probabilities, including the probability of reaching a branch. Fixed rotations or reflections of θ leave the trace unchanged.

## PP2922C · PROVED · Compress the empty branch
For a fixed choice after no click, the three physical output modes (first and two retained) pull back to signal projections spanning at most three dimensions. Complete them to a three-plane containing d, including at t=0. All these events are therefore a POVM on the three-plane restriction followed by vacuum mixing. The no-click effects sum to I−t n_d there, by compression of the first number projector. This uses no random replacement of the coherent transmitted mode. Refine by the orthogonal sectors of SF2918C, using the parameter-independent block decomposition and Cauchy for classical coarsening.

Use the discarded vector and h of SF2918C. Let z be the A minus B imbalance of h, v²=1−z². The informative double block on h wedge span(a₂,b₂) has mass w and Bloch vector b=(vθ,z) up to a fixed change of transverse convention. The singleton block on a₂,b₂ has mass w/k and opposite Bloch vector −kb. Write d=αh+u with u in span(a₂,b₂), ρ=|α|², m=|u₁|²−|u₂|². The compression of n_d on the double block is ρI+uu* and on the singleton block uu*. Hence the informative no-click effects sum respectively to I−t(ρI+uu*) and I−t uu*. The first-click branch can use a different plane: granting the entire remaining system gives at most tw[1−(m+ρz)²]/(1−R₀²) by B, since a successful first click annihilates d with amplitude √t, and the singleton background then gives a parameter-independent vacuum.

## PP2922D · PROVED · Endpoint optimization
In units w/(1−R₀²), B and C give an affine upper bound in t. At zero it is v²(1+k). At one it is

    1−(m+ρz)² + (v²/2)[1+k−(1−k)ρ+(1−k²)(zm+L)],

where L is the transverse term of tr(uu* b·σ) with |L|≤v R₀(1−ρ). The part excluding L is ≤1+(1+k)/2. If zm≤0 discard nonpositive terms. Otherwise (m+ρz)²≥m² and zm≤(z²+m²)/2 absorbs the cross term using the loss (1+k)z²/2 from v² and the subtracted m². The L term is at most (1−k²)R₀/2. Both endpoints therefore give the per-emitted-pair bound

    η² [(3+k)/4 + (1−k²)R₀/4]/(1−R₀²).

At the center AT2920D attains this with a full first count. For 0<η<1 a strictly partial first count is strictly below the center optimum because the zero endpoint is strictly lower. This is not an endpoint assertion about the actual likelihood at general θ.

## PP2922E · PROVED · Unknown-angle allocation
Replace only the target envelope in PB2921C by H(r)=(B+Cr)/(1−r²), B=(3+k)/4, C=(1−k²)/4. The reference score bound still holds because even unrestricted post-loss measurements cannot exceed it. Since α²≤B, the same joint prior argument charges either task. On radius R use

    E H ≤ B+C·16R/35+(B+CR)R²/[4(1−R²)]

by expanding the denominator once and using the radial second moment. The physical receiver and estimator do not change.

## PP2922F · NUMERICAL · Replay
[Control](checks/control.py) reproduces the two risk calculations and stresses the endpoint inequality. [Result](experiments/control.txt): at 100000 attempts the partial-first comparator has minimax risk above .000201920797, versus joint upper below .000200524337. This is a different bound on the same submodel as PB2921. It is not a claim that enlarging admissible controls worsens their true optimum.

## PP2922G · OPEN · Noncommuting choices
If the third orbital depends on the second outcome after a partial first count, the two possible last orbitals need not lie in the same three-plane. C then has no single compression. Resolve this before claiming a general three-count limit.
