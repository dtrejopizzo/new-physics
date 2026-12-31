# CLOSED · A finite-aperture separation above a sharp Fermi sea

## Record check

[Design](DESIGN.md), [scope](bibliography/), [LC1](../phase-073-label-cost/FINAL-MEMO.md), [CA2](../phase-074-coherent-angle/FINAL-MEMO.md). The comparison is against complete dephasing of the specified orbital index. It is not against every receiver on the coherent signal subspace.

## BC1 · PROVED · Fixed ensemble and exact dephased ceiling

Use a free chiral channel with filled negative frequencies and positive band [b,2b], b>0 Hz. Take a countable orthonormal sequence of smooth functions supported strictly inside this band, e.g. rescaled copies of one normalized bump in disjoint subintervals. Pair them into rails indexed by j>=1 and a qubit. The injection f mapped to a*(f) applied to the sea vector is isometric on these rails by CAR and zero positive-band occupation. Thus any code density defines a state of precisely one excess electron, with excitation energy between Planck's constant times b and twice that value. This concerns excess energy, not total energy of the infinite sea.

On the orbital space let p_j=2^(-j), D=diag(p_j), v_j=sqrt(p_j), and C=(1-c)D+c |v><v| with 0<c<1. Let t_j=pi/6+(pi/6)2^(-j) and S(x)=Z cos x + X sin x. Define

    A_1=C tensor Z,    A_2=direct sum_j p_j S(2t_j),
    rho_i± = ( |A_i| ± r A_i )/2,     0<r<1.

The four states are positive, trace one and faithful on the code because C >= (1-c)D and both absolute contrasts have trace two. Use equal question and sign priors. The two question averages can differ, but the signs within each question have identical absolute weights. Both separately optimal projections are independent of c. Complete orbital dephasing replaces C by D, erasing all c dependence. The generated question algebra is the diagonal product of qubit blocks by the anticommutator and distinct angles, as in CA1 using spectral projections onto individual eigenvalues.

For one stored qubit and at most L retained classical labels the dephased full-line optimum is

    V_0(L) = 1/2 + (r/2) max_{s_1,...,s_L in I} sum_j p_j max_l cos(t_j-s_l),
    I = [pi/6,pi/4].

Indeed an arbitrary encoder induces a qubit instrument on each input block by compression. Its decoders are common across blocks. Extremizing each binary decoder for the total score gives reflections as in LC1. The Choi bound there applies block by block. Projecting any traceless-pair centre into I improves its bound. A scalar-containing pair has cosine bound at most cos(pi/6), below the cosine delivered by any centre in I since its width is pi/12. Thus a single ordinary centre per label suffices in the upper bound. The sum is uniformly convergent on the compact parameter set, and nearest-centre encoding with the rotations of LC1 attains it. Ancillas initially independent of the state, including the common sea, cannot improve this upper bound since compression by the injection isometry gives an allowed code instrument.

## BC2 · PROVED · Strict gain for each finite L

Fix maximizing centres. Select a nearest one s(j), with ties broken by index, and put u_j=t_j-s(j). The effective answers E_1,E_2 have diagonal blocks S(u_j), S(2t_j-u_j). With these answers both ensembles attain V_0(L). For any new effective answers the score is

    1/2 + (r/8) sum_i Tr(A_i E_i).

Let H=i sum_i [E_i,A_i]. Diagonal blocks cancel by opposite angular errors. Off diagonal, for j different from k,

    H_jk = i c sqrt(p_j p_k) [ S(u_j) Z - Z S(u_k) ].

The bracket has squared modulus 2[1-cos(u_j+u_k)] times identity. Vanishing for every pair would give u_j+u_k=0 for every distinct pair since |u_j|<=pi/12. Three distinct indices then force every error to vanish. This contradicts infinitely many distinct angles and finitely many centres.

Choose a nonzero pair and let K be H compressed to these two blocks, zero elsewhere. Replacing E_i by exp(i a K) E_i exp(-i a K) gives derivative of the trace sum at zero equal to Tr(K²)>0. Every A_i has norm at most one. The trace Cauchy–Schwarz double commutator estimate of CA2 bounds the absolute second derivative by 8 Tr(K²). At a=1/8 the gain is at least

    g = r Tr(K²)/128 > 0.

Only four rails mix in this initial rotation. It has a number-conserving implementation by second quantization of the one-body unitary. No coherence between different charges is used.

## BC3 · PROVED · Finite window with sea contamination included

Keep the first n orbital blocks, including the chosen pair. In this subspace implement the rotation and the cell encoder. For each rail index the encoder may discard the individual orbital after routing its qubit and its cell label. The remaining sector receives a fixed label and qubit. The target full-line effects are block diagonal across this cut, so the score change is at most the tail probability 2^(-n), even for C with off-diagonal entries. Choose n so this is below g/3.

For the ideal m=2n modes the finite CAR state has at most one occupied mode, since the modes lie above the sea. Extend the encoder by measuring the total captured charge first and returning the fixed output on all sectors except charge one. The encoder on charge one is an isometry to a qubit, a classical label and a discarded index followed by dephasing the label and discarding the index. The discarded index is not retained. These channels respect charge. For example, copy the index and qubit to neutral registers by a controlled isometry while transferring the electron to a fixed occupied output rail. In other sectors leave charge in the discarded system. Each isometry on a fixed charge sector extends to a unitary there with sufficiently many neutral ancillas. This is not a claim of passive linear optics.

Let J be the full-line orthonormal m-column time-mode map, Q_T multiplication by the interval indicator on (-T/2,T/2), and d_T=||(1-Q_T)J||. It tends to zero by finite column count. With the Fourier convention in cycles per second, Plancherel and the tail second moment give

    d_T <= (sum_j ||derivative of spectral column j||²)^(1/2) / (pi T),

where the sum is over all m columns. For d_T<1 use G=Q_T J (J* Q_T J)^(-1/2). Its columns are orthonormal in the window and

    ||G-J|| <= d_T + 1-sqrt(1-d_T²) = e_T

by singular values of Q_T J. Unlike J these modes need not be empty in the sea.

For any resulting sign-success effect in the m-mode algebra, write it in occupation matrix units. Each unit is a string of at most m creators, the vacuum product of m factors a_j a_j*, and at most m annihilators. All factors are contractions and each changes in norm by at most e_T by the CAR norm identity. There are at most 4^m coefficients of modulus at most one. Thus replacing J by G changes any effect by at most 4^m 4m e_T in operator norm, independently of the input sea. This loose bound includes multi-occupation and false captures. Choose finite T making it below g/3. The resulting score exceeds even the dephased full-line optimum by at least g/3.

## Limits

One fixed positive-band family works for every finite L with n and T allowed to grow. A single uniform T is not established. The storage cap prices only information crossing disclosure. No slew, active control, initialization or calibration budget has been paid. The ideal finite-window CAR operations can be nonlocal within the window. The theorem is not a macroscopic gain, continuous tomography, or a witness against a classical hidden variable model. Next ask whether preprocessing can be made passive with all extra outputs inaccessible at disclosure.
