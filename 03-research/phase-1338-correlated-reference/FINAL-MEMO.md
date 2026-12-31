# CLOSED · The cost of discarding a correlated orbital

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use [CF1337](../phase-1337-correlation-frontier/FINAL-MEMO.md) throughout, including units, domains, normal law and parameter box. The allocation was selected after bounding the variances.

## CR1338A · PROVED · Collective information with nuisance spread

Write ρ for the line state with covariance vI+cJ. Use D=(XP+PX)/2 and H=(X²+P²)/2 on Schwartz space. Define self-adjoint D by splitting the half-lines, taking y=log|x| and mapping f to exp(y/2)f(±exp y) on each copy. D becomes momentum on the direct sum of first Sobolev domains. Smooth functions compactly supported away from zero are a core by this map. H has the Hermite domain with square summable coefficients weighted by n+1/2. Both means are c and v respectively.

Set A=v²+c²+1/4, B=2vc, C=v²+c²−1/4. For Jordan multiplication T∘ρ=(Tρ+ρT)/2,

(D−c)∘ρ=A ∂cρ+B ∂vρ,
(H−v)∘ρ=B ∂cρ+C ∂vρ.

Indeed the Fourier transform in separation z of the kernel ρ(x+z/2,x−z/2), with phase exp(−ipz) and measure dz/(2π), is the normal density W of covariance vI+cJ by the displaced vacuum integral. Left multiplication by X,P acts as x+i∂p/2,p−i∂x/2 and right multiplication reverses derivative signs. Thus Jordan products act as xp+∂x∂p/4 and (x²+p²)/2−(∂x²+∂p²)/8. Use ∂cW=∂x∂pW and ∂vW=ΔW/2 by Fourier transformation. Applying xW=−v∂xW−c∂pW and its exchanged version twice gives the identities by inversion. These kernels are Schwartz, hence trace class even after polynomial operations (Hermite coefficients decay faster than any power by repeated oscillator application). Parameter derivatives converge in trace norm also by differentiating the classical mixing density in L¹. Pairing against D,H gives real centered Gram matrix G with rows (A,B),(B,C), positive definite since AC−B²=(v²−c²)²−1/16>0.

For direction u in (c,v), the logarithmic derivative L is the combination of centered D,H with coefficients G inverse times u. Only its action on smooth vectors is needed. On n independent copies sum these operators to obtain the derivative in Jordan form, with squared state norm n uᵀG⁻¹u. For a POVM event E, the probability derivative is the real Hilbert–Schmidt pairing of √E√ρ_n and √E L_total√ρ_n. These products exist by the finite quadratic moments, equivalently by summing over the nonzero eigenvectors of the smoothing density, which are Schwartz. Cauchy–Schwarz and summation bound every partition Fisher information by that norm. The bound passes to arbitrary records by simple-function density for the score (the derivative functional is bounded on L² by the partition bound). It includes adaptive or collective readout.

At fixed derivative dc=1 minimize over dv to obtain n/A at dv=B/A. Measuring D independently and averaging has variance A/n with mean c regardless of v. Along that least informative direction its score must reach n/A by Cauchy–Schwarz against the sample mean (moment differentiation follows from the Gaussian mixture with polynomial moments). Thus the bound for locally unbiased estimation with nuisance is sharp.

## CR1338B · PROVED · A finite risk bracket

At v=14 disclose v. The per-copy information bound is 1/(A−B²/C), at most 1/F where F=196.25−784/195.75. Apply the cosine-squared prior argument of CF1337C with n=100000. For general POVMs a common dominating measure is the output at c=0 by faithfulness (positive Gaussian mixture over all displacements spans the line by Fourier uniqueness). Trace norm differentiability yields L¹ derivatives, sufficient for integration by parts with clipped estimates. Thus unrestricted signal minimax squared risk lies between

1/(100000/F+10) and 197.25/100000.

The upper bound uses D. Even the ideal balanced Gaussian parent repeated 100000 times has strictly larger minimax risk than this upper bound. At v=14 its diagonalized variances are w±c with w=14.5, hence Fisher information per shot is at most (w²+1)/(w²−1)² by summing the two scalar scores. The same prior gives the strict comparison in the [check](checks/local.py). This comparison concerns repeated balanced outputs, not all Gaussian protocols.

## CR1338C · PROVED · A strict restriction loss on the continuum

In two orthogonal lanes with one electron each use the isometry f⊗g ↦ a₁*(f)a₂*(g)|0⟩ (inner products factor by CAR). Lane-local number-preserving one-body readouts thus act as tensor factors. Prepare independent centered orbitals of covariances 2I+cJ and I/2, then displace both by the same unobserved classical Gaussian vector with covariance (v−2)I independently per trial. All states exist by CF1337A. The first marginal is exactly ρ. The second alone carries no c at fixed v. Same-axis X-only or P-only joint laws are also blind. The shared fluctuations are a priced source assumption, not a filled-sea prediction.

Use two independent balanced parents of CF1337A in parallel, with independent stationary additive electronics noises d_j I+e_j J as in CF1337C. Subtract second record from first. Shared displacements cancel identically. The resulting centered normal has diagonal w=3.5+d₁+d₂≤4 and off-diagonal z=c+e₁+e₂. For blank trials replace both input orbitals by vacuum with the same common displacement, giving w₀≤2.5 and |z₀|≤0.5. Subtract blank empirical coordinate product from signal empirical coordinate product. The result is unbiased and has worst squared risk at most

(16+2.25)/62000 + (6.25+0.25)/38000 = 2193/4712000.

This is below one quarter of the collective signal lower bound. Both access classes have 100000 independent two-lane preparations available, including blanks, with at most 100000 signal copies. The restricted algebra discards lane two, and its oracle even replaces blanks by signal copies. The joint design uses 200000 electrons, two meters per trial and stationarity across calibration. Even granting the restricted oracle 200000 independent signal copies at equal electron count gives lower bound 1/(200000/F+10), more than twice the joint upper bound. This extra comparison allows the oracle twice the trial cap. Neither oracle receives two signals sharing the same displacement. No entanglement or Wick violation is needed for this inference gain.

## CR1338D · NO-GO · Independent reference

Replace the second displacement by an independent draw with identical marginal. At disclosed v=14 the reference is parameter independent. Any collective effect compresses to a signal effect by averaging its reference matrix elements in the reference eigenbasis with their probabilities. This preserves normalization and all output probabilities. The signal lower bound therefore survives. Even in the correlated experiment the record is a POVM on the undisplaced source orbital after averaging the common randomization and spectator. The comparison concerns access after randomization.

## OPEN

Derive or exclude this type of correlation from passive interacting chiral dynamics under energy, bandwidth and calibration constraints. The engineered classical displacement is not evidence of a fermionic background advantage, strict non-Gaussian witness or universal principle. All gates remain open.
