# Neutral spectral capture without eigenvalue gaps
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP2423D–E](../phase-2423-alignment-price/LAW.md) with a signal-dependent approximation bound and the two-batch star procedure. Test the [NP2469F](../phase-2469-neutral-pairs/LAW.md) obstruction.

## SC2470A · CONDITIONAL · Experiment
Keep RR2465's combined continuum shell, known visibility bounded below, unit efficiency, fixed informative flag and passive alternatives, two batches. Drop both clique envelopes. Write T for the clique pair density, x for its pairing vector, L comparable to D, m comparable to √D, ε=D^(−2s), D=ceil(A N^(1/p)), p=max(4s+3/2,2s+2). Set
    τ=D/√N + 1/m,   Φ=Σ_i |x_i|² τ²/(λ_i²+τ²)
in an orthonormal eigenbasis of T with eigenvalues λ_i. Components inside a repeated eigenspace contribute through their summed mass. We prove expected squared orbit loss ≤C(ε+Φ) without knowing Φ or any spectral floor. The extra term is an upper certificate, not an information lower bound.

## SC2470B · PROVED · Approximation inequality
Use AP2423D with HS2422E's median net, fitting a positive trace-at-most-one estimate H with operator error ≤C D/√N except with exponentially small probability in L. Indeed each independent four-setting quadratic score has variance O(m²)=O(D), and the net uses 32L blocks, with N/L diverging. Retain m leading eigenvectors (or all if fewer), projector P. Then
    ‖(I−P)T‖ ≤ ‖T−H‖+1/m ≤ C' τ
by the fitted trace. For every vector y this gives
    ‖(I−P)x‖² ≤ 2‖x−Ty‖²+2(C'τ)²‖y‖².
Minimizing the unscaled sum ‖x−Ty‖²+τ²‖y‖² gives Φ by completing squares at y_i=λ_i x_i/(λ_i²+τ²). The projected loss is therefore O(Φ). The construction uses no spectral gap, phase knowledge or inversion of measured eigenvalues.

## SC2470C · PROVED · One fitted line before joining blocks
Collect a separate set of PA2420C exchange records with settings independent of H. Project computationally onto P. Conditional on H the quadratic variance is O(D) per unit line. The CP2419F net argument in at most m dimensions gives operator error O(√(Dm/N)) for the visibility-corrected positive rank-at-most-one fit to Pxx*P, except with probability exponentially small in m. Its leading line therefore misses at most twice this error inside P by Rayleigh comparison. This is O(ε) since N≥c D^(3/2) ε^(−2). Keep just this line for cross validation. The preliminary neutral and exchange records can both be collected in batch one because projection only uses classical data.

In parallel use [RL2464](../phase-2464-regularized-lift/LAW.md) for the star block. Neither proof requires clique anomalous entries to vanish since each filtered exchange uses its designated pair creation and annihilation terms. As in RR2465E, fit the common product on the clique line and at most two star lines using independent validation data with projected cross variance O(D^(3/2)). The final projection onto these fitted lines is computational and does not add a third batch. The expected product error O(D^(3/4)/√N) is O(ε). RD2417C, omitted mass, clipping on failures and the ordered tail prove A.

## SC2470D · PROVED · Unrelated spikes and a growing-rank regime
The benchmark follows whenever Φ≤C₀ ε. Since τ²≤C ε for s<1/2, this includes x=Ty+e with bounded ‖y‖ and ‖e‖²≤C₀ ε. In particular all signals supported up to squared error O(ε) on eigenvalues above any fixed positive floor qualify. All other neutral directions are unrestricted, including unrelated macroscopic spikes. NP2469F's two-determinant example qualifies because x lies in the eigenspace at 1/4. On this class FD2460's star alternatives have x=0 and supply matching two-batch order for large A.

More generally xx*≤T gives Σ_{λ_i>0}|x_i|²/λ_i≤1 by testing the inverse-weighted vector, with x zero on the kernel. The contribution above any λ floor h>0 is therefore at most τ²/h. For s>1/4, τ²/ε is of order D^(1/2−2s)+D^(2s−1), tending to zero. Taking h=τ²/ε allows a growing number of unrelated directions while retaining the benchmark whenever the squared pairing mass below h is O(ε). For example put equal eigenvalues 1/(2k) on k orthogonal early coordinate pairs with k=floor(1/(2h)), vacuum mass 1/2, and squared pairing mass 1/(8k) spread uniformly there. The vacuum Schur cost is 1/4. The last shell index is 2k and 1/(8k)≤(2k)^(−2s), so all ordered tails hold. Here k diverges and k≤L eventually.

## SC2470E · PROVED · Parallel union
For the three-batch setup run NP2469's two candidate lines in parallel on independent fractions. Include the spectral line in the final independent validation span. All settings for validation are independent of the projected lines and fixed relative budget splits preserve the estimates. This yields O(ε) risk on the union of the earlier classes and the spectral class of D, without testing which assumption holds.

## SC2470F · NO-GO · Certificate is not automatic
Take vacuum mass 1−τ, pair population τ on the first clique determinant and squared coherence τ/4 there, for sufficiently large D so τ≤1/2. Positivity and the fixed early-coordinate tail hold. Then Φ=τ/8 while τ/ε diverges: for s≤1/4 the D/√N term is comparable to √ε and for s>1/4 the 1/m term alone suffices. This refutes automatic spectral capture at cost ε. The example is aligned and hence handled separately by NP2469. A genuinely unrestricted theorem must also address signals distributed across weak, unrelated sectors. No impossibility of estimation follows from this failed certificate.

## SC2470G · NUMERICAL · Controls
[Checks](checks/control.py) test the spectral minimizer, growing-rank budget and exponent inequalities. All rates above are analytic.
