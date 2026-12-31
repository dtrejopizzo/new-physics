# CLOSED · Relative arrival implements the phase-arc score

## Record check

[518-1](../phase-518-energy-fibre-control/FINAL-MEMO.md) reopens for a finite-range interaction and a stronger passive comparator. [Search](bibliography/). Priority OPEN. The relative-time identity, range, tag tolerance and rail count are post-design. Keep EFC1, including one electron in each of two distinguishable rails, d=16 and Δ=2π/d, and write R for the reference spectral autocorrelation as in EFC3. Use inverse Fourier waves exp(ixt). All times are dimensionless in the same units as TPRX1.

## RATX1 · PROVED · The interaction is unnecessary for the EFC3 score

On each input rail separately take the canonical time POVM, defined by isometric Fourier embedding of the band followed by time multiplication and pullback. Thus no self-adjoint time conjugate to a semibounded generator is invoked. Take the product on the one-per-rail sector and retain only z=t₁−t₂. Its effects commute with simultaneous time translations by cancellation of the common shift. No origin of absolute time is required. The detector must still compare the two tags on a common scale.

Report φ=−Δz modulo 2π. For every positive integer k,

    E exp(ikφ) = exp(ikθ) (1−k/d)_+ R(kΔ).

Indeed the first factor is the Fourier overlap ∫ψ(x)conj(ψ(x−kΔ))dμ(x). Translating by whole cells aligns the sine profiles exactly, leaving d−k equal integrals of mass 1/d with relative phase exp(ikθ) for k<d and none otherwise. The second rail contributes the real overlap R. The carrier cancels. The law is a trigonometric polynomial density because all higher harmonics vanish and Fourier moments determine a probability on the circle. These are also exactly the harmonics of the EFC3 label readout, by expanding its Fourier seed over index pairs. Thus the **entire circular output law** agrees, not just the probability of one arc. The argument does not assert equality to the unrestricted optimum EFC2.

Consequently the ideal one-pair success exceeds .540332 with no coupling between the particles. This changes the interpretation of the phase-518 separation. EFC1 is a bound on elastic scattering followed by energy counting. Relative timing was expressly excluded. The EFC3 score cannot certify that interparticle energy transfer is necessary, or that the encoded phase is hidden from time measurements with an available launch standard.

## RATX2 · PROVED · Paid tolerance in delay and resolution

Allow the reference factor exp(iτy) with |τ|≤.1. This rotates the k-th harmonic by kΔτ up to sign, so the even arc integral uses cos(kΔτ). For an arc of radius fπ/d, 0<f≤1, the ideal guarantee becomes

    f/d + (2f/d²) Σ_{k=1}^{d−1} (d−k) sinc(fk/d) R(kΔ) cos(kΔτ).

All coefficients here are nonnegative. Both original mean times are zero: the piecewise constant spectral phases multiply real lobes vanishing at their boundaries, so each integral of amplitude times derivative is zero. Independence therefore gives

    E z² = d²/4 + 5/(γπ²) + τ² < 65.

Operate a relative coincidence timer only for |z|≤64 and give no credit for overflow. Require total error of the reported difference at most .05 within range. For example two correct synchronized rounding operations with step .05 suffice, or a relative timer with step .1. This is a bound on the difference, not an assumed independent Gaussian model. Since .05Δ=.1π/d, use f=.9 and subtract Pr(|z|>64)≤E z²/64². Assume correct pairing, independent survival .8 per electron and an identifiable erasure on loss, with uniform guessing on erasure as in EFC4. A trial marker for erasures is required, but need not supply an absolute phase. The [check](checks/arrival.py) and [receipt](experiments/arrival.txt) give success above .327607 versus at most .125 even for lossless EFC1. This is a conditional engineering budget. It assumes the canonical arrival response, not a measured device transfer.

## RATX3 · PROVED · A bounded energy-step implementation

Instead of measuring time, prepare a stationary degenerate label in the uniform superposition of n=−7,...,7. On label n shift signal energy by −nΔ and reference energy by +nΔ. In the Fourier representation this multiplies by exp(−inΔz). The maximum exchanged angular frequency is 7Δ. Choose the same carrier for all comparators above 6π/5+7Δ. A positive-energy unitary extension exists: at fixed total energy the possible first energies form a finite interval [0,E_total]. Translate modulo its length, with no wrap on the prepared support. This preserves the Lebesgue fibre measure, so defines a unitary direct integral commuting with total energy. It needs enlarged output bandwidth and coherent two-body control.

Use the randomized Fourier label measurement of EFC3 on 15 labels. Conditional on z it is circular convolution with the nonnegative density |Σ_n exp(in(−Δz−φ))|²/(2π·15). Thus the arc formula with f=1 acquires factors (1−k/15)_+. This is a classical randomization of the ideal relative-time result. The energy-shift extension need not implement the same operation outside the prepared bands.

## RATX4 · CONDITIONAL · Stationary chiral scattering with finite range

A distinct effective model realizes the multiplication inside a finite collision region. Assume two equal-velocity right-moving rails with exactly linear dispersion on the full envelope line, one particle per rail, velocity and ℏ one. In the comoving spatial coordinates X=(x₁+x₂)/2 and z=x₁−x₂, free generator −i∂_X is self-adjoint on the L² functions with weak X derivative in L². Use the same Fourier sign and orient the delay coordinate accordingly. For interaction length W>0 use

    g(X)=(1+cos(2πX/W))/W on |X|≤W/2, zero outside,
    b(z)=1 on |z|≤64, decreasing linearly to zero at |z|=128,
    V_n(X,z)=g(X)b(z)[C+nΔz],   C=7Δ·128.

This is a static, nonnegative, label-dependent two-body potential with sup norm ≤4C/W, X slope ≤4πC/W² and almost-everywhere z slope ≤(2/W)(2C/64+7Δ). Bounded real perturbation preserves the free domain. Along each characteristic z is fixed and X increases at unit speed. Integration gives the scattering multiplier exp(−ib(z)[C+nΔz]) since ∫g=1. The infinite scattering limit holds strongly by pointwise convergence of the path integrals and dominated convergence. The n-independent phase cancels in the label distribution. At |z|≤64 this gives precisely RATX3. Outside, probabilities change by at most the input tail because tracing out positions makes label probabilities a mixture over z. There is no square-root tail penalty for this readout.

With the same launch and survival assumptions as RATX2, the certified success is above .278961. The receipt gives lower millionths for success and excess over EFC1. The calculation uses the plateau overlap bound from EFC3, a lower sine polynomial through degree seven, and cos u≥1−u²/2. The Hamiltonian is a specified effective model, not a derivation from Coulomb screening. Its unbounded linear envelope spectrum is essential to the characteristic solution. RATX3 gives positive-energy kinematics, not a proof that the truncated potential obeys that kinematics in a semibounded channel. Neither construction certifies available rail-dependent coupling, finite preparation overhead, or compatibility with a populated Fermi sea.

## OPEN

Can total-energy control outperform the optimal postprocessing of relative time itself on the same task? A diagonal relative-coordinate coupling followed only by label readout cannot: its output given z is a classical probability kernel independent of θ. A stronger comparison needs a response that preserves coherence between distinct relative coordinates.

