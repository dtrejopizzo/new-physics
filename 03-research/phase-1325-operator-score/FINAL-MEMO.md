# CLOSED · Operator comparison without the exchange gate

## Record check

[Coverage](bibliography/). RT1324A made a separate random exchange to obtain classical signs. We remove this operation and compare maps on the unmeasured source. All constants selected during analysis. DERIVED, priority OPEN.

## OS1325A · PROVED · A local criterion for collective bounds

Consider disjoint fixed-charge output registers and arbitrary finite quantum input registers. Call a map prepared from simple wedges if it is a finite sum σ ↦ tr(Hσ)|ψ〉〈ψ| with H positive and ψ a normalized Slater vector. No trace preservation is required. Let B_i and P_i both have this property. For constants b_i≥0 suppose

B_i*(|v〉〈v|) ≤ b_i P_i*(|v〉〈v|)

in input operator order for every output Slater v. Then for every joint Slater effect M on all output orbitals, compressed to the given local sectors,

(⊗ B_i)*(M) ≤ (∏ b_i)(⊗ P_i)*(M).

Indeed expand all factors except the first into their preparations. Contraction of a global wedge with the fixed other wedges leaves a simple wedge or zero after projection onto the first register, by successive one-orbital contractions followed by exterior projection. For each summand tensor the local inequality with the other positive input effects. Sum and iterate, now expanding the replaced factors via their P decompositions. The statement extends by positive sums to refined passive records of CT1320B. It holds on entangled inputs. The local criterion is necessary for such a guarantee over all lists including singletons. The proof requires no common input measurement for the different reports.

## OS1325B · PROVED · The exchange-free encoder

Keep the isolated arbitrary joint source on three-electron registers of EB1322. Omit the initial fair exchange in RT1324A. Keep the fifth-root dephasing, uniform permutation, private sign of mean .3, independent keys and cube-root frames. Allow an exogenous table of additive diagonal angle offsets of magnitude ≤.004 per orbital in each of the two science phase layers. At fixed slot these offsets may depend on the permutation but must be independent of the private mask, frame, sign and key. Apply the same independence to route faults. All other local assumptions of RT1324B remain. In the logical output frame the first diagonal offset moves through the ideal permutation as a diagonal, so the residual has the form D₂ F R F* D₁ with D₁,D₂ diagonal. Thus the complementary multiplier changes from one by at most .024+12·.004=.072. This bound includes both diagonal offsets in place of the earlier output drift.

Write D=20, A=111000 and B=000111. Let P be the key-averaged output channel. It measures the input occupation word and prepares a diagonal distribution with entries between (1−q)/D and 1/D+q, q=.0225. Indeed the fifth roots leave only the complementary AB coherence besides populations, and this coherence is removed by key averaging. For a fixed key z the reference channel Φ_z adds to P only entries

(Φ_z(σ))_{B_j,A_j} = (.3/D) z_j tr(T_j σ),

and adjoints for Hermitian σ. Here T_j = h_j^+ |A〉〈B| + h_j^- |B〉〈A|. Each orientation of the pair has probability 1/D. In either case the encoder uses the output orientation for its phase and corrects the known permutation sign. Each h is the corresponding conditional average multiplier, of modulus at most one and within .072 of one. Hence ‖T_j‖≤1 and ‖T_j−X‖≤.072 for X=|A〉〈B|+|B〉〈A|. These follow by the singular values of an off-diagonal two-by-two matrix. T_j need not be Hermitian.

## OS1325C · PROVED · Weighted map and tail

For reports ‖w‖₁≤1 define S as in PP1319A and B_w=E_z(1+uS)Φ_z, 0≤u≤1. Its added entries have the same formula with .3 z_j replaced by .15u w_j. It is prepared from simple wedges. To prove this reserve (1−q) tr(σ) I/D in P. Split T_j into Hermitian real and imaginary parts, each a contraction H. Measure the input with effects (I±H)/2. For the two signs prepare the CT1320A uniform-diagonal Slater mixtures with a single complementary coherence of modulus 1/D and opposite phases, using the phase of w_j or i w_j for the corresponding part. This uses weight .15u|w_j| per part and produces the required signed functional. Total weight is at most .30<1−q. The remaining diagonal map has positive input effects, so also admits the decomposition.

For any normalized simple output v and input state the absolute added expectation is at most .0375u/D by the complementary determinant inequality and ‖T_j‖≤1. The P expectation is at least (1−q)/D. Thus A applies with b=1+15u/391. CT1320B's exponential chord argument now works for an arbitrary entangled source without conditioning on a classical source label. For a fixed terminal record take its reports in the weighted maps and sum against the single reference state (⊗ P_i)(σ). This is valid even though the wedge decompositions depend on the reports.

The unnormalized fixed-key Choi matrix has diagonal blocks between (1−q)I/D and (1/D+q)I. The added off-diagonal blocks are disjoint complementary pairs with norms at most .3/D by B and invariance of norm under transpose. Hence the same .033 lower bound and 1.3/D+q upper bound as RT1324C hold. An additional residual science unitary error ≤10⁻⁶ on the full command therefore costs relative excess ≤.0001 as there. With 87120 science slots, threshold .075 and a classical leak with at most 2²⁰ possible values the unconditional passive tail remains below 10⁻¹⁴. This is conditional on the stated model of physical errors and isolation.

## OS1325D · CONDITIONAL · Audit, receiver and cost

The ideal audit already omitted the exchange (NE1323A). Retain its separate .005 sector norm tolerance, with no extra audit offsets added. In the fresh comparison the target gain differs from one by at most .01. Multiplying T_j by this gain changes its distance from X to at most .072+.01. Taking real parts of the score therefore changes the ideal science expectation .15 tr(Xσ) by at most .15(.072+.01)+2·10⁻⁶ on every local state. This suffices for the tensor moment proof EB1322C, including sources with entanglement. Use 7920 audits, acceptance .90 and the same receiver assumptions. The [check](checks/local.py) bounds the fresh joint acceptance and miss probability below 10⁻⁸. SE1311C adds less than 49·10⁻⁹, giving a joint bound below 5.9·10⁻⁸.

Two .0016 diagonal layers and six .0008 hopping layers take .008 T₀. The diagonal area norm may reach 3(π+.004), within both caps for the specified sine-squared pulses. The other conditional timing allowances give 99589.5648 T₀ for 95040 slots. The residual error bound still requires tight control of all faults outside the structured model.

## OS1325E · NO-GO · A single sign observable need not suffice

Set the second layer drift to zero. Choose input diagonal offsets giving relative angle θ=.004 between B and A before the permutation, with perfect swaps. Then h^+=exp(iθ), h^−=exp(−iθ) up to the choice of sign convention. The two states (|A〉±i|B〉)/√2 have identical occupation populations and X expectation zero, yet opposite nonzero tr(T_j σ). Thus replacing the input by just the ideal exchange-sign probabilities would lose a score contribution. A does not require that replacement.

## OPEN

Bound command-dependent errors in the phase layers or correlate the local comparison constants with measured channel data. The method addresses fresh independent phase keys, not a common unknown waveform. No device or priority conclusion.
