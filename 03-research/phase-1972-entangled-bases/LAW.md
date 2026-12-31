# A parity converse for extensively entangled instruments
## Record check
[Design](DESIGN.md), [1969 A](../phase-1969-orbit-converse/LAW.md), [1970](../phase-1970-suffix-tilt/LAW.md), [1971](../phase-1971-coherent-blocks/LAW.md), [screen](bibliography/). The parity extension was identified after design. There is no common diagonalization assumption.

## EB1972A · PROVED · Statement
Use the thermal pair of 1969, including λ/p≤1/8 and 12Rλ≤1. Let q=q₀ of 1970, h=h₂(q), K(q)≤2. A normal encoder takes any finite prefix of m qubits into a standard Borel label and d levels. Assume that label effect densities E_l on the input have rank ≤d almost everywhere and commute with the Z parity of each block in a common partition into consecutive blocks of length at most w=o(log₂ d). All integrals over l use a dominating probability, for instance the trace label law. Thus ∫E_l=I. It suffices to have a refinement with these properties. The effects may be noncommuting and entangled across blocks. All subsequent processing is unrestricted.

For every such sequence the limsup of −log₂(g)/log₂ d is at most 2/h, where g is its mean Shannon deficit in nats. This is sharp because the diagonal strategies of 1970 attain the power, taking singleton blocks. In particular arbitrary rotations within fixed excitation sectors in each block before diagonal filtering do not improve it. The result concerns the stated refined effects, not all instruments that conserve only total energy.

## EB1972B · PROVED · Integrated commutator budget
Write ρ for the p-product density on the prefix and S_P for the truncated dyadic score (without c), P=X or Y. Then

    ∫ ||√ρ [E_l,S_P] √ρ||₁ dl ≤ C√g,

where C depends only on the fixed signal and temperature. Indeed [1969 A](../phase-1969-orbit-converse/LAW.md) gives stored Hermitian operators L_P with column error at most 14√g/(λ(1−419/517)). For finite prefix storage the same bound holds with the truncated scores. To see this, expand the squared error as the stored second moment minus the two cross terms plus the input second moment. The cross terms with the discarded tail vanish by product centering, and the removed tail variance is nonnegative.

For clarity write the encoder as a measurable field of Kraus columns W_l from prefix to stored levels tensored with an environment, W_l*W_l=E_l. Such columns follow by taking the positive square root of the finite Choi density with respect to the trace label law (positivity and finite dimensionality give absolute continuity). Let D_l=L_P(l)W_l−W_l S_P with the environment identity implicit. The squared Hilbert–Schmidt norms of D_l√ρ integrate to at most the squared error bound. Since [E_l,S_P]=D_l*W_l−W_l*D_l, trace Hölder and Cauchy–Schwarz prove the claim using ∫||W_l√ρ||₂²=1.

For a block B the same estimate holds with S_{P,B} only: subtract the parity conjugate of the commutator and divide by two. Both ρ and E_l commute with that parity. This is the only use of parity.

## EB1972C · PROVED · Local erasure under a thermal tilt
Suppose along a sequence that N is a block boundary, log₂ d≤(1−ε)Nh and g≤2^{−(2+δ)N} for fixed ε,δ>0, with N comparable to log d. Extend a shorter prefix as needed by reading additional sites in the energy basis with singleton blocks and ignoring these labels in the original decoder. This preserves the rank condition.

Fix B=[a+1,a+s] inside the first N sites. Define σ as the product of p on the first a sites, normalized trace on B, q on sites a+s+1 through N and p beyond N. Write ||F||_σ=||√σ F √σ||₁. Let Π project on the latter tilted segment where its likelihood ratio to p is at most 2^((N−a−s)K(q)+δN/2). As in 1970C the excluded σ-mass τ is exponentially small uniformly in a,s by a bounded-increment exponential moment bound. On Π we have

    Πσ ≤ ρ (2p)^(−s) 2^((N−a−s)K(q)+δN/2).

