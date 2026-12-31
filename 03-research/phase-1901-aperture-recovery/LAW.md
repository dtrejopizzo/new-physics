# One aperture, two distinct equality tests
## Record check
[Design](DESIGN.md), [screen](bibliography/), [loss flags](../phase-1814-loss-flags/FINAL-MEMO.md), [disk](../phase-1819-shared-disk/FINAL-MEMO.md), [finite recovery](../phase-071-recovery-risk/FINAL-MEMO.md), [local split](../phase-1831-hybrid-saturation/SATURATION.md). Extend the directional readout to a single phase-independent record. Use natural logs and half trace norm. The center reference is faithful on the logical support. The aperture is a channel, without presuming support compression is an inclusion.

## AR1901A · PROVED · Common experiment
Take two disjoint m-electron determinants on 2m rails as in LF1814A with identical positive compact-band packets, vacuum loss and known transmission η per electron. Write p=η^m, 0<p<1. In the incoming two-dimensional span prepare

    ρ_θ=(I+θ₁X+θ₂Y)/2,    ||θ||≤1.

The full accessible output is pρ_θ ⊕ (1−p)τ up to identification of the intact code. Indeed every nonempty loss pattern leaves orthogonal lost states for opposite branches, and the incident diagonal weights are fixed. The lost block τ is parameter independent. It can depend on input populations outside this disk. Reading charge first leaves these states unchanged. Any record can thus be refined by the flag.

For radius r, the incoming relative entropy to the center is

    H(r)=[(1+r) log(1+r)+(1−r) log(1−r)]/2,

by the two eigenvalues, with zero times log zero defined by continuity. Full output retains pH(r). A flag and one coherent qubit suffice. Reconstruct by returning the intact state or the center on loss. This is the center Petz decoder on the disk: on the intact block the reference scaling cancels p, and applying the recovery to the output reference forces the remaining weighted contribution to be (1−p)I/2. Thus worst recovery error is (1−p)r/2. It is optimal even without requiring reference preservation since opposite inputs have distance r and accessible distance pr. Triangle inequality and contractivity give twice the error at least (1−p)r.

## AR1901B · PROVED · Sharp entropy retention and equality
Consider one classical measurement before phase disclosure. For each fixed 0<r≤1 maximize the minimum over directions u of output relative entropy between ru and zero. The exact value is

    p J(r),    J(r)=1−s+log((1+s)/2),    s=√(1−r²).

On the intact qubit write an arbitrary POVM as (I+v·σ) dμ with μ the center probability and ||v||≤1, ∫v dμ=0. This density follows by taking matrix entries relative to half the trace measure. Put a=(v₁,v₂). The likelihood ratio is 1+r u·a. Averaging its entropy over u uniform gives ∫J(r||a||) dμ. Indeed factor 1+r cos t=(1+s)|1+q exp(it)|²/2 with q=r/(1+s). The logarithm has mean log((1+s)/2) and first cosine coefficient 2q by the power series. Multiplying and averaging gives J. Continuity of the bounded function z log z handles r=1. Since J'(r)=r/(1+s)>0 in the interior, the minimum is bounded by J(r), with equality requiring equatorial unit vectors almost surely. The lost flag contributes zero. Forgetting the flag cannot improve relative entropy by convexity.

Equality also requires constant directional entropy. For an equatorial measure its nonconstant harmonics are multiplied by the cosine coefficients of (1+r cos t) log(1+r cos t). For k≥2 these are

    2(−1)^k q^k [1/(k−1)−q²/(k+1)] / [k(1+q²)].

This follows by multiplying the log series by 1+r cos t, with endpoint coefficients by dominated convergence of the product. None vanish. The first harmonic of μ already vanishes by normalization. Hence all nonconstant Fourier moments of the direction measure vanish, forcing uniformity by trigonometric polynomial density. Conversely uniformity suffices. For an unrefined record equality also requires that forgetting the flag preserve the likelihood ratios for all directions, by strict convexity. This is equivalent here to separating intact and loss up to null sets: two independent directions already preclude equal likelihood with loss on an equatorial unit vector. In particular a finite classical alphabet cannot attain the optimum at positive radius.

## AR1901C · PROVED · Recovery and implementation
For any classical record and state decoder, refine by the flag and let b be the equatorial part of the returned Bloch vector for each intact outcome. The reconstructed equatorial vector has the affine form c+p B θ with B=∫b aᵀ dμ. Since tr B≤1, averaging the radial component of the error over u bounds worst trace distance from below by

    r(1−p/2)/2.

Indeed trace distance is half the Euclidean Bloch error and dominates half its signed radial projection. Equality for r>0 requires b=a of length one almost surely by equality of the trace bound. Then c=0 for constant radial error by comparing opposite directions, B=I/2 by isotropy of the quadratic form, and the output vertical component must vanish by equality of projection. These conditions suffice.

The uniform record in B meets them with the center Petz decoder: for a classical measurement on a maximally mixed input the posterior state is the effect normalized by its trace. The intact outputs return the corresponding equatorial states. Coarse-grain all losses to one flag, whose posterior is the center. This common encoder and decoder attain both bounds simultaneously at all radii. The same recovery error is minimax on the entire disk of radius r since it grows linearly.

To implement the record in the ideal rail model, choose a uniform equatorial axis modulo π independently of the packet, retain that setting, mix each corresponding rail pair on a balanced splitter and count all 2m outputs. One relative input phase selects the axis. The product of the m output signs on intact trials measures that logical axis by LF1814A, up to a fixed ordering sign. The setting and sign give the full uniform circle. This assumes continuous settings, perfect counting after the stated loss and an abstract decoder permitted to prepare a logical state. It does not price that preparation or imply a filled-sea implementation.

## AR1901D · NO-GO · Fisher and recovery equality do not fix finite entropy
Picking X or Y with equal probability and retaining the choice also has B=I/2 and attains the same recovery bound. Both records have center Fisher matrix p I/2 by the second moment of a. Yet the four-point record fails B at every positive radius. At the center the two Pauli score variances are one and the symmetric cross term is zero. The preparation trace two splits into 2(1−p) restriction loss, zero accessible modular excess on the intact tracial block, p additional classical sharing loss and p retained Fisher trace. With a coherent qubit the sharing loss vanishes. Equivalently the expansions H(r)=r²/2+O(r⁴), J(r)=r²/4+O(r⁴) follow from the derivatives near zero. This exhibits in one experiment why equality of local and recovery tests cannot replace the finite-amplitude entropy test.
