# CLOSED · Assisted coherence and audits on the same source

## Record check

[Coverage](bibliography/). UA1297D defeats replacement by distinguishable standards. Use the same incident joint state on every route and change the certified quantity. All results DERIVED. Constants selected during analysis. The independent audit instrument below is a substantive cost.

## AC1298A · PROVED · Operational subalgebra law

Take 2L orthogonal incident modes in L rail pairs. Let A,B be complementary occupation words with all lower or all upper rails occupied. Write P_A,P_B for their projections. In a normal state ω on the register matrix algebra tensored with a spectator von Neumann algebra M define for any accessible unital subalgebra N of M

φ(D)=ω(|A⟩⟨B| ⊗ D),   C_N=2‖φ restricted to N‖,   p_j=ω(P_j).

Use even spectators for CAR readout and ordered register modes. The matrix units here preserve particle number. No trace on M is required. The maximum mean binary score of the form |A⟩⟨B|⊗D plus its adjoint with D in N is C_N. Indeed its square has diagonal blocks DD* and D*D, so a contraction D is necessary and sufficient for effects (I±score)/2. A phase makes φ(D) real positive and the ultraweakly compact unit ball attains the maximum by normality. Equivalently this is the largest absolute mean of the ideal CP1295B complex score with an arbitrary joint register-spectator analyzer: the off-diagonal block of a contraction is contractive and each D has the displayed realization.

Restriction is monotone. It is lossless exactly when N contains a norming contraction for φ on M. For a vector representative ψ set a=P_Aψ,b=P_Bψ. Cauchy–Schwarz gives C_N≤2√(p_A p_B), with equality for nonzero masses exactly if some contraction |A⟩⟨B|⊗D maps b/√p_B to a/√p_A up to phase. This follows from equality in both norm inequalities. With d=p_A−p_B and m=p_A+p_B the exact balance is

1−d²−C_N² = (1−m²) + (4p_A p_B−C_M²) + (C_M²−C_N²).

The three nonnegative terms separate outside population, incomplete alignment even with full access, and restriction loss. This identity is for this pair of alternatives. It does not identify an entropy loss or a universal preparation bound.

## AC1298B · PROVED · Sharp ceiling even with quantum side information

For any joint extension of a single even quasifree register state,

C_M ≤ 2^(1−L).

To prove it set n=2L. For Majoranas c_i with {c_i,c_j}=2δ_ij let Γ_ij=ω(i c_i c_j) for i≠j and zero on the diagonal. Positivity of the Majorana Gram matrix I−iΓ and its conjugate implies ‖Γ‖≤1. Write P_A as the product over n modes of (1+s_j i c_{2j−1} c_{2j})/2, s_j=±1. P_B reverses all signs. Let J be block diagonal skew with upper entries s_j. Wick expansion gives

p_A=2^(−n)|Pf(J+Γ)|,   p_B=2^(−n)|Pf(J−Γ)|.

Indeed each selection of J pairs in the Pfaffian removes adjacent indices without sign, leaving the principal Pfaffian of Γ. Multiplication by Π s_j gives precisely the occupation expansion for A. Reversing signs gives B. Thus

p_A p_B=2^(−2n) √|det(I−(JΓ)²)| ≤ 2^(−n),

since J is orthogonal, J²=−I and each singular value of I−(JΓ)² is ≤2. Apply A. By convexity of the functional norm the result extends to mixtures of joint states each with a quasifree register marginal, including joint convex Gaussian fields and independent arbitrary detector memories. Equal rail Slater superpositions attain it even for scalar N. Unlike the unassisted Wick calculation this also bounds coherent readout of spectators in each component.

## AC1298C · PROVED · Same-input binary audits

Set L=3. Every trial presents the same conditional joint source to a private switch before the suspect capture. Allow variation with history. On science pass it unchanged. On audit draw j=A or B fairly and perform the two-outcome Lüders measurement {P_j,I−P_j} on the register only, keeping the outcome private and passing the postmeasurement system including all spectators. No external occupation standard is injected. A binary audit ancilla can implement this by the unitary P_j⊗X+(I−P_j)⊗I on an initialized bit, followed by bit readout. This requires a trusted many-mode operation preserving coherence within the complement. Reading every occupation separately is not the assumed instrument.

