# CLOSED · Hidden excursions under arbitrary rotations
## Record check
[Screen](bibliography/). Reopen [1689 A](../phase-1689-critical-search/FINAL-MEMO.md) without its reset restriction. The cell split, sign gauge and extension across a window of switch rates were selected during analysis. Priority OPEN.

Retain maximal contrast l=0,h=1/2 under full discarded monitoring, stationary band switching p, n signal slots, independent proportional gain pilots and the entire [1679](../phase-1679-adaptive-bath/FINAL-MEMO.md) one-qubit instrument class. In particular allow arbitrary predictable rotations and partial binary readings, but no extra coherent link. Write t=np and B=n exp(−t). For any fixed K≥0, uniformly on
    |t−log n| ≤ K log log n,
the optimal hard reading order for O(1/n) summed squared error is
    Θ(t²/log(1+t²/B)).
At the center this is Θ(log² n/log log n). The lower argument below does not require phase preservation or resets. The upper construction does use resets.

## EX1690A · PROVED · A cell comparison
On the silent line y=0 at unit gain, fix x and a complete transcript, including control seeds and departing records. In a cell of L consecutive gaps with no intervening memory reading, number gaps 1 through L. The normalized conditional Bloch maps T_i between gaps i and i+1 are real linear contractions: the signal update is unital by [1675 A](../phase-1675-unital-lifetime/FINAL-MEMO.md), and rotations preserve this. Departing scalar factors depend on the fixed history but not the incoming memory or hidden path. Let z be the unit population axis and a_i=zᵀT_i z. All-high gaps give independent fair signs, hence each projects onto z after averaging. From just before gap 1 to just after gap L the cell is a classical binary channel after initial dephasing, with signed transfer ∏a_i.

Split the L−1 transitions into two nearly equal consecutive halves. Choose the half leaving the smaller absolute product outside. For a=∏|a_i| this outside product is at most √a. In the chosen half take k endpoints spaced three gaps apart, including its first available endpoint, so k≥cL and k≥3 for sufficiently large L. For any two endpoints i<j insert a single low excursion at gaps i+2 through j−1, all other gaps high. This keeps both boundary gaps high. The high gap i+1 supplies a fresh fair sign which persists through j−1. Gap j is independently high. Hence the transfer from the population after i to that after j is
    β_ij = average over b=0,1 of zᵀ (R_b T_{j−1}) ... (R_b T_i) z,
where R_b=diag((−1)^b,(−1)^b,1). The leftmost sign does not affect zᵀ. The remaining transitions contribute their usual factors. The initial extra high gap before each excursion is essential: projecting at the last high gap and then reusing its sign as if independent would be invalid.

Set σ_i=sign(a_i), with sign(0)=1. Multiply the output orientation by ∏σ_i, so the baseline transfer is a and the excursion transfer is v_ij β'_ij where v_ij is the outside absolute product (all transitions except i through j−1) and β'_ij uses σ_i R_b T_i in place of R_b T_i throughout. Thus 0≤v_ij≤√a. For each fixed b the β' before averaging form the off-diagonal entries of a unit Gram matrix. Indeed start a real random vector with mean zero and covariance I. At step i apply the contraction C_i=σ_i R_b T_i and add independent centered noise of covariance I−C_i C_iᵀ, obtained by its positive square root on independent fair signs. Covariance stays I, and the z coordinates have precisely these cross moments. Restriction to the chosen indices and averaging b preserve positivity. Testing the all-ones vector yields mean β' over pairs at least −1/(k−1).

