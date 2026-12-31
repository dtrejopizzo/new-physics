# Flagless sign experiments on both sides of restriction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1988](../phase-1988-periodic-weights/LAW.md), [1989 B](../phase-1989-matched-recovery/LAW.md), [1990 A](../phase-1990-irreducible-inclusion/LAW.md), [1992 D](../phase-1992-common-midpoint/LAW.md). Statistical equivalence means two-way label-independent normal channels. A flag is tested by its conditional statistics, not simply by its existence in an enlarged algebra.

## FS1993A · PROVED · A single thermal score, no routing variable
For fixed degree m≥2 take either of the matched weight sequences w from 1989B. On the visible product factor A write S_P=Σ w_i P_i, P=X,Y, with reference ω of bias b and λ as in 1988A. On a first hidden spin H use ρ=(I+bZ)/2. With Ω=ω⊗ρ and a=3/4, c=1/4 set

    T_P=c S_P⊗I + a I⊗P,
    μ_{Pσ}=Ω+σλ Ω({T_P,·})/2,
    ν_{Pσ}=ω+σλ c ω({S_P,·})/2.

Signs σ and questions P are independent fair labels. These are the full and restricted experiments for A⊗I ⊂ A⊗M₂. Both have common sign midpoint and are faithful by the positive mixture bound in 1988. There is no preannounced flag. The hidden spin has nonzero sign contrast for both questions and contributes to the same linear score as the visible spins.

For an irreducible realization append a tracial infinite chain to H and use the fixed algebra of simultaneous Z parity on H and this chain, keeping A accessible. The proof of 1990A only uses the ambient algebra for irreducibility. A single spin with faithful density ρ instead of normalized trace does not change that algebra. The odd hidden perturbation restricts to zero and the other terms restrict to ν times a fixed ancillary state. Supplying or ignoring the ancillary states gives equivalence to the smaller pair above, on each level. We prove rigidity on these smaller realizations.

## FS1993B · PROVED · Matching and operational separation
The full scores have weights (a,c w₁,c w₂,...) with junction ratio ≤1/3. Thus 1988 applies to them directly. Restricted scores use the original sequences and amplitude cλ. Both full and restricted Shannon powers have the same quartic coefficient within each experiment, positive for the dyadic tail and negative for the periodic tail. The upper and lower envelopes are compared at weak b after the memory limit. Conditional on the profile, no fixed-b equality of full and restricted powers follows from the expansion.

For both profiles all full and restricted score words through m have equal expectations at the corresponding references and signal states by 1989B, since the new prefix is common. Both score pairs generate their whole respective factors by 1988B. The matched visible Gram data and the full Gram data are distinct from each other but agree across profiles. Appending ρ is the reference Petz recovery (the reference-preserving product expectation). The difference between target and recovered state is σλ a ω⊗P/2 as a predual density on the last factor. Its half norm is exactly λa/2 for every label. This error is matched. We do not infer matching of all finite-signal entropy drops or optimal recovery errors.

## FS1993C · PROVED · Nondisturbance rigidity
Let Φ be a normal unital completely positive map on either minimal algebra fixing all labelled states in the Heisenberg sense. It preserves the faithful reference s and both tangent functionals. On self-adjoint elements use the real inner product s({U,V})/2. Schwarz and stationarity make Φ contractive. For either score T, preservation gives ⟨T,Φ(T)⟩=||T||², hence Φ(T)=T by contraction and faithfulness. The positive difference Φ(T²)−T² has zero reference mean and vanishes. In a Stinespring representation this equality means π(T)V=VT for the dilation isometry V, so T multiplies through Φ on both sides. Normality and generation give Φ=id.

Consequently each event map of an instrument whose total channel preserves the experiment is a scalar multiple of identity. Indeed 0≤Ψ≤id in completely positive order gives 0≤Ψ(E)≤E for every projection E, so Ψ(E)=EΨ(I)=Ψ(I)E by splitting I into E and its complement. Factoriality makes Ψ(I) scalar and spectral approximation finishes the proof. In particular a label-independent coin is possible, but it cannot select a less informative conditional experiment in an equivalent flagged representation.

## FS1993D · NO-GO · Independent and classically routed product simulations
For a fixed P the full opposite-sign distance is at least λa by testing I⊗P. The restricted distance is at most λc, since the Jordan functional of S_P has norm at most one. By contractivity and the triangle inequality the mean and worst recovery distances are each at least λ(a−c)/2. This is positive even for recovery given the question but not the sign. The two accessible probes in 1992D have mean σλc Σ w_i² at their own question and zero at the other. Thus the common-midpoint product obstruction applies: exact independent side states would all coincide and would give exact recovery, a contradiction. The same proof bounds simultaneous per-label approximation error below by λ(a−c)/[8(1+1/s₀)] with s₀=λc Σ w_i².

