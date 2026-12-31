# CLOSED · Filled supply alone cannot remove the deficit

## Record check

Reopen [1182-1](../phase-1182-balanced-aperture-risk/FINAL-MEMO.md). Keep the blocked creation norm in [1165A](../phase-1165-slater-variance-latency/FINAL-MEMO.md) and the head exchange term of [1181A](../phase-1181-fixed-array-risk/FINAL-MEMO.md). See [search](bibliography/) and [exact check](checks/holes.py). The budget one was tested after selecting the variance bound.

## HEB1183A · PROVED · Two resource bounds

Condition on double arrival in the balanced vacuum model of 1182. Allow any finite number r of filled Slater orbitals. On the output one-body space let A project onto the six signal columns, F onto the filled columns and E=I−A−F onto all empty inputs including any isometry completion. Put G=A+E. For the Bob rows y_i use the traceless matrices Q_i=I/2−y_i* y_i/||y_i||² of 1181, choosing any traceless Hermitian with eigenvalues ±1/2 at zero rows. In a real orthonormal Hilbert–Schmidt basis of traceless Hermitians write X_j for the real diagonal matrices of their coordinates. Then Σ X_j²=cI with c=1/2. Define

    L = Σ_j ||E X_j F||²_HS / c.

It is basis independent by orthogonal invariance of the sum and computable from a specified mixer. L≤min(r,rank E) by dropping one projection at a time. The central fractional trace deficit satisfies

    δ ≥ 1 / [36 min(r+3, 9/2+L)].

The first term is from 1182. For the second, use the same count statistic as 1165A, centered by the filled projection. Denote the signal one-body densities in the two sectors by H and V, each of trace two. In head, three tail and two Bob coordinates they are diagonal with entries

    H=(1,0,0,0,1/2,1/2),    V=(0,1/3,1/3,1/3,1/2,1/2).

These follow from orthogonality of the Pauli matrices and the mixed register. Put ρ=(H+V)/2, U=A−ρ. For one coordinate X=X_j write Y=GXG. The average squared norm of the one-hole contribution is exactly

    Tr[(G−ρ) GXFXG].

Indeed the creation norm squared on a pair for vector w=GXf is ||w||² minus its one-body occupation by the CAR, and distinct removed f give orthogonal holes. The E part summed over j costs cL. The U part equals Tr U(X²−Y²) since G=I−F and U lives on G.

In the filled sector the head term costs at most Tr H Y² by the Bob trace cancellation of 1181A. The tail term costs at most 2 Tr V Y² by the two-leg square inequality. Averaging both and summing gives total second moment at most

    cL + c Tr U + Σ_j Tr[(H/2+V−U) Y_j²] ≤ c(L+4+1/2).

Indeed the coefficient has entries 0, three copies of −1/2 and two copies of 1/4, and Σ Y_j²≤cG. All terms are trace class against the finite signal or filled projections, even with countably many vacuum modes. Substitution into the unchanged [1164](../phase-1164-fixed-array-fisher-gap/FINAL-MEMO.md) pairing gives the bound since ab=1/4 and (D²−1)²=9. Conditional random settings can use the second bound with conditional mean L by convexity, even without a finite mean r.

## HEB1183B · PROVED · Finite continuum risk

Use the exact 1182 source, six collected outputs, sharp sea, half bank transmission, N=100000 and normalization 6250. For any instantaneous passive comparator with conditional mean L≤1 per shot, δ≥1/198 on vacuum coincidences. This includes at most one empty auxiliary and arbitrarily many occupied orbitals, as well as larger arrays with bounded mixing. The 1182B prior with R=1/2,m=14 and its sea correction give normalized worst disk risk >0.984872. With no empty inputs this becomes >0.985604. The 1182C forward receiver has risk <0.984856. The [receipt](experiments/holes.txt) repeats the outward bounds. These are different receiver classes. In particular the forward construction may use empty ports for its Alice frame. This does not give a matched total port comparison or price the mixer calibration.

## HEB1183C · NO-GO · No dimension-only bound on L

For each r≥1 use r disjoint four-port blocks plus four separate Alice ports. In each block occupy f=(1,1,1,1)/2. Use Bob columns formed by repeating (1,−1,0,0) and (0,0,1,−1) respectively over the blocks and dividing by √(2r). These are orthonormal and orthogonal to F. Complete by vacuum. Every block has Q_i along the same diagonal Pauli axis with signs (−,−,+,+). In its normalized coordinate Xf=√c (−1,−1,1,1)/2 lies entirely in E. Hence L=r for fixed signal dimension six. This refutes a uniform bound on this statistic alone. It does not demonstrate near-optimal reconstruction.

## Next decision · OPEN

In this counterfamily each four-port block conserves its own total after the signal columns are distributed. Test whether conditioning on block totals removes the large auxiliary fluctuations without losing the register obstruction. General global arrays, hardware and priority remain open.
