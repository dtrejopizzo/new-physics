# CLOSED · Ordered finite-band transfer

## Record check

[Coverage](bibliography/). CSC1 used Markov transport. SR1310C swapped a whole code train into nearly translated field modes. Here only one source register is needed at a time. Noise and timing conditions selected during analysis. DERIVED, priority OPEN.

## SE1311A · PROVED · Exact two-port amplitude

Take six shared SR1310A rails, with its carrier, band and controls, initially in vacuum for now. At time t_j put the jth logical six-mode input of CP1304A on upstream dots. Emit for T=.0135T₀ by κ. Decouple these dots and trace them out. Capture on fresh empty downstream dots for the next T by reversed κ. Use linear dispersion with separation equal to velocity times T. Specifically in free interaction coordinates the source vector at u is h exp(ix(t_j/T+u)), and the receiver vector at v is h exp(ix(t_j/T+1+v)) exp(−ix), with u,v in [0,1]. This phase convention removes a known constant carrier phase. There is no extra propagation slot. The couplings are bounded on the band with the full domain of FB1309A. Both satisfy SR1310A separately and never overlap.

In the single-use experiment strip the common translation. The emitted interaction-picture column is −ih∫f(u)exp(ixu)du. The capture row is −ih∫f(1−v)exp(−ixv)dv by transposing the real Schrödinger evolution as in FB1309A and undoing free evolution. Since f is symmetric this row is minus the adjoint column. Thus transfer amplitude is −s, occupation transmission s², and complementary coherence gain s⁶. This includes both return amplitudes. Input phase masks can still commute through each conditional independent rail channel since the vacuum is gauge invariant. Both switches have zero endpoint value and slope. This is causally ordered control in a spectrally projected model. The equal-time port anticommutator need not vanish, so strict microscopic locality does not follow.

## SE1311B · PROVED · Conditional noise and clock

Assume the charged common source interval T₀ includes the last T of emission. The encoded state must be available by T₀−T. Receiver costs T+.00347T₀+.0034T₀ < T₀/49 including BN1307C direct controls and all residual overhead. Use that full scheduled overhead, stable mask tables, integrated post-mask error ≤.002 and the CP1304C auxiliary pointer, reset and phase estimator assumptions. All preparation before emission is ideal. No perturbation on disconnected levels can affect the record after they are discarded.

Use FB1309C stationary OU noise on 28 levels including six source dots with the same variance 800/T₀² and spatial correlation 1/2. Require τ_c≤.000006T₀. For the isolated shot, during either port the CC1308A square bound is at most 5.25 by centering six occupations (half the sum of six quarters plus half the squared maximum sum 3²). During storage add 15/16 for centered pointer projectors whose sum vanishes. This conservative estimate needs no cancellation across particle sectors. Thus the averaged score perturbation is below .00328 by

4·800·.000006 (2·5.25·.0135 + 6.1875·.00347).

The gain exceeds (1−.000377)⁶−.00328−.004>.99. For independent windows CP1304C now gives average squared chord risk below .004354 uniformly in ten phases. With the earlier correlation time cap .00002T₀ this sufficient estimate fails even inserting s=1. This does not establish physical loss of advantage at that noise level.

## SE1311C · PROVED · Shared-field record

With the full clock, emission starts are at least T₀ apart and inactive potential gaps at least T₀−T. FB1309C therefore bounds path TV by 2·10^(−9) using 14 in place of 11, since the whitened gap coefficient is below exp(−50000). Compare first at fixed potential. The two interactions use exactly the same vector history per shot. Consequently the single Gram embedding of SR1310B applies twice, including all earlier emissions and returns. No mode orthogonalization or field swaps occur. The six-rail Duhamel sum for both ports against independent vacuum copies is at most 6·24·314·10^(−12)<46·10^(−9). This follows from two integrated hopping differences with κ≤6 and Cauchy–Schwarz over 98000 windows. Intermediate traces, measurements and resets contract the bound. As in SR1310C initial thermal occupation ≤10^(−36)I adds at most 6·98000·24·10·10^(−18)<10^(−9) by doubling, including both ports. No field reset is used.

Total added record TV is below 49·10^(−9), hence risk below .004355 by the loss range four. This beats 1/226 under the inherited adaptive Slater comparison. The extra pointer and source engineering are not resource matched.

## SE1311D · NO-GO · Extra serial time

If preparation alone takes T₀ and emission is additional with no overlap, even zero residual overhead leaves 98000(1+2·.0135+.00347)>100000 in units T₀. This excludes that schedule only.

## OPEN

Prove a source preparation budget for the encoded continuous family or give a matched comparison charging both arms for identical emission. The bandwidth filter, cold field and fast noise assumptions remain unvalidated. No universal ceiling follows.