Now suppose a finite or countable shared classical flag yields a statistically equivalent pair of experiments with each full branch χ_{i,j}⊗η_{i,j} and its restricted branch χ_{i,j}, for label i and flag j. On either level compose the forward simulation, reading the flag, and the reverse simulation. The total channel preserves the original labelled states. By C each event map is a scalar identity. Every positive-probability branch therefore has label-independent probability and by normalization gives a two-way equivalence at that level: the forward branch has constant trace on all inputs and the reverse channel accepts the fixed flag. Choose a common positive-probability branch. It contradicts the independent product obstruction. This rules out the classical routing of 1992 even allowing arbitrary quantum side systems and arbitrary independent simulations of the two levels. No extension to diffuse flags via pointwise disintegration is assumed.

## FS1993E · PROVED · Petz is strictly improvable
After appending ρ apply U(t)=exp(tK) with K=h* f−f* h, where h=e01 on H and f=e01 on visible site 1. This preserves the reference by excitation conservation. Let D(t) be the trace distance to a labelled target after this recovery. Then

    D(0)=λa/2,      D'(0)=−λ c b w₁/2 < 0.

Indeed at zero the signed difference has unique self-adjoint norming contraction σ I⊗P. Its positive and negative parts are faithful on the two spectral corners, so any maximizing contraction must equal ±I there and have zero off-diagonal entries by positivity of I±contraction. The directional derivative of the norm is therefore evaluation at this unique maximizer: take maximizing contractions at nearby t, pass to weak-star cluster points by compactness and sandwich the difference quotients using the zero-time maximizer. The orbit is norm differentiable in the predual since K is bounded. In the Heisenberg picture [h,K]=Z_H f, hence [P_H,K]=Z_H P₁. Its appended-state expectation is b σ λ c w₁. Subtract the recovered derivative and divide by two. The same sufficiently small positive time improves all four errors and is reference preserving. This is a bound on an attainable recovery, not its global optimum.

The full signals themselves are separable mixtures of a perturbation on one or the other factor by linearity and a+c=1. The unobserved mixture decomposition is not an accessible nondisturbing flag by C–D. These results concern statistical routing, not a certification of entanglement or an interacting electronic Hamiltonian.

## FS1993F · NUMERICAL · Controls
[Exact checks](checks/control.py) verify the exchange sign, thermal stationarity, trace gaps and constants. [Output](experiments/control.txt). No finite test establishes the factor argument.

## FS1993G · NO-GO · Diffuse classical routing
This post-design extension handles ordinary measurable ensembles of normal states with a shared classical flag, including diffuse laws. Assume the direct-integral predual norm is the integral of the fiber norms, as for measurable fields with separable preduals. No pointwise channel disintegration is needed.

On each level the forward simulation followed by an event filter and the reverse channel is a scalar identity by C. Thus the flag law π is common to all labels and is the same on both levels by the shared-flag requirement. For every real rational linear combination x of labelled states let x_j denote the corresponding combination of normalized conditional states at flag j on that level. For every measurable event E, reverse contractivity gives

    π(E)||x|| ≤ ∫_E ||x_j|| dπ(j).

On the entire space equality holds by forward contractivity. Therefore ||x_j||=||x|| almost everywhere. A countable intersection and continuity give this for all real combinations simultaneously on both levels. In particular both midpoint relations hold fiberwise. On the restricted side the signed differences d_X,d_Y (half the opposite-sign differences) stay linearly independent since the original probes separate them. Together with the midpoint they form three independent real functionals by normalization. There exist bounded self-adjoint tests dual to these three functionals: the evaluation map has full rank since any annihilating coefficient vector would give a zero linear combination.

In any such fiber the full midpoint relation for χ_i⊗η_i, tested against the two restricted dual sign tests tensor arbitrary side observables, forces η_{P,+}=η_{P,−} for each P. Taking the side marginal gives equality across P as well. Tensoring with a fixed state preserves predual distance, so the two fiber opposite-sign distances coincide. Their original values differ by at least λ(a−c), contradicting the norm identities. Thus no shared measurable classical routing into independent product extensions works under these hypotheses. This conclusion does not cover a flag that is itself erased.
