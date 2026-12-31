# CLOSED · Raw contrast on an occupied continuum

## Record check

[622-1](../phase-622-adaptive-bell-acquisition/FINAL-MEMO.md) reopens with occupied detector leads. [Search limits](bibliography/README.md). The correlated bath control and downstream loading instrument were chosen after design. [Exact checks](checks/bath.py) and [receipt](experiments/bath.txt) concern rational tolerances only.

## OBC1 · PROVED · Exact count law

Use the four separate rail leads of [617](../phase-617-chiral-reversal/FINAL-MEMO.md) with a common normalized positive-frequency incident pulse f. Each party has exactly one electron across its two f modes, with arbitrary joint rail state. Let the orthogonal field be independent of the incident register. At each party the two analyzed gates before rail rotation have annihilators

    c_j=√T a_j + √(1−T) b_j,

with a the pulse operators, b the orthogonal normalized residuals, phases absorbed into the definitions, T the common squared overlap. Independent vacuum detection loss has transmission η. For a filled negative-frequency sea with projection P₋, T=|⟨f,g⟩|² for normalized gate g and q=‖P₋g‖²≤1−T. Each b has occupation q/(1−T) and the residuals on separate leads are independent. Take T<1 with the perfect limit by continuity. Put p=ηT, r=ηq.

Measure in any local rail basis. Given the ideal occupied output label, the probabilities of correct single, wrong single, empty and double counts are respectively

    (p+r)(1−r), r(1−p−r), (1−p−r)(1−r), (p+r)r.

Indeed the residual gauge-invariant quasifree covariance is scalar so independent occupation statistics persist under the rotation. For a definite input label the two output occupancies are independent Bernoulli draws with means p+r and r by the mode transformation and vacuum loss. The induced measurement is diagonal on the input label by invariance under its separate rail phases. Thus even for entangled inputs the joint table is the ideal Born table followed by these two independent local channels. No coherent-state decomposition of the signal is required.

Write d for the wrong-single probability and w=p+2d. With zero assigned to empty and double outcomes the local mean scales by p and the raw product by p², exactly as in vacuum at the same overlap. In contrast single-count probability is w and the conditional sign shrinks by p/w. A coincidence-conditioned product scales by (p/w)². No subtraction or coincidence filtering is justified in the Bell test.

## OBC2 · PROVED · Beyond Wick and a counterexample

With independent baths across parties the same structure holds for any two residual modes whose state is gauge invariant and invariant under rail U(2). Independence within each party is unnecessary. Separate phase symmetry again diagonalizes the effects and exchange symmetry reverses the single labels while preserving the empty and double probabilities. Write h for the joint residual occupation and b for either mean in any rotated basis. For a definite signal label, condition on residual occupations. In the occupied rail the detected mean is η[T+(1−T)n₁], in the empty rail η(1−T)n₂. Conditional products factor since the input is a number word. The double probability is therefore η²(1−T)[T b+(1−T)h]. Subtract it from each mean to recover both single probabilities, with empty given by normalization. In particular d≤η(1−T), and correct minus wrong remains p. This covers correlated non-Wick residual occupations within a station.

Even without interstation independence, if the bath is invariant under independent local rail rotations the raw product still scales by p². In the expansion of the two difference observables, terms with a single signal transfer at either site vanish by the fixed local particle numbers. Mixed signal and bath differences vanish by local balance. The remaining bath product vanishes by a rotation flipping one difference alone. Mere balance of both local marginals is weaker. For a shared fair classical bit placing one residual electron at each party in the same Z rail, both local states are rotationally invariant but the raw ZZ mean acquires an additive η²(1−T)². This is a bias example, not a Bell violation.

## OBC3 · CONDITIONAL · Charged pilot and raw test with a sharp sea

Assume a downstream loading model. The two-particle [618](../phase-618-collision-contrast/FINAL-MEMO.md) scattering occurs in separate initially empty source channels. Project both outgoing electrons onto positive frequencies and embed the accepted component in the signal bands above the receiving sea, leaving the remaining negative-frequency modes filled. Send any rejected component to a failure symbol with zero scores and no pilot coincidence. More precisely the success isometry wedges one positive-frequency electron per party into the empty positive sector over a fixed negative sea, and the complementary effect is identity minus the joint projection. This defines a trace-preserving instrument on the two-electron sector because the positive sector is empty. No global Fock vector for the sea is needed: use its fixed CAR state on the orthogonal negative subspace. The frequency projection is an ideal source assumption, not a finite-time sharp filter implemented by the detector. The infinite-strip reference is accepted surely. By contraction of trace distance the CCT3 finite-strip comparison still costs at most 1/2000 in record total variation, with failures included.

Take η=0.95, l=1/256², T≥1−l by CRV3 and identical fresh receiving seas. Use the [622](../phase-622-adaptive-bell-acquisition/FINAL-MEMO.md) schedule. In the infinite-strip comparison the probability of a given tag with coincidence is w²/2 since the partner bit is fair. Even after the strip penalty it exceeds 0.45. Conditional on that observed tag the true tag is wrong with probability d/w. Alice's equatorial phasor is shrunk by p/w, so the ideal unit phasor moves by at most 2d/w from tag mixing plus 2d/w from the shrinkage. The same argument applies with roles reversed. Bound this conservatively by 8l/p. Conditional strip TV contributes at most 8/900 to the phasor as in CCT3. Thus the total pilot disk radius with component tolerance 0.1 is bounded by

    (10/7)·0.1 + 8/900 + 8l/p < sin(0.16).

All other ABA2 estimates use unfiltered differences or products, hence OBC1 preserves their comparison means. The [receipt](experiments/bath.txt) verifies the guard, tag, alignment, Bell, phase and tail inequalities. With stationary inputs, private fresh test settings, trusted rotations and |θ−π|≤0.4, 50000 pilot pairs plus 50000 test pairs still give joint failure below 0.0001 for rejecting at 2.10 and estimating θ within 0.12 radians. The lower bound 2.30 is for the test population mean on good alignment. The conditional local false rejection bound remains exp(−15.625).

## OPEN

This result handles occupied readout. The source projection and separation from the interacting medium are material assumptions. For a collision occurring inside the sea, fixed local excitation number and independent residuals can fail. Determine whether an explicit many-body scattering law preserves the raw correlations or transfers a measurable fraction to particle-hole excitations.
