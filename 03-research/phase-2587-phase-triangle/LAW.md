# Two phases on a finite-aperture triangle
## Record check
[Design](DESIGN.md), [screen](bibliography/), [HE2574B](../phase-2574-hidden-exchange/LAW.md), [IR2585](../phase-2585-intrablock-reference/LAW.md), [CR2490](../phase-2490-charge-relations/LAW.md). Replace multiple independently calibrated binary experiments by a single common-origin three-slot likelihood. No two-slot feedback is assumed.

## PT2587A · CONDITIONAL · Exact retained experiment
Use three independent copies of HE2574B with the same uniform baseline θ and phases β₀=0, β₁, β₂. Use the same translated positive-band sine envelopes and identical ideal gates I on all paths. Before gating, allow a classical random vector ξ of additional phases independent of inputs, with known K_ij=E exp(i(ξ_i−ξ_j)). One realization is an independent bath with commuting spectator occupations n_l and conditional phase exp(i Σ_l g_il n_l) on A's marked rail. The joint occupation probabilities suffice even for a correlated bath by tracing in their joint spectral projections. This covers a projected density coupling, not general chiral dynamics.

Each envelope has the same time modulus by frequency translation. Let η be its integrated probability on I times independent single-particle survival, strictly positive. Keep an odd logical qubit only for one detected particle at each rail label, otherwise output a single erasure flag. The probability of retention is w=η²/2 independently per slot. In the odd sector reorder by rail label, absorbing the known fermionic minus sign in the basis. Both histories then have the identical ordered internal state of the two truncated packets (one packet per rail), even if different truncated bands overlap. The two source assignments are orthogonal path words. Tracing internal modes leaves a logical equatorial qubit of radius a, 0<a<1, at angle θ+β_i+ξ_i. All discarded events are coarse grained. The joint benchmark acts on this retained output, with no access to label purifications or discarded sectors.

## PT2587B · PROVED · Exact fibres
Choose the four-port cosine or sine setting independently fairly at each slot and record it. Use the signed product of its two port signs as in OC2570, calibrated for the fixed minus sign. This measures the logical equatorial Pauli; the individual split within each sign is uniform. Given retained set S and analyzer offsets α_i in {0,−π/2}, the sign probability is
     
    2^(−|S|) [1 + Σ_{i<j in S} s_i s_j c_ij],
    c_ij = (a²/2) Re[K_ij exp(i(β_i−β_j+α_i−α_j))].

Expand conditional independent signs and integrate θ. Single and triple factors have no neutral harmonic. Both quadratures of every product are therefore observed. The logical density in binary word coordinates u,v has diagonal 2^(−|S|). Off-diagonals require equal Hamming weight. For at most three slots any such distinct words differ by one +1 and one −1, so their entries equal the same complex products times a²/2^|S|, with conjugation according to orientation. Thus the record and retained quantum experiment have exactly the same fibres: one arbitrary common shift per connected component of nonzero K edges, fixing the component of 0. This is injectivity of the probability law, not statistical sufficiency. Unknown complex K can absorb phase differences by rephasing ξ. Neither a fourth harmonic nor a universal packet inversion is inferred.

## PT2587C · PROVED · Fisher matrix and Holevo functional
Let L=[[2,−1],[−1,2]], the sum of outer products of the three edge gradients with β₀ fixed. For any K and angles put D=1+Σ s_i s_j c_ij. The classical matrix is the average of (∇D)(∇D)ᵀ/D over uniform signs, analyzer settings and independent flags. D>0 by a<1. Its nullspace is exactly the infinitesimal component shifts by the pair quadratures. 

Set K_ij=1, b=a², h=b/2. At β₁=β₂=0 the fixed design gives F=fL with

    f=w²(1−w) h²/2 + w³ h²(2−h)/(4(1−h²)).

Indeed on two retained slots only unlike axes contribute. On three, equal axes contribute zero. A singleton axis at k has probability 1/4 per k. With d_ki the gradient of β_k−β_i, uniform sign averaging gives h²/(1−h²) times the sum of the two incident outer products minus h times their symmetrized cross sum (both orders), by inverting 1+h s_i s_j for the like-axis pair. Over k the outer products sum to 2L and the cross sums to L by expansion.

At every β the symmetric logarithmic derivative matrix of the retained quantum experiment is J=jL with

    j=w²(1−w)b²/2 + w³ b²/(2+b).

For two retained slots the weight-one sector has mass 1/2 and radius b. For three, weights one and two have total mass 3/4. Each normalized block after phase removal is (1−b)I/3+b|u〉〈u| with u the uniform unit vector. A parameter direction with diagonal generator G=diag(0,g₁,g₂) acts by conjugation (opposite sign on holes). In the eigenbasis the derivative is i[G,ρ]; solving the symmetric score equation multiplies each entry by 2/(λ_i+λ_j). Only couplings between u and its complement remain, giving 4b² Var_u(G)/((2+b)/3), with Var_u(G)=gᵀLg/9. Weighting gives the stated coefficient.

For any positive definite cost matrix W the Holevo functional equals tr(W J⁻¹). Indeed in the real inner product Re Tr ρXY on centered Hermitian estimators, local unbiasedness fixes their projections onto the score span to J⁻¹ times the score vector. Thus their real Gram dominates J⁻¹ and the trace-norm penalty for imaginary Gram is nonnegative. The projected estimators themselves have zero imaginary Gram since the scores after phase removal are purely imaginary antisymmetric matrices and ρ is real symmetric. This attains the functional minimum. This calculation alone does not implement its collective asymptotic optimum via passive counters.

## PT2587D · NUMERICAL · Normalization
At a=.8 and ideal capture w=1/2 the [check](experiments/control.txt) independently enumerates flags, axes and signs by rational arithmetic. The quantum and fixed classical matrices differ despite identical fibres. Each block uses six incoming electrons including the standard. Ideal w is a limiting check; finite gates use their actual w.

## PT2587E · NO-GO · Unpriced phase
Let ξ₀=0 and ξ₁=ξ₂ be a common fair 0 or π shift, generated by a single half-filled spectator. Then K_01=K_02=0 and K_12=1. The relative signal phase survives but no common shift of both phases can be detected on the retained system. Opening the aperture alone cannot restore that information.

## PT2587F · NUMERICAL · Replay
[Control](checks/control.py) checks the specified symmetry point. Finite calibration, drift, general backgrounds and priority remain open.
