# CLOSED · Audit the response, not the latent channel

## Record check

[433-1](../phase-433-routing-channel/FINAL-MEMO.md) reopens for observable certification. [087](../phase-087-blind-interleaving/FINAL-MEMO.md) used concealed interleaving with different drift assumptions. [Search](bibliography/). Priority OPEN. The count-dependent certificate and adaptive bound were added after the frame construction.

## TWA1 · NO-GO · A latent channel cannot be upper bounded from its output alone

Take any two RCH1 channels, even identical rows versus disjoint rows. If every conditional detection law ignores the received symbol, all public records coincide given every route, state and reference. This persists under adaptive designs by conditioning on the past. More generally a channel can append a copy of the route that the gain process ignores. Thus neither its rank nor its row TV diameter admits a nontrivial universal upper certificate from these observations. For example a uniformly valid 95 percent upper limit on the diameter must return at least one with probability ≥.95 on that common law. The worst-case floor of RCH4 is not an instrument-specific measured floor.

## TWA2 · PROVED · A reference distribution created on the signal arm

Use one public reference P onto (0,1,−1)/√2, and the same FER2 seven-path receiver without any output permutation. Before scattering, independently choose one of nine equally likely signal unitaries U with U*PU equal to the projectors P_s on the cyclic shifts of (0,1,−ω^j)/√2, j=0,1,2 and ω=exp(2πi/3). These operations require a cyclic band permutation and a phase on one band, coherently acting on the packet coefficients without disturbing the delayed slot. This is an additional controlled preparation resource. It may require active frequency conversion. All setting choices are logged, but the current signal tag s is hidden from the gain mechanism. This assumption cannot be certified by TWA1. Public commands, including the reference, may be fully visible. The signal is independently drawn with common mean ρ, not selected in response to the tag.

The projectors sum to 3I by cancellation of the roots of unity. The squared overlaps are 1/4 for distinct vectors, since different supports share one coordinate and |1+ω|=1. Thus the Gram matrix is (3I+11ᵀ)/4 and invertible. For D_s=12(P_s−I/3), testing on this basis gives E_s D_s tr(P_s X)=X−I tr(X)/3 for every Hermitian X. In particular the dual norm bound √12 and squared score norm 96 of EER2 apply. The [check](checks/) verifies the Gram identities. In the ideal network the conditional law given a registered physical pair a uses f_s=tr(P_sρ) in BIP1. Therefore the same b_a D_s recovers ρ−I/3 at either retained distance, regardless of unknown pair efficiencies. The mean may be estimated even if only one such pair has nonzero success.

## TWA3 · PROVED · Two aggregate gains from the same shots

Before each attempt allow arbitrary predictable pair success probabilities w_a in [0,1], including correlated loss. Given the true pair they must not depend on the current tag, source or hit times. Keep BIP2's saturation and no-false-double assumptions. Write W_k for the mean over seven pairs at distance k in that attempt. For k=1,3 the conditional chance of a registered pair at that distance in the ideal model is

    λ_k W_k,    λ_k=(2/7)(1−g_k/3)

by averaging over tags. No source calibration enters this normalization. Take BIP3 parameters with an additional signal transformation error ≤.001 in trace distance on the prepared signal slot, supported in the same band space. The public reference has trace distance error ≤.01. Thus H=.01+.001+.1² bounds effective overlap error, by varying each density separately against an effect and then pricing visibility. Keep residual skew and label cost e=v+q and gate loss l from BIP2. For a single class the chance differs by ≤(2/7)|g_k|H+e+l, by the seven-edge sum.

In N=50000 attempts let F_k be the observed frequency among all attempts, including failures in the denominator. Estimate time-averaged W_k by F_k/λ_k clipped to [0,1]. With simultaneous probability at least .95, both absolute errors are bounded by

    [.007+(2/7)|g_k|H+e+l]/λ_k.

Indeed the bounded conditional indicator differences have two-sided tails ≤2 exp(−2N·.007²) by CLD3. The target is the realized average of predictable gains. At R=64 the common upper radius is .100025. This is an operational response audit and cannot verify the hidden-tag assumption. A difference between physical distance classes alone does not prove route dependence.

## TWA4 · PROVED · Reconstruction without a promised efficiency floor

First assume iid attempts including the gain mechanism. Let z be the unknown retention probability and n the total accepted count. Use the average of the n scores plus I/3 followed by density projection. At n=0 output I/3. Write Δ=CH+e+l with C and B as in BIP3. Conditional on n>0 the accepted records are iid from the retained law. BIP2's unnormalized comparison holds also when some gains are zero. It gives conditional mean squared risk at most

    96B²/n + b(z)²,
    b(z)=√12 [H(1+Δ/z)+B(2e+l)/z]+√(2/3) Δ/z.

The count alone gives z≥n/N−.007 except with probability ≤exp(−4.9). Substitute this lower limit if positive, otherwise use squared diameter two. This is a confidence upper limit on conditional expected risk given count, not a bound on realized error and not a guarantee that the count threshold is reached. In particular the probability of reporting the following certificate falsely is below .008: at R=64, if n≥20000 then the conditional risk bound is .103543. The confidence is over repeated full experiments, not conditional coverage after a rare pass. The two audit intervals and this lower limit hold jointly with probability ≥.95 since 5 exp(−4.9)<.05. No actual count was observed.

For predictable drift, instead assume every pair success probability ≥.64. Use the first n=16500 accepted marks, outputting I/3 if short. Put z_min=z₀_lower−Δ as in BIP3. Each next accepted score has conditional bias ≤b(z_min) by mixing waiting histories. Pad missing marks for analysis with the target centered matrix, so the padded innovation RMS of the mean is ≤√(96B²/n) by martingale orthogonality. The predictable bias need not be orthogonal to earlier noise. By the RMS triangle inequality and PRA3's iterated count tail the unconditional squared risk is at most

    [√(96B²/n)+b(z_min)]² + 2 exp(−12).

The [receipt](experiments/audit.txt) gives .121998 at R=192, a 399.75T gate. Each row gives R, simultaneous gain radius and adaptive risk in millionths. The following line is the iid certificate for ≥20000 records. Both procedures use the same 50000 unknown and 50000 reference electrons, with no extra pilot shots. The rates assume trusted optics within stated tolerances and isolated attempts. No hardware validation follows.

## OPEN

Can two physically different tag implementations bound their own cross-talk, or can a joint unobserved coupling spoof both? The signal transformation itself is a new resource whose accuracy and side effects need an independent test.