For the opposite-output transition, 1−v_ij β'_ij ≥1−√a≥(1−a)/2. For the same-output transition 1+v_ij β'_ij ≥(1+β'_ij)/2, whose pair average is ≥1/4≥(1+a)/8. Consequently the uniform excursion mixture dominates one eighth of the all-high channel entrywise, even at singular transfers. As both channels dephase and prepare in the same basis, their difference at this coefficient is completely positive. This permits arbitrary surrounding instruments. [Checks](experiments/local.txt) test rational controls only.

## EX1690B · PROVED · Transcript domination and inversion
Let M be the hard reading cap. If M≥t² and B≤t² the desired bound follows directly. For B>t² use the all-high lower bound Ω(B) of [1688 A](../phase-1688-rare-residence/FINAL-MEMO.md), equivalent to the stated order there. Otherwise take M<t². Partition the first n−1 gaps into 2J disjoint cells of length floor((n−1)/(2J)), leaving any remainder high, with J=M+ceil(t). At least J cells have no intervening reading on the fixed transcript. In each such cell separately allow either all high or one of the excursions of A. All boundary labels are high, so every excursion multiplies the all-high path weight by exactly (p/(1−p))². Sign averages factor across cells because the boundary signs are fresh, not because the incoming memory is reset. Outside selected cells the high signs are fresh too.

Sum over the restricted paths at this transcript. The selection of cells, halves and endpoints may depend on its controls and on x. This is a pointwise lower bound on a nonnegative likelihood sum, not a conditioning operation used by the receiver. By complete positivity and A each selected cell multiplies the comparison coefficient by at least 1+c p²L². Starting from the stationary all-high weight, the actual density therefore dominates the fictitious all-high density by at least
    c₁ exp(−t+c₂ t²/J).
Here np²=o(1), L is comparable to n/J, and t/J≤1. A bounded number of endpoint slots does not affect constants.

The fictitious model has independent complete dephasing in every gap, so [1675 A](../phase-1675-unital-lifetime/FINAL-MEMO.md) gives Fisher information O(M) including partial instruments. Its cosine-prior risk is ≥c/(M+1). Thus inverse-sample risk forces
    M+1 ≥ c₃ B exp(c₂ t²/J).
In the stated window |log B|=O(log t), so M≤t is impossible for large t. Then J≤3M and, writing u=t²/M, we have u exp(c₄u)≤C t²/B. If u≤1 use u≤C t²/B, and otherwise take logarithms. In either case u≤C' log(1+t²/B), proving necessity.

## EX1690C · PROVED · Matching the full window
Use [1689 B–C](../phase-1689-critical-search/FINAL-MEMO.md) with
    m=ceil(A t²/log(1+t²/B))
for a sufficiently large fixed A. For clarity, m is at least a constant times t²/log t and at most polynomial in t in the specified window. Reserve m individual fallback readings, then m groups of length L=floor((n−m−1)/m). The path bound of 1688 B still applies. In its notation N=mL and r=p/(1−p), with (n−N)p=o(1), Lp=o(1), and 2NLr²≤3t²/m. Therefore
    P(no clean group) ≤ C exp(−t)(1+t²/B)^(3/A) ≤ C' m/n.
For the last step use boundedness of log(1+v)(1+v)^(3/A)/v on v>0 when A>3. Thus fallback risk costs O(1/n). Paired chunks of ceil(m/t) groups still yield P(G<γm)≤exp(−ct) for the clean count G.

All other estimates in 1689 use H=ceil(C₅ log n) rather than a multiple of t, asymptotically equivalent here. Specifically, with k=ceil(12t/log t), (Lp)^k≤n⁻³ since Lp=O(log t/t), binom(m,k)(3Hp)^k≤n⁻³ since m is polylogarithmic, and kH=O(m). The hard cap remains O(m). In the two-scale transfer n/D²=O(mH) is polynomial in t while mD²/F² is at least order t/log t. Thus the exponential tail terms still give O(1/n) risk and the pooled variance costs O(1/(mF²))=O(1/n). The previous paid Y and pilot allocations are unchanged.

This extends the subcritical order through the crossover for maximal contrast. It leaves t−log n growing faster than log log n but below the many-visit threshold, and nonmaximal contrast, unresolved. Next test whether partial monitoring retains the cell comparison. No device validation or independent priority clearance. All gates OPEN.
