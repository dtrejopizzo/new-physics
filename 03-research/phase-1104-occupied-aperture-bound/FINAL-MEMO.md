# CLOSED · Two necessary resources for FTS5

## Record check

Reopen [1103 PEX1–3](../phase-1103-passive-exchange-bound/FINAL-MEMO.md) with occupied inputs. Use its notation, Jordan payoff and [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) exactly. The first bound below does not assume passive readout. The second does not assume localization. [Search](bibliography/) incomplete. [Checks](checks/) test contractions only.

## OAB1 · PROVED · Local access even with infinitely many occupied modes

Encode one electron in each bank A,B above an independent background vacant on those banks. Use any state on the orthogonal complement, including the filled negative-energy sea, with the same background for every label. Let Q be the one-body projection defining the accessible CAR algebra, with arbitrary even POVM in its von Neumann closure. Set

    f = Tr(P_B Q)/D ∈ [0,1].

The gain over the abstract restricted optimum is bounded above by

    O(δ² + δ/√M + δ √f).

In particular no linear gain survives f→0. This is an upper bound even when the local receiver cannot reach the benchmark itself.

Proof. Represent the background by a cyclic unit vector Ω, using the CAR state with empty banks. The vectors made by creating bank electrons on Ω realize the usual exterior inner products because every bank annihilator kills Ω. Use register creation last, a fixed overall sign convention. The product term has nonpositive gain by pulling the POVM back to the encoded input. Tail redistribution costs at most 18τ as in PEX2. By expanding the three rail matrices R of PEX2 entrywise, it suffices to bound, for one head rail h and one selected tail rail with modes z_k, and any even local contraction E,

    D⁻¹ Σ_b ⟨a*(b)a*(h)Ω, E Ψ_b⟩,
    Ψ_b = Σ_k a*(U_k b) a*(z_k) Ω / √M

where b runs over an orthonormal register basis. Indeed the integrated entries of R are bounded operators with norm ≤9 by POVM dilation, and there are just nine entries. Each Ψ_b has norm one. Move a(b) across E. The complementary part a((1−Q)b) commutes with every even local polynomial by CAR and hence with their weak closure. Thus the commutator costs at most 2||Qb|| per term, averaging to at most 2√f. In the remaining term a(b)Ψ_b contracts only the register. Averaging gives the one-electron vector with coefficients Tr U_k/(D√M), of norm at most 1/√M by Weyl Parseval. This proves the assertion without truncating the sea or assuming Wick factorization.

More sharply, one may choose b diagonalizing P_B Q P_B on B. The cost is then twice the mean singular value of Q restricted to B. Full access Q=I leaves room for the coherent protocol, as required.

## OAB2 · NO-GO · Time and energy budget

For the [1103 embedding](../phase-1103-passive-exchange-bound/FINAL-MEMO.md) assume a single chiral channel, register supported on an energy set of measure W, and direct access to temporal intervals of total length T. With Fourier kernel exp(−iEt/ℏ)/√(2πℏ) the squared Hilbert–Schmidt norm from that band to those intervals is TW/(2πℏ) by integrating the squared kernel. Summing only over the register basis can only reduce this. Consequently linear gain requires

    TW/(2πℏ) = Ω(D) = Ω(√M).

The product is dimensionless. For p parallel channels multiply the left side by p. The same necessity holds for adaptive processing inside the fixed union, since the resulting effects remain local. It does not cover unrestricted preprocessing outside the intervals, including delay lines collecting earlier input. This obstruction is independent of the number of counters or occupied sea modes. It prices the chosen encoding, not all electronic phase inference.

## OAB3 · PROVED · Global fixed array with r occupied Slater auxiliaries

Allow global one-body mixing with r additional occupied orthogonal orbitals and vacuum ports followed by fixed output occupations. Write m=r+1. Then gain is at most

    O(δ² + δ/√M + δ √(m/√D)).

Thus even without the aperture restriction r+1 must be Ω(√D) for linear gain. The same conclusion holds for mixtures with the corresponding mean bound by averaging and concavity.

Proof. In the output basis expand the wedge of A with the r occupied orbitals on m-subsets I. Denote the pulled-back head and selected tail columns by h_I and Z_I as in PEX2. They resolve their identities because wedging with the fixed determinant is isometric on A. Let y_j be the pulled-back B vectors. For each (m+1)-subset S the full head vector is

    H_S = Σ_{j∈S} ε(S,j) h_{S minus j} ⊗ y_j

with exterior signs from appending B, and F_S uses Z instead. Each full family again resolves identity. For a fixed bounded matrix family acting on the rail components, the off-diagonal terms in the squared norm of such a sum, summed absolutely over S, cost at most a constant times

    Σ_K Σ_{i≠j outside K} ||h_{K+i}|| ||h_{K+j}|| |⟨y_i,y_j⟩|
    ≤ √D Σ_K Σ_{i outside K} ||h_{K+i}||² = 3m√D,

where K has size m−1. This follows by Cauchy–Schwarz and the Gram projection as in PEX2. It holds also after applying I tensor V by isometry. Apply first with the square root of L(x_S). For product slack g, the head weight a/(3D) and square completion yield

    Σ_S Σ_{j∈S} ||h_I||² ||y_j||² |x_S−x_I|² = O(Dg + m√D),  I=S minus j,

where x_I is the optimal report for h_I as in PEX2. Apply next with R(x_S)−R(x_I) on each summand. Lipschitz continuity bounds the diagonal sum by the previous display times 36, while the off-diagonals cost O(m√D). Hence replacing reports termwise by x_I in the coupling costs O(t √(g+m/√D)) by Cauchy–Schwarz against F_S projected onto the range of I tensor V, whose summed squared projection is 3D.

For the remaining contraction fix I and sum over appended j. To see the signs explicitly let d be the occupied auxiliary wedge and A_z an output column for a tail basis mode. Then

    Σ_{j outside I} ε(I+j,j) ⟨(A_z wedge d) wedge b', e_{I+j}⟩ ⟨e_j,b⟩
      = ⟨(A_z wedge d) wedge b', e_I wedge b⟩
      = ⟨A_z wedge d,e_I⟩ ⟨b',b⟩.

Here b,b' denote output register columns, inner products linear in the second slot. The last equality expands the determinant along b, orthogonal to every A and auxiliary column. Thus only the Tr U_k contraction of PEX2 remains (or its conjugate), bounded before normalization by 27D/√M using the Z frame. Subtract g and absorb O(t√g) by square completion. This proves the bound. Countable outputs follow by square summability. For a finite array of k tested modes against an independent gauge-invariant quasifree background, only their at most k independent projections off the banks enter the counts. Diagonalize the compressed background covariance there. Wick determinants coincide with those of independent Bernoulli occupations in that basis, hence give the same state since normal monomials span the finite algebra. This realizes a mixture with r≤k even for an infinite sea.

## Next decision · OPEN

At extensive aperture and enough occupied modes both bounds become inconclusive. Determine whether occupied Slater supplies can ever recover the leading term, or whether a stronger cancellation holds uniformly. Neither necessity proves sufficiency or a hardware advantage. No priority claim.
