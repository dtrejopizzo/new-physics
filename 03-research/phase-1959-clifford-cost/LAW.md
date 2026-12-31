# Storage cost of varying measurement geometry
## Record check
[Design](DESIGN.md), [1955 B](../phase-1955-optimal-record/LAW.md), [1958 C](../phase-1958-record-cost/LAW.md), [screen](bibliography/). Unlike 1958 the individual spectra carry no varying coordinate. The geometry is a classical sector accessible to the encoder, not an unknown external control parameter.

## GC1959A · PROVED · Fixed spectra and a classical obstruction
Take m≥2 questions and r chosen unordered pairs, 1≤r≤m(m−1)/2. Set G=I plus independent uniform entries X_e on [−a,a] in the chosen symmetric positions, with a=1/(4(m−1)). Its spectrum lies in [3/4,5/4] by row sums. Let v_i be rows of √G. Choose m traceless anticommuting Hermitian unitaries Γ_j of size k=2^floor(m/2) using successive Pauli X,Y with preceding Z strings and a final all-Z for odd m. Set A_i=Σ_j v_ij Γ_j. Then A_i²=I and {A_i,A_j}/2=G_ij I. No pair commutes since the squared commutator norm is 4(1−G_ij²), by expanding with this identity.

Use the algebra of essentially bounded k-square matrix fields over X, baseline s the integrated normalized trace, velocities h_i(T)=c s(A_i T), 0<c<1. Questions are uniform. Use 1957's equal signs and scaled profile. Every question has the same two score eigenvalues ±c with equal baseline weights, and X has the same law under all preparations. Given the question, any output score has magnitude ≤c, so the oracle profile is b(y)=φ_y(c), achieved by storing X and the k-level input then measuring A_i(X). Compare every strategy with this oracle. V_{L,d} is the supremal worst amplitude ratio with L labels and d coherent levels, D=Ld. All saved seeds count.

Every classical-only shared measurement, regardless of label count, has ratio at most 5/(4m). Indeed for real t the norm of Σ t_i A_i is at most √(5/4)||t||. Thus the vector of output scores divided by c has squared norm at most 5/4 almost surely by rational tests as in 1955B. Later processing cannot help, and φ_y(cz)≤z²φ_y(c) on |z|≤1. This is a strict gap to the coherent oracle. Tensoring with a fixed faithful type III spectator leaves the experiment equivalent by slicing.

## GC1959B · PROVED · Reading the Gram entries from a nearly sufficient memory
For each i let B_i on the stored D-dimensional direct sum be the first moment of the final POVM with reports equal to posterior score divided by c. These are Hermitian contractions (choose zero on null outcomes). Write δ_i=1−E z_i² for normalized reports z_i under baseline. The average δ is exactly the Fisher endpoint deficit. Fiberwise the encoder is a channel from k to D levels by representing the finite matrix units of its adjoint as measurable fields and checking Choi positivity and unitality outside one null set. Write W_x for a Stinespring isometry, with stored operators implicitly tensored by the environment identity. Measurable choices follow by square rooting the Choi matrix and using its columns as Kraus vectors. Use Hilbert–Schmidt norm divided by √k for maps out of the input.

    E_x ||B_i W_x − W_x A_i(x)||² ≤ δ_i.

Indeed the squared first term averages at most E z_i² by POVM Schwarz, the second equals one, and the real cross pairing averages to E z_i² by the posterior identity under the signed output measure. For each pair use the stored Hermitian observable C_ij={B_i,B_j}/2. On the baseline output conditioned on x its spectral measurement estimates G_ij(x) with mean squared error averaged over x at most 2(δ_i+δ_j). In fact B_i B_j W−W A_i A_j equals B_i times the j error plus the i error right-multiplied by A_j. Symmetrize and square using the triangle inequality. The resulting squared norm is exactly the spectral risk since {A_i,A_j}/2 is scalar. Only one such readout is required at a time.

## GC1959C · PROVED · Matching powers
Let Δ be the maximum degree of the chosen edge set. Average the previous risks over the r entries to get at most 2Δmδ/r. All are estimated from the same family of states encoding independent uniform coordinates X_e: the input at fixed x is I/k for the baseline. The information argument of [1958 C](../phase-1958-record-cost/LAW.md) gives a lower bound 2a² D^(−2/r)/(π exp(1)) on this average error. Specifically the sum of coordinate mutual informations is at most log D by independence, quantum data processing and the entropy of the average state. Each is at least log(2a) minus half the log of 2π exp(1) times its mean squared error by Gaussian comparison. Hence

    1−V_{L,d} ≥ a² r D^(−2/r)/(π exp(1) Δ m).

For d≥k take K=floor((L floor(d/k))^(1/r)). Quantize each entry into K equal cells, retaining the joint index and the k-level input in orthogonal slots. Decode with rows w_i of √G' at cell centers. If S=√G and T=√G', then S(S−T)+(S−T)T=G−G'. Diagonalizing S on the left and T on the right gives ||S−T||_F²≤||G−G'||_F²/3≤2ra²/(3K²) for ordinary Frobenius norm. Conditional on cell and question the output scores are ±c times the cell mean of v_i·w_i by tracial orthogonality. The profile derivative on [−c,c] has magnitude at most 2 atanh(c) by the series at y=1. Since 1−v_i·w_i=||v_i−w_i||²/2 and b(y)≥c²,

    1−V_{L,d} ≤ [atanh(c)/c] 2ra²/(3mK²).

This proves order D^(−2/r) at fixed geometry dimension and m, uniformly for d≥k since floor(d/k)≥d/(2k). It prices storage, not implementation speed or a continuum electron Hamiltonian.

## GC1959D · PROVED · What is and is not improved
The baseline effective anticommutator matrix is E G=I for every edge choice by symmetry. Even under any of the sign preparations its entries remain the same since the anticommutators are scalar in each sector and X retains its law. Thus these averaged data together with the individual baseline spectra cannot determine the asymptotic storage exponent.

At m=4, d=4, one varying entry gives exponent 2, two give 1, four give 1/2 and all six give 1/3. Even to compare with a commuting source of four independent coordinates (exponent 1/2), fixing m and the individual spectra here does not determine the exponent. All m velocities remain linearly independent by G≥3I/4. The faster decay with fewer entries reflects lower geometric complexity. Coherence itself removes the classical ceiling in A. It does not circumvent the information cost of storing the independent geometric data. No universality for arbitrary noncommuting scores is inferred.

## GC1959E · NUMERICAL · Controls
[Exact checks](checks/control.py) test the two-generator identity, the lifted product risk inequality with nonideal stored contractions and the grid arithmetic. These do not establish the continuum estimates.