As in PA1296A the common channel up to pointer readout may include arbitrary interacting capture, memory and the committed binary register score. It must not learn route, j or audit outcome except through the passed quantum state. Its effective observable blocks must belong to the accessible register times M algebra, taking M to include any correlated memory it can exploit. Flag only a negative audit outcome followed by the pointer path for j (+3 for A, −3 for B). Let p be the conditional ideal flag probability given audit. In a dilation with input vector ψ, denote the two path components of the isometry by U,W. For general algebras use a Stinespring representation of the output observables in the input state, or equivalently represent the positive matrix of pulled-back pointer blocks by its square root. Explicitly, with the binary score committed, let E^y_{jk} be the channel pullback of the path matrix unit |j⟩⟨k| and score outcome projector y. For each y the block matrix [E^y_{jk}] is positive by complete positivity. Its square-root columns stacked over y give V_j with V_j*V_k=Σ_y E^y_{jk}, and inserting diagonal score O gives V_j* O V_k=Σ_y y E^y_{jk}. Use U=V_{+3}, W=V_{−3}. Each is contractive. Then

2p=‖U(I−P_A)ψ‖²+‖W(I−P_B)ψ‖².

The science Fourier mean is twice ⟨Uψ,O Wψ⟩. Keeping only the P_A,P_B terms gives a complex number of modulus ≤C_M since P_A U*O W P_B is an off-diagonal contraction over M. Cauchy–Schwarz on the remaining terms as in PA1296A bounds their total by 2√(2p)+2p. This replaces the factor 64 in the old squared-norm estimate by 2, and requires no trace-distance promise on spectator states. The square-root order is necessary by the rotated A label example of PA1296A with science A and p=ε/2.

Take 6000 shots with independent .4 audit probability, at most one observed flag, observed conditional flag probability ≥.99p and science score mean error ≤.01 from trusted pointer optics. Use S equal to the average of the science scores with zero on audits divided by .6. Withhold rejection after a second flag. By UA1297B the chance of passing with average p above 10/(.99·2400) is ≤10 exp(−9). Otherwise average bias is ≤.203 including optics by concavity. The centered deviation of S exceeds .24 with probability ≤8 exp(−6000·.85·.24²/(2(2/.6)²)) by eight projections. Thus on passing the average C_M is at least |S|−.443 except with unconditional failure below .002. Reject the null of B when |S|>.70. This bounds false rejection even for adaptive common channels and conditional null states.

If each observed conditional audit risk is ≤.000004 and the actual science means have projection ≥.95 along a fixed direction, total miss is ≤C(6000,2)(.4·.000004)²+exp(−6000·.25²/(2(2/.6)²))<.001. A positive-energy point is the equal coherent A,B superposition on the six FC1287C packets with the diagonal interaction of UA1297C and ideal readout. The negative audit branch is then the opposite word, so a false path needs six flips with probability ≤(1/70000)^6. The science modulus exceeds .95 at fixed interaction phase. The protocol consumes 6000 register preparations, 6000 pointers and at most 6000 audit bits if padded for isolation, excluding certification of the trusted audit gate and optics.

## AC1298D · NO-GO · The marginal is not certified

Let two orthogonal spectator states u,v have equal particle number. The pure state (|A⟩u+|B⟩v)/√2 has a register marginal that is a mixture of two Slaters. Its scalar coherence vanishes while full assisted coherence is one by a spectator partial isometry mapping v to u. The incoherent mixture of the same branches has identical register and spectator marginals but C_M=0. Thus access to joint correlations can change the optimum from zero to one without changing either marginal. A rejection excludes the joint decomposition of B. It cannot exclude a convex Gaussian register marginal by itself. If the source and apparatus memory are correlated, attribution must include that memory.

## OPEN

Implement or certify the private Lüders switch without comparable nonlinear trust. Determine which spectator contractions can be physically realized in finite time and test reconstruction beyond a single extreme harmonic. No experimental or novelty claim.
