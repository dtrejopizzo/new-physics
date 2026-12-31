# CLOSED · Polynomial selection from noisy phase blocks

## Record check

[416-2](../phase-416-trimmed-anchors/FINAL-MEMO.md) reopens for implementation. [Search](bibliography/). Priority OPEN. Grid arithmetic and the scan over m were added after the risk derivation. We replace the game by a different statistical rule.

## DTR1 · PROVED · Deletion lemma

Let T be a target in any metric space, including a quotient by a finite isometry group. Among m>3r points at most r are dirty. For clean points put e_i=d(Y_i,T), and E equal to their sum of squared errors. Suppose each supplied squared distance is accurate within ζ. Delete both endpoints of a maximum supplied pair r times. Output a uniformly random survivor U. Put s=m−2r, t=r/(m−3r) and λ=(3+t+√((3+t)²−8))/2. Conditional on the inputs,

    √(mean d(U,T)²) ≤ √(λ E/s) + √(2ζ t).

Indeed let l dirty points survive, with p=s−l clean survivors of total squared error A. At least l deleted pairs were clean-clean since at most r−l deleted points were dirty. Let D be the true survivor diameter. Every deleted pair had true squared distance ≥D²−2ζ because every surviving pair was available then. Thus B=E−A ≥ l(D²−2ζ)/2 by the triangle inequality and the two-term square bound. A clean survivor has error at most √(A/p). Every dirty survivor is within D of it. Their error vector has norm ≤√(2B)+√(tA)+√(2lζ). Combining with the clean vector gives the claim by Minkowski since

    A+(√(2B)+√(tA))² ≤ λ(A+B).

The quadratic form in √A,√B has trace 3+t and determinant 2. This also covers l=0. The proof requires no independent contamination assumption.

## DTR2 · PROVED · A concrete selector

Use the TRA3 feedback experiment, T=ηρ and the M=4096 ramp quotient. Use all N shots for clipped gain g. From m blocks of length b=floor(N/m), select as above, then project the selected original matrix divided by g onto densities. Selection uses rounded copies only. For each clean block its quotient error is bounded by the norm of TRA3's frozen error with x=T. Summing the predictable-offset second moments over all blocks before selection as there gives

    E[E]/η² ≤ m [S(c+2ε)/(a b)+(2ε√S+√2 π/M)²].

Projection, gain control and RMS triangle as in TRA3 yield squared orbit risk bounded by

    [√(λ m/s) √(S(c+2ε)/(a b)+(2ε√S+√2 π/M)²)
      + (H+√(2ζ t))/a]².

The [receipt](experiments/diameter.txt) uses ζ=10⁻⁸ and POA2 parameters. Four predictable resets, m=23, b=4347 and N=100000 give ≤.118097 versus the marginal minimax floor .125. The five-reset scan is inconclusive. TRA3 remains stronger statistically. The selector uses 253 pair scores with 4096 angle tests each, then one sort and greedy pass. In general O(m²(M+log m)) integer operations suffice with O(m²+M) storage. Uniform selection is private after the transcript, for example by rejection sampling fair bits. This is a decoder bound under assumed control tolerances, not a measured speed.

## DTR3 · PROVED · Arithmetic interface

The [selector](checks/diameter.py) accepts block matrices rounded within 1/Q per real component, Q=10¹², packed as integers scaled by Q. Each original norm is ≤√231 by MAT3 and averaging, each rounded norm <16 since error ≤4/Q. Replacing both inputs changes any squared distance by ≤64·8/Q. For upper entries the cross term is −4 times the real inner product with the other entries rotated by the first or second power of a unit complex number. The score maximizes this inner product over the cyclic grid, returning squared distance scaled by Q³. Choosing the opposite orientation merely permutes grid indices.

To bound the root table divide internal integers by P=10⁴⁰. Starting at cosine zero, ten half angles produce the desired step 2π/4096. On [0,1] the cosine update √((1+x)/2) is 1-Lipschitz and integer square root rounds down within 1/P, so cosine error ≤10/P. The positive sine from the complement has error ≤√(20/P)+1/P by square root continuity. The step error is <10⁻¹⁹. Complex multiplication rounds each component within 1/P. After j≤4096 steps the error is at most 3j·10⁻¹⁹ by induction since intermediate norms stay below two. Final rounding gives complex error <3/Q, also for doubled indices. Hence cross term error ≤4·16²·3/Q by Cauchy, leaving the total below ζ even after optimizing. Ties need no separation.

The deterministic tests exercise quarter-turn equivalence, zero and self distances and a synthetic four-outlier input. They do not implement the preceding click-to-matrix conversion or final density projection. No numerical optimizer or experimental data enter the certificate.

## OPEN

Can one retain TRA3's six-reset guarantee at polynomial cost, or exploit the band geometry to sharpen the generic metric guarantee?
