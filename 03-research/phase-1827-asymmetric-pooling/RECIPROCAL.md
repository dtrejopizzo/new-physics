# Local lifts with unrestricted overlap outside each pair

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DH](MATCHING-CYCLE.md) with full reverse charges. The extension from unitary routing to nonorthogonal tails followed inspection of the support argument. [Rational check](checks/reciprocal.py), [output](experiments/reciprocal.txt). Priority OPEN.

## AP1827DI · PROVED · A sufficient condition on the missed space
Keep DH's model, matching, padding and orthonormal local pairs u_i,v_i. It suffices that the missed space contain

    v_i + phase v_j    for each matched pair {i,j},
    u_i + z_i          for each active site i,

where each phase has modulus one and z_i is supported on active sites outside {i,j}, with squared norm at most 1/31. No condition on inner products among the z_i is needed. In particular the local vectors need not be eigenvectors of a compression of the missed projection. The active two-axis mean is below 69438/100000, hence J < 5/9. This is a center bound at efficiency 4/5.

### Proof
Every displayed vector supplies a vanishing derivative on retained even tests by the CAR. The argument uses these linear identities individually, without projecting onto their span or summing squared coordinates in a nonorthogonal basis. The internal terms therefore remain exactly those of [BW](FRAME.md) for u_i,v_i.

On edges outside the matching only the first lifts contribute. For each physical orbital transfer apply [BM1826K](../phase-1826-balanced-compressions/FINAL-MEMO.md) in both directions. Its K block is positive (determinant 1/50), so charging K to each end covers either sign and arbitrary phases. Summing the squared recipient components gives at most 1/31 per donor even if many donors hit the same orbital, since distinct donor sites have distinct occupation changes. Thus replace DH's extra balanced price by

    [αc² + (68/25)d² + (4/5)dv + (113/75)v²]/31.

The scalar v is in BW notation. This is a majorant also away from balance with the ordinary quadratic multiplied by s². The pure swapped part and hence the rule for Δ are unchanged.

For matching corrections replace the arrow by z_i. To check orthogonality, grade Hermitian occupation entries by their occupation differences up to simultaneous reversal. For a correction at i lifted to site k, the two partner changes identify the transfer on i,j once the matched pair is known. Both i,j change and k changes by one fermion. The three-site support contains exactly one matched pair. Within that pair the absolute changes of total flag count are (1,0) for correction at i and (0,1) for correction at j, because the exterior derivative acts only at k. These are disjoint even for identical targets. Different k have different support. No such term meets the two-site residuals. For a fixed transfer and endpoint apply [AQ](GRADED.md) to the combined correction with exterior vector √(2(1+t²)) z_i. This gives the same penalty as DH without a multiplicity factor.

The replay recomputes the six-row certificate and solves the revised balanced problems. With DH notation it verifies M−λS < 69438/100000 and negative coefficients on all three squares. DH's summation applies verbatim. Wholly omitted sites contribute zero.

### Scope
For example, choose a single common target orbital orthogonal to its local u,v for all sources outside its pair, with zero tails on that pair. The displayed vectors are independent by their u and matching coordinates, so their span realizes the required rank. The tail map can have squared operator norm (n−2)/31. Thus even a growing collective norm need not invalidate the estimate. The proof still requires exact matched v lifts. Leakage on those lifts can interfere with existing two-site exterior terms and requires a separate estimate.
