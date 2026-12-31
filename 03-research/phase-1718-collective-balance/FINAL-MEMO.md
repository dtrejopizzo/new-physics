# CLOSED · Collective Fisher compatibility and passive conjugation
## Record check
[Search](bibliography/). Reopen 1717 B and 1715 D with coherent repetitions. Conjugate pairing is prior art. Priority OPEN. The Fourier comparison was selected after design.

## CC1718A · PROVED · Product obstruction
Let M be any concrete unital von Neumann algebra, Ω a unit vector with m horizontal norm derivatives v_j (⟨Ω,v_j⟩=0, linear second). Use finite POVMs at the specified point, Fisher contributions p' p'^T/p for p>0 only. Write x_j for twice the real projection of v_j onto the closed real span of M_sa Ω and H for their real Gram. These scores are complex centered since self-adjoint expectations are real and the identity belongs to M.

For n iid copies in the spatial product algebra the scores are sums x_j[n] of one-site insertions into Ω^n. Indeed bounded self-adjoint approximations sum to approximations there and slicing any self-adjoint test against the other vector states reduces residual orthogonality to the one-site projection. Thus even the complex Gram scales by n. By [1717 C](../phase-1717-shared-score/FINAL-MEMO.md) using the identity commutant test, the per-copy trace gap from H is at least
    (a−√(a²−4c²))/2,
for any pair with a=H_ii+H_jj and c=|Im⟨x_i,x_j⟩|. Hence zero imaginary Gram is necessary.

## CC1718B · PROVED · An explicit simultaneous measurement
Choose centered bounded A_j in M_sa with ‖A_j Ω−x_j‖≤e (subtracting means contracts errors). Set B=max(1,max ‖A_j‖), γ=max |Im⟨A_i Ω,A_j Ω⟩|. There are common finite records with each diagonal per-copy gap at most an arbitrarily small slack above
    (e+√(s/n)+√(B⁴m²/s + 2nγ²m²/s + 3nB⁶m⁴/(2s²)))²
for every s>0.

Use independent centered real Gaussian pointers of position variance s, momentum variance 1/(4s), ℏ=1. Q is position multiplication on its maximal domain and P=−i∂ on H¹ of the line. Couple in increasing j by exp(−i Σ_sites A_j ⊗ P_j), defining the exponentials by spectral calculus. Joint final position projections compressed against the pointer vector give effects in the product algebra by von Neumann closure. Pulling positions back gives Z_j=Q_j plus the sum of W* A_j W at each site, where W is the preceding ordered one-site rotation product at earlier momenta p. Later rotations commute with Q_j and momentum differentiation gives the shift on Gaussian inputs since system generators are bounded.

Put R=Σ_previous |p_i| and Δ=W* A_j W−A_j. Scale all p by t from 0 to 1. Product differentiation bounds the first two derivatives of W by BR and B²R², hence those of the conjugation by 2B²R and 4B³R². At zero the expectation derivative is a sum of commutator means bounded by 2γR. Thus ‖Δ‖≤2B²R and |⟨Ω,ΔΩ⟩|≤2γR+2B³R². The squared norm of the disturbance sum on the initial product vector divided by n equals
    E[‖ΔΩ‖²+(n−1)|⟨Ω,ΔΩ⟩|²].
Using E R²≤m²/(4s), E R⁴≤3m⁴/(16s²) by convexity gives the last radicand. Centering makes the score approximation cost at most √n e. Add the pointer norm √s by triangle inequality.

Indeed approximate positions simultaneously by finite step statistics r on common bins in output L² (truncate then refine). With pointer factors implicit the squared residual from x_j[n] to r(Z)Ω^n equals
    nH_jj − 2 Σ r_b p'_jb + Σ r_b² p_b
by score projection on the compressed effects. Null bins have zero derivative by positivity. Minimizing over step values gives nH_jj minus the recorded Fisher diagonal, proving the claim.

## CC1718C · PROVED · Exact limiting criterion
For zero imaginary Gram take s=αn for fixed α>0. First let n grow with fixed approximants, then e and hence γ go to zero, finally α to zero. No growth control on B is needed. Diagonal gaps tending to zero imply matrix convergence since the gap is positive semidefinite by directional projection. Together with A this is an iff for asymptotic pointwise saturation. Exact bounded representatives allow s=n^(2/3) and gap O(n^(−1/3)). Neither a faithful state nor a trace is required. This gives no uniform estimator guarantee.

## CC1718D · PROVED · Passive encoding with unrestricted collective readout
In the pre-loss [1715 A](../phase-1715-charge-deficit/FINAL-MEMO.md) disk model at the origin, the limiting supremal classical Fisher trace per input equals
    sup over b,U of 2−(δ_x+δ_y)/b
for b-slot passive banks U with fixed ancillary occupations, independent full slot twirls and arbitrary collective output POVMs. The upper bound is directional. For the reverse, pair each fixed bank with a second bank on fresh inputs. Swap the two signal rails before encoding in each second-bank input. XρX=conj(ρ) for ρ=(1+xX+yY)/2. Use conjugated optics there. Occupation minors conjugate, ancillas are real and charge pinching is real, so outputs are conjugates for the same unknown parameters. No unknown state is antiunitarily transformed. Contiguous fixed input particle sectors allow block products in occupation order.

For finite outputs use the vector of square-root density in Hilbert-Schmidt space with left action (smooth on constant support since the input is interior and the channel fixed). Remove any vertical scalar phase. The projected scores are L_j√ρ_out for SLDs L_j since the half-anticommutator equation gives precisely real projection against every self-adjoint test. Conjugation therefore reverses imaginary Gram and preserves real Gram. Product scores add as in A, so C applied to repeated pairs recovers the directional sum asymptotically. Pad unused slots and ignore them, then take the supremum. This argument requires quantum storage and general final measurements.

For the adjacent two-slot Fourier placement of 1715 D this yields a limiting trace above 1.39 per input. Reading each two-input bank separately gives at most 4/3 even with arbitrary POVMs by pulling back to the inputs and refining to rank one ([1712 C](../phase-1712-charge-rigidity/FINAL-MEMO.md), refinement increases Fisher by Cauchy). Conditioning on past classical records preserves this bound by the conditional score chain rule. Thus the distinction matters even before loss.

## CC1718E · NUMERICAL · Arithmetic checks
[Replay](experiments/local.txt) checks the inherited radical comparison and bounded-score rate majorant for m=2, B=1. OPEN — obtain finite-depth performance with physical storage, temperature and readout cost within 100000 inputs. All gates remain open.