For an L¹ error of size √g, this full likelihood factor would be too expensive. Instead apply the factor to the squared column error before trace Hölder. Specifically in the proof of B restrict both outside legs to Π√σ and use D_l for the full score. The integral of ||D_l Π√σ||₂² is bounded by the displayed factor times C²g, while the W_l factor costs at most one. Parity extraction still works on the restricted legs. Thus for H_P=2^a S_{P,B} with ||H_P||≤1,

    ∫ ||Π [E_l,H_P] Π||_σ dl
      ≤ C' 2^a (2p)^(−s/2) 2^((N−a−s)K(q)/2+δN/4) √g.

This is exponentially small since K(q)≤2 and s=o(N). For the remaining legs H_P commutes with Π and σ. For any two complementary projection legs the integrated norm of Π E_l (I−Π) in this metric is at most √τ by factoring through √E_l and integrating. The excluded diagonal costs τ. Hence returning to the full commutator adds at most 4√τ+2τ, still exponentially small.

Let R_B^0 replace the block by identity times normalized partial trace. Dephasing first in the H_X basis and then the H_Y basis implements R_B^0 since the two product bases are mutually unbiased, including when the coefficients are matrices on all other sites. Each H_P has distinct eigenvalues spaced by 2^(1−s), so its dephasing is conjugation averaged over times from zero to π2^s. These unitaries commute with σ. Integrating the derivative of the conjugation and using the triangle inequality bounds ∫||E_l−R_B^0 E_l||_σ dl by π2^s times the sum of the two integrated commutator bounds. The second dephasing is contractive and one can telescope the composition using errors of the original E_l. The subexponential multiplier preserves exponential decay.

## EB1972D · PROVED · Rank replaces support
Write R_B^p for the analogous replacement using the p-state instead of trace. Let σ' equal σ with q in place of the tracial block. Since R_B^p fixes block-independent operators, for F=E_l−R_B^0 E_l we have

    ||E_l−R_B^p E_l||_{σ'} ≤ 2·2^s ||F||_σ.

Indeed changing the tracial block to either p or q costs at most 2^s by two-sided multiplication. Partial trace after weighting with p contracts trace norm on Hermitian matrices, and tensoring the identity on the output block contributes unit mass in the q metric.

Let ν be q on the first N sites and p beyond N. Telescope the product of the commuting R_B^p over these blocks from left to right. For the difference on block B the preceding blocks have been averaged with p, so by the same partial trace contraction its ν-norm is bounded by the σ'-norm just estimated. There are at most N terms. With F_l the p-average of E_l over the first N sites, C gives

    ∫ ||√ν E_l √ν − ρ_q^{⊗N} ⊗ (√ρ_tail F_l √ρ_tail)||₁ dl → 0.

Here ρ_q is the single-site q density and ρ_tail the product beyond N within the coded prefix. The first matrix has rank at most d. The second has at most a vanishing fraction of its trace on any rank d projection: for each eigenvalue of the tail factor the largest d prefix probabilities have sum at most the mass of d most likely q words. This mass tends to zero since log₂ d≤(1−ε)Nh by the typical word estimate of 1970D. Test on the complement of the first matrix's range and integrate. The tail traces integrate to one, contradicting convergence.

If a power above 2/h were possible on a subsequence, take the next block boundary at or above (1+η)log₂ d/h for sufficiently small fixed η>0. The excess is o(log d), permitting fixed ε,δ as required. This proves A. No measurement of an energy string from an arbitrary noncommuting label was presumed.

## EB1972E · PROVED · Scope test
On each adjacent pair use the energy basis at weights zero and two and the symmetric and antisymmetric combinations of 01 and 10 at weight one. The product projective label measurement has rank-one effects and preserves each pair parity. The all-symmetric weight-one outcome has nonzero off-diagonal entries between words differing on every site of the paired prefix. Therefore no sublinear exceptional mask as in 1971 suffices for that effect, even after positive refinement since it has rank one. Conversely an X basis word projector fails to commute with any nonempty block Z parity. This confirms the remaining hypothesis is substantive. The scope example makes no claim of optimal performance.

## EB1972F · NUMERICAL · Controls
[Checks](checks/control.py) verify the parity projection, complementary basis averaging and rank obstruction on small rational cases. No numerical extrapolation supplies the exponent.

For the distinction between total and block parity take the rank-one projector onto the normalized sum of the vacuum and a word excited at exactly two sites in distinct blocks. The total parity is fixed but either affected block parity changes the relative sign. Thus total conservation alone does not license the extraction in B.
