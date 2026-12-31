# CLOSED · What the charge gate actually identifies

## Record check

[Finite loader](../phase-207-continuous-handoff/FINAL-MEMO.md), [test](../phase-201-single-sea-test/FINAL-MEMO.md), [earlier benchmark](../phase-122-reference-compression/FINAL-MEMO.md), [sources](bibliography/). Route 207-1 reopens by testing source replacement with the entire record. Priority OPEN.

## SAT1 · NO-GO · Unrestricted finite preparation

Fix any finite number n of trials of CHO2 with fixed controls and no analyzer feedback. Before the local charge gates, the 2n released B modes are jointly gauge-invariant quasifree with covariance K, even when loading levels were reused. For a known schedule write K=U diag(p_j) U*. Independently prepare occupations with probabilities p_j, then implement the passive rotation U on the 2n modes. Its covariance and every normally ordered moment agree by the determinant rule. Reordering by CAR gives equality on the full finite algebra. Equivalently use a pure Slater preparation with nought or one particle per physical mode and ancillary partners: fill the orthogonal orbitals √p_j e_j+√(1−p_j) e'_j before rotation and discard the partners. This latter construction uses 2n particles and 4n modes.

Therefore every subsequent record law agrees, including correlations across trials, settings, individual detector ports, losses and any common downstream processing. For externally randomized schedules one may mix the replacements with the same schedule if known to the preparer. This comparison grants block-size resources and knowledge of K. It does not simulate private changes to the upstream interaction unknown at preparation. The charge gate can create nonlocal analyzer correlations in either realization. Rejecting the two SCTEST1 nulls cannot by itself identify a Fermi sea.

## SAT2 · PROVED · Exact product criterion for fixed schedules

Compare to independent per-trial B preparations with independent A and fixed local apparatus. The complete records include B total counts Y_i after equal, independent, strictly positive vacuum transmission e_i on the two output rails. For i different from j,

    Cov(Y_i,Y_j) = − e_i e_j ||K_ij||²_HS,

where K_ij is the two-by-two cross block. Indeed all preparation gates after release and analyzer rotations conserve the B charge of each trial. Pulling back the output count through equal attenuation gives e_i times that charge. Pullbacks on disjoint trials multiply. Wick expansion for distinct modes gives occupation covariance minus the squared modulus of the cross entry. Summing proves the identity. It does not require exact control of the charge gate angle.

Thus all off-block covariances must vanish to admit a product substitute reproducing the joint law at fixed independent settings. Conversely a block diagonal K gives a product state by the determinant rule and can be prepared locally by SAT1. Shared random schedules, correlated readout and classical memories invalidate the necessity claim for those larger comparator classes. In CHO2 a nonzero cross block alone does not separate memory left by the loader from correlations of the incident line.

## SAT3 · NO-GO · The threshold alone cannot require a line

Use an independent occupied logical zero and vacant logical one on B each trial, with the same plus electron on A and ideal charge gate of SST1. The resulting Bell state has mean e²/√2, the maximum under those equal analyzer losses by the score spectrum. This suffices for the threshold at e=0.96. More generally the complete setting-averaged ideal score law of SST1 can be reproduced by sampling classical occupation strings with their joint probabilities before running the same quantum gates because all three averaged effects are diagonal. This does not supply a local answer table for the observed settings.

Next restrict the artificial preparer's persistent memory and seek a cut-rank certificate in the total counts on a continuous stream without residual loader memory.
