# A common record for a spin test and continuum orbital inversion
## Record check
Reopen [diagonal obstruction](../phase-2288-spin-field-tomography/LAW.md) by coherent delays. Use [threshold result](../phase-2291-binary-spin-counts/LAW.md) without the optional [dark process](../phase-2292-private-port-routing/LAW.md). See [screen](bibliography/). The finite-sample obstruction was added after deriving inversion.

## DS2293A · CONDITIONAL · Interface
Two rails, each with orbital space L²(0,T) extended by zero and spin C². For tomography assume repeated identical preparations with exactly one electron per rail, arbitrary mixed joint spin and orbital state, and independent uniform survival η>0 before readout. The orbital target K is the spin partial trace with trace one. No background subtraction. Use the private linked calibrated settings of BS2291A. Independently per rail and trial draw delay d uniformly in (0,T) and phase u uniformly from {1,i,−1,−i}. Record time t in (0,2T), port b=±1 and spin after the spin-blind map

    (V f)_b(t) = [f(t)+b u f(t−d)]/2.

Assume ideal passive splitting with vacuum ancillas, no false counts, and complete collection through the delayed tail. Per rail this doubles the spin ports and requires time tags. No strict positive-frequency assumption.

## DS2293B · PROVED · Witness without orbital postselection
Summing squared norms over b cancels cross terms and integrates to the input norm. For any spin projector P, V commutes through P, hence V* P V=P with output identity on time and path. In each antisymmetric n-particle sector the event of no click in a specified set of spin ports (both paths included) is the restriction of the tensor power of the complementary spin projector. Pullback gives the identical input event. This holds jointly over rails and extends by direct sum, including vacuum and indefinite charges. Inclusion-exclusion gives all threshold patterns. Thus the calibrated BS2291 test retains its null law even outside the tomography promise. No trial is discarded for that test. For a fixed ideal Bell spin factor the entire benchmark power survives arbitrary orbital mixing.

## DS2293C · PROVED · Full orbital identifiability
Sum over spin. For a pure orbital f, the signed density summed over b equals Re(conj(u) f(t) conj(f(t−d))). Multiplication by 2u and averaging phases returns f(t) conj(f(t−d)), while 2 conj(u) gives the reverse. The identity extends by polarization to off-diagonal rank-one operators. On a coincidence multiply the two rail weights 2b u or 2b conj(u), chosen separately. The resulting conditional complex density at fixed delays, averaged over phases and ports, is

    η² K(x₁,x₂ ; y₁,y₂),

where (x_j,y_j)=(t_j,t_j−d_j) or its reverse respectively. This follows on product matrix units by tensoring. Finite sums of product vectors approximate every vector in norm and hence their rank-one operators approximate in trace norm. Spectral truncation then covers all states. Measurement laws converge in total variation by trace duality, and kernels converge in L² by Hilbert-Schmidt domination, hence in L¹ on this finite domain. Each orientation has unit absolute Jacobian from times and delays to kernel coordinates. Thus the integrated identity passes to the limit without pointwise diagonal evaluation. Four orientations cover the cube up to null sets. The coincidence rate gives η². Equal record laws therefore imply equal orbital states, even with spin entanglement. No assertion of full spin-orbital tomography follows.

## DS2293D · PROVED · Bounded functionals
For bounded measurable g on the four-coordinate cube, on coincidences sum the four oriented weights times g at their coordinates (zero outside), multiplied by T². Given coincidence this has expectation ∫g K by C and modulus at most 16 T² ||g||∞. Conditional on m positive coincidence samples from independent trials, their average has mean-square error at most 256 T⁴ ||g||∞²/m by independence. Zero coincidences supply no estimate. This estimation conditioning never enters B. This bound prices neither timing blur nor a growing basis.

## DS2293E · NO-GO · Short delay
If all first-rail delays are at most D<T, take normalized smooth packets a,b in disjoint intervals separated by more than D. The states (a±b)/√2 with common second orbital and Bell spin are orthogonal. No output time receives both packet contributions, so even the fine laws agree, including under adaptive choices within the cap. In particular time-only spin detection fails.

## DS2293F · PROVED · Finite arithmetic check
The [control](checks/control.py) exhausts matrix units of a two-time rail for the signed extraction and coarsening identities using integer pairs for complex arithmetic. It checks coefficients only. The continuum proof is B–C.

## DS2293G · NO-GO · No uniform trace recovery
For the uniform schedule of A take equal-width intervals of length w<T/4 centered at T/4 and 3T/4. Distinguishing E's signs requires a first delay within w of T/2. With probability (1−2w/T)^n no such delay occurs in n trials and the conditional laws coincide. For loss half trace norm, the two targets are distance one. The triangle inequality gives maximum expected error at least (1−2w/T)^n/2. Letting w shrink gives a minimax lower bound 1/2 at every finite n. Smooth packets individually have finite derivative norm but there is no common bound. The obstruction holds with ideal survival and a successful spin witness.

## DS2293H · OPEN · Next dependence
Determine sharp rates under a common derivative budget with causal timing resolution. Strict band limitation cannot simply be imposed on zero-extended compact packets, whose Fourier transforms are entire by differentiation under the integral and vanish identically if zero on an open band. A positive-energy source requires an explicit aperture channel.

## DS2293I · PROVED · Adaptive strengthening after initial analysis
Even arbitrary adaptive delay and phase choices in A have minimax half-trace risk exactly one at every finite n for density-valued estimators. Use M disjoint smooth normalized first-rail packets with independent uniform random signs and amplitude 1/√M each, common second orbital and fixed Bell spin. At a given detected time the first-rail amplitude uses only the packets at t and t−d. A missing first electron gives sign-independent data under uniform loss. Thus for a fixed transcript (including private randomness) the likelihood is a product involving at most 2n distinct signs. Adaptation adds no sign dependence once past observations are fixed. All untouched signs remain independent fair given that transcript. The posterior mean target has a touched block of trace at most 2n/M and an untouched diagonal block with entries 1/M, with zero cross terms. Its operator norm is at most max(2n,1)/M. For a pure target the projector onto it lower bounds trace distance by one minus overlap, by the variational formula. Hence every estimator has Bayes risk at least 1−max(2n,1)/M. Send M to infinity and use the trivial upper bound. This argument requires the two-path time readout, not an arbitrary collective receiver.

Quantitative consequence. Take normalized Dirichlet ground sines on M equal cells extended by zero. They lie in H¹₀ and every signed superposition above has first-rail derivative norm πM/T by disjoint support. With budget B on that norm and M=floor(BT/π)≥1 the same lower bound applies. This is a necessary cost only.
