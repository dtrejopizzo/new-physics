# Which settings carry phase without calibration?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SG2565](../phase-2565-shared-grid/LAW.md). Reopen the information route by retaining both exponents. The theorem concerns regular local information after decoding, not the cost of producing a decoded electron.

## RG2566A · CONDITIONAL · Experiment
Keep SG2565 with m≥2 and a,b=0,...,m−1. Use N signal records equally weighted over both branches and all m² pairs. Independent known-phase standards of visibility c in (0,1) may be sent through any marked cell with identical mediator law and axes. Count each as one additional decoded record. Signal visibility v in (0,1) is unknown. For each active cell j=(a,b), ab≠0, write w_j=z^(−ab) Tr(ρ C_ab)=q_j exp(iθ_j), with q_j>0. Consider a regular interior where all complex responses vary locally freely. Exclude drift between shots. Analyzer choices are local designs at a nominal point.

## RG2566B · PROVED · Common-generator nuisance is possible
Let L=2m+1. For each tuple of m−1 angles t_b on the Lth roots' angle grid take the m-clock shift and diagonal U of SG2565C generalized by U_00=1 and U_{−b,−b}=z^(−b)exp(−it_b). Prepare zero. Each corrected response is exp(i a t_b). Use a direct sum over tuples with the same fixed U,V block operators for every power, and vary only the initial block probabilities. For each b take an independent distribution with masses

    (1 + 2 Re Σ_{a=1}^{m−1} δ_ab exp(−ia t))/L.

For 2Σ_a |δ_ab|<1 all are positive, normalized and their positive moments of orders 1 through m−1 equal δ_ab by discrete orthogonality. Mix this product with weight ε in (0,1) into the all-zero tuple of weight 1−ε. Thus w_ab=1−ε+εδ_ab in a full open neighborhood, arbitrarily near perfect response. The dimension is finite but unrestricted. This establishes sharpness for an admissible family, not every fixed small mediator or the particular current Hamiltonian.

## RG2566C · PROVED · Efficient information
All r=0 records and all marked records with a=0 or b=0 have response one. Their fraction is p=1−(m−1)²/(2m²). Put n=N/(2m²) and let k_j be the standard counts. The supremum of regular efficient phase information for these branch-tagged equatorial measurements is

    I = N p v² + Σ_j A_j B_j/(A_j+B_j),
    A_j=n v² q_j²,    B_j=k_j c² q_j².

Indeed a unit phase perturbation plus arbitrary nuisance angle speeds h_j at fixed moduli gives signal angle speeds 1+h_j and standard speeds h_j. SG2565C bounds directional information by N p v² + Σ[A_j(1+h_j)²+B_j h_j²]. Efficient information is the infimum over nuisance speeds (squared residual score after projection). Minimizing at h_j=−A_j/(A_j+B_j) proves the upper bound. Local quadrature realizes this quadratic form and has zero radial derivatives. Arbitrarily small radial design fractions identify moduli and visibility without changing the limiting value. This supremum uses continuous design weights, not a guarantee of finite-sample estimator efficiency.

At zero calibration this gives p v² per signal versus v²/2 pooled at the same physical interior. The gain (2m−1)v²/(2m²) comes entirely from recognizing identity settings. Every active cell can absorb the signal phase in its nuisance angle. More generally retaining just the identity flag suffices for this uncalibrated optimum. For signed grids containing both ±a this independent-moment construction need not work.

## RG2566D · NUMERICAL · Fixed counts
For m=4 take q_j=.9 by B, v=.5, c=.9. At N=32000 and k_j=1000 in each of nine cells the initial proposed gain failed: the formula gives less information than 41000 signal-only records at the same uniform weights. Post-check change: keep 41000 total, take N=36500 and 500 standards per active cell. This beats the signal-only baseline. The [output](experiments/control.txt) uses fractional design weights for the latter comparison. Both figures are local information, not achieved inverse risks.

## RG2566E · NO-GO · When standards cannot pay
With total T=N+Σ k_j, subtract T p v². The difference is bounded above by Σ k_j(c²q_j²−p v²), strictly for any positive standard count since A B/(A+B)<B there. Conversely if some c²q_j²>p v², diverting an infinitesimal fraction from signals to that cell increases information by the positive derivative c²q_j²−p v² per diverted shot at zero. This gives an exact continuous allocation threshold under fixed signal weights. At fixed N, the marginal gain in cell j is c²q_j²[A_j/(A_j+B_j)]², decreasing in k_j. Equalizing positive marginal gains and leaving smaller initial ones unused is sufficient by the supporting tangent inequality and necessary by pairwise exchange. This prices references, without optimizing the required grid itself. Direct path-only measurements remain a distinct benchmark.

## RG2566F · NUMERICAL · Replay
[Control](checks/control.py) checks Fourier indices and rational allocations. The comparison assumes decoded counts and does not include heralding or the separate ring error budget.
