# CLOSED · Robustness to adaptive shaping of independent emitters

## Record check

[377-1](../phase-377-causal-emission/FINAL-MEMO.md) reopens after the freely programmable counterexample. [Search](bibliography/). Priority OPEN. This is a specified control class, not a claim that all dots obey the phase bound. The pilot shrinkage was chosen after inspecting the contrast of the real pulse. [Checks](checks/) use exact arithmetic.

## SPF1 · PROVED · Conjugation defect of the effective input

Use two independent scalar CME1 emitters with no interference before emission. In each trial and arm permit a normalized complex waveform b and release fraction 0<λ≤.01 for the unknown state. Phase is measured relative to the Fermi carrier. Allow arbitrary signed real envelopes multiplied pointwise by phases in an arc of total width α≤π/2. The arc center and all controls may differ between arms. There is no additional pulse bandwidth restriction on the comparator. The residual dot is inaccessible. Known calibration inputs may use stronger release but cannot carry the unknown state.

The exact adjoint action on the emitted mode is

    L* b(t) = b(t) [1−λ∫_t^end |b(v)|² dv/R(t)²] = (1−λ)b(t)/R(t)².

Hence x=L*b/√(1−λ) has unit norm by LL* and the same phase modulo sign. For an equilibrium bath F, complex conjugation J in time gives JFJ=I−F. The difference of occupations for x and Jx is bounded by √(1−|〈x,Jx〉|²): the difference of the two pure projectors has opposite eigenvalues of precisely this magnitude by trace and squared trace, and 0≤F≤I. Rotating the doubled phases to the arc midpoint gives |〈x,Jx〉|≥cos α by taking real parts. Thus

    |〈b,L F L* b〉−(1−λ)/2| ≤ (1−λ) sin(α)/2.

This holds for every temperature at the specified chemical potential. The overlap criterion itself can be used even for a pulse outside the arc. There is no dependence on how often the real envelope changes sign.

## SPF2 · PROVED · Adaptive hybrid lower bound

On the circle of radius r=.35 the two emitted modes have covariance with diagonals within sin(α)/2 of half filling by SPF1 and the memory contribution λ_i/2. The off-diagonal has modulus r√(λ₁λ₂), rotating with the unknown angle. All eigenvalues are within d=sin(α)/2+.01r of half filling. Its angular derivative has squared Hilbert–Schmidt norm 2r²λ₁λ₂. Whenever d<1/2, PSC1 bounds the angular information of one fresh pair by

    J₀ = 2r²(.01)²/(1/4−d²).

The zero-release case follows by dropping any absent signal mode. Channel-preserving count laws on separate fresh copies still depend only on radius, since each emitter intertwines its own constant phase rotation. Thus a radius oracle again supplies these marginal records. The comparator may select new emitter controls based on previous classical reports, retain the cropped signal modes, and process them jointly. It may not coherently control the source from its quantum memory or jointly recycle the discarded environmental ports.

For detail, the upper information budget adds even when quantum memory is retained. On a finite-dimensional state family ρ take the score norm sup_H [2 Tr ρ′H−Tr ρ H²] over Hermitian H. Diagonalization gives the symmetric information by completing squares (zero eigenvalue pairs have zero derivative there by two-sided positivity). It cannot increase under a fixed instrument including its classical label: the adjoint maps H² above the square of the mapped H, by inserting the orthogonal complement of the Kraus isometry range. On a block-labelled state the norm equals the classical information plus the mean conditional norm, by adding the scalar log-weight derivative to each centered block score. On independent products centered scores add and their variances add. Therefore at each classical branch appending a fresh chosen signal pair costs at most J₀, and processing cannot increase the resulting sum. Zero-weight branches have zero first derivative. This proves the budget N J₀ for finite classical trees with arbitrary finite quantum storage, including joint terminal POVMs by approximation of reports. The same proof integrates over classical outcomes with dominated differentiable likelihoods and conditional finite-dimensional states by replacing block sums by integrals (a countable dense set of Hermitian test matrices gives measurable pointwise suprema). No knowledge of the unknown phase enters the control law.

Applying HYA1's periodic score identity yields risk at least 1/(N J₀/r²+1/r²). With α≤π/4 and N=100000 this exceeds .0057 even granting the comparator perfect detection and all slots for unknown inputs. This is a sufficient arc, not a critical angle. At α=0 the same law is independent of the real pulse shape.

## SPF3 · PROVED · Real-only pilots and data

Retain the CME3 receiver and SWC1 precommitment assumptions. Both signal and pilot emissions now use the real s. Known pilots release .8 of the memory and hence contrast .4 at h by the exact overlap 1/2. Known slots are prepared separately with no access to the unknown parameter. The bath cancels in the difference of potential mean pilot records at a fixed slot. The real pilot remains inside the CME4 caps by using peak 4.26, derivative 970 and denominator .44. Detection still requires coherent processing including the complex h capture and two channel rotations. The phase constraint applies to emission only.

The raw pilot contrast divided by .4 is unbiased for the population gain. Combine one quarter of it with three quarters of the known interval midpoint .9275 and clip to [.90,.955]. Variance and squared bias before clipping sum to at most

    (2·.01582/.4)²/16 + (3·.0275/4)² < .0286².

Clipping does not increase squared error. SWC3 and CME3 then bound total squared risk by

    [.0002+.955(.00008+.0025)]/[49000(.90·.005)²]
       + .35²[(.0286+.00226)/.90]² < .00283.

This is below .49 times the certified SPF2 lower bound, with 2000 of 100000 trials spent on pilots. The contrast estimate uses substantial prior detector information. In particular the gain interval is not established by these pilots.

## Limits and next dependency

The comparison matches weak release of unknown inputs, not total energy optimized over arbitrary sources. A larger release on selected data trials is outside the hypothesis even at equal average release. The CME5 counterexample applies with unrestricted complex emission. Test pooled rather than per-shot release before drawing hardware conclusions. No microscopic lower bound on phase control, reset time or memory preparation has been proved.
