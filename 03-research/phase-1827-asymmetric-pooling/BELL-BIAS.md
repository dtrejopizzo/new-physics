# A scalar orbit law for conditional equatorial readout

## Record check

[Design](DESIGN.md), [JR](PAIR-OPTIMUM.md), [JV–JW](PAIR-REFERENCE.md), [screen](bibliography/). Reopen 284 by retaining every Bell outcome and optimizing over all subsequent POVMs without a preliminary twirl. The orbit construction emerged during analysis. Priority OPEN.

## AP1827JX · PROVED · Biased two-qubit law

At the disk center let the independent qubits have diagonals (P,Q) and (1/2,1/2), P+Q=1, PQ positive. Assume only transverse first derivatives, respectively g(X,Y)/2 and k(X,Y)/2 with nonnegative slopes (Pauli matrices). Set a=g/(2√(PQ)). The exact maximum classical Fisher trace is the maximum over 0≤c≤√(PQ) of

    Σ_{m=Q,P} 2m [a²+k² − m(2m a²+k²−2cak)/(m(1+m)+PQ−c²)].

Count both terms even when P=Q. This includes a general biased output, independent of how it was prepared.

Proof. Write R for the central product. A POVM corresponds bijectively to an ensemble of mean R by sandwiching effects with √R and normalizing by their probabilities. Scores are expectations of the derivatives sandwiched with the inverse square root, namely S=aX₁+kX₂ and its Y analogue. Rotate each ensemble member about the common Z axis to point its score along X. This preserves the average within each excitation block. Average also with simultaneous π rotations and complex conjugation, keeping squared X scores. In endpoint order 00,11 and middle order 10,01 the resulting mean is

    A = diag(E,Q,P)/2,    E=[[P,c],[c,Q]],   |c|≤√(PQ).

Indeed π kills endpoint-middle entries, while rotations leave the middle block unchanged. Conversely every ensemble of this mean can be averaged over three equally spaced axial angles to restore R with trace at least its average squared X score. Thus it suffices to maximize that scalar second moment for each A.

Solve (AL+LA)/2=√A S √A for Hermitian L on the support, extending by zero on the kernel. In an eigenbasis the entry is 2√(λᵢλⱼ)Sᵢⱼ/(λᵢ+λⱼ) when the denominator is positive. For any ensemble use its corresponding effects D on the support. The weighted score numerator is Re tr(DAL), so Hilbert–Schmidt Cauchy gives its square ≤ tr(DA) tr(DLAL). Summing after division gives tr(AL²), attained by spectral projections of L. This includes singular A using support inverses. The two inequalities from rotation therefore agree at the global optimum and give a finite attaining POVM.

For middle mass m/2 the coupling row to the endpoints is v=(a,k) for Q and (k,a) for P. Summing the two directions of each spectral entry gives 2m v E(E+mI)⁻¹ vᵀ. Inverting the two by two matrix yields the displayed expression. Replacing c by |c| can only increase it. Continuity on the compact interval gives attainment. At k=0 the answer is g² directly by measuring X on the first qubit and using the single-qubit bound 4a² E[p(1−p)]≤4a²PQ for ensemble populations p. An independent inert qubit induces just a local POVM.

## AP1827JY · PROVED · Retaining the Bell record cannot rescue even initiation

Keep JV's source, fixed Bell basis, losses, timing and ideal even control. Write A₀=e²+b², D₀=d²+b², W=A₀+D₀ and H=H_e. On match, every Bell label has probability 1/4 conditional on matching, independent of the transverse disk coordinates. Contracting the first rail with the input in the 00+11 Bell vector gives diagonal (A₀,D₀)/W and multiplies the input off-diagonal by 2z/W. The other projections change signs or interchange input populations and conjugate the coherence. Pauli correction gives the same transverse slopes and possibly reversed populations. JX is invariant under that reversal. Mismatches have diagonal resources and reveal no first transverse score even with the label. Thus the exact net conditional change for first slope L is

    W E_k JX(P,Q,2zL/W,k) − W B − H L²,

where P=A₀/W and Q=D₀/W. Known labels may select arbitrary final joint measurements. At source intensity zero the delivered state is constant, so initiation loses L².

For positive intensity x divide slopes by L and set K=k/L, c=t√(PQ). Then a²=16(1−x)²/[1+16(1−x)²] by de=z+b² and e+d+2b=1, and ca=t z/W. Subtracting K² from JX leaves 2a²+K² minus the sum of the two rational loss terms. Each numerator bracket is nonnegative by positive semidefiniteness of the adjugate of E+mI.

The [certificate](checks/bell_bias.py) encloses this difference separately for each slope pair. On each dyadic intensity interval A₀ decreases and D₀ increases. Endpoint bounds give positive lower and upper W, hence componentwise population intervals. H=1/2+2(ηx−1/2)² uses distance to the vertex. For each of 32 closed t intervals the code subtracts lower losses using lower positive terms, upper cross term and upper denominator. It maximizes separately over t for each pair. For zero second slope it uses 4(z/W)². All differences have nonnegative maxima by ignoring the first qubit, so upper branch masses suffice. Strict comparison of upper W times this expected difference against lower H succeeds on [91 cells](experiments/bell_bias.txt), covering the full unit interval with exact fractions. Hence both informative first branches strictly lose even with retained labels.

OPEN. The first Bell instrument is still prescribed. A general first instrument can retain local transverse information on failure. Test a joint instrument bound including this fallback before assigning the obstruction to the paired state itself. No continuum or hardware optimality follows.
