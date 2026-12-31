# CLOSED · A coherent control defeats the fixed PPS4 estimator

## Record check

[516-1](../phase-516-paid-pauli-separation/FINAL-MEMO.md) reopens for a stronger comparator. [Search](bibliography/). Priority OPEN. Mode basis, sparse cut, efficiency budgets and adversarial packet selected after design. Randomized tomography and measurement dilation are background techniques. Compare worst-case RMS Hilbert-Schmidt loss on the **same** PPS1 continuum class at 100000 total electrons. Match electron count only. The hardware assumptions differ.

## SCC1 · PROVED · Risk floor from the output space

PPS4 uses the TPRX2 physical projection to matrices supported on the Fourier modes exp(ijx), |j|≤8, in L²([−π,π],dx/(2π)). Let P be this projection on vectors. Take f=√2 cos(x/2), g=√2 sin(9x). They are orthogonal by parity, vanish at the band edges, and have orthogonal derivatives of squared norms 1/4 and 81 respectively. With l=4/323 the packet ψ=√(1−l)f+√l g has second time moment exactly 5/4 by the zero-extension derivative identity. Since Pg=0, its projected mass is at most 1−l. Every matrix supported there has squared error from the pure projector at least

    1−‖Pψ‖⁴ ≥ 2l−l²

by orthogonal compression in Hilbert-Schmidt space. Thus PPS4 has worst RMS above .156889 independently of apparatus or sample noise. This is a lower bound on the actual specified estimator, not a comparison of two upper bounds. It does not lower bound other reconstructions from the same records.

## SCC2 · PROVED · Signal-only randomized measurements

Use the Dirichlet modes e_j=√2 sin(j(x+π)/2) for j≥1 in the same envelope band. Their derivative identity gives Σ j²ρ_jj≤5 on every PPS1 state. Positivity implies Σ i²j² |ρ_ij|²≤25. Keep entries ij≤R (product of positive integer indices) inside the first R modes. Squared omitted mass is at most 25/(R+1)².

Assume a trusted coherent mode sorter, exact relative phases, and a common independent detection probability η on retained modes. No phase-sensitive external electron is required during signal shots. Outside-subspace outcomes and losses both give zero. Use b signal copies measured directly in the mode basis for the retained diagonals. For each of a separate fresh signal copies use a basis with vectors

    v_k(j)=z_j exp(2πi jk/R)/√R,   k=0,...,R−1,

where the z_j are fresh independent uniform fourth roots of unity. Implement by a diagonal phase command and a discrete Fourier transform after sorting. For a retained off-diagonal i,j score R v_k(i) conj(v_k(j)) on a click k. Its expectation is ηρ_ij: expand the Born probability and average z_i conj(z_j) conj(z_l) z_m. For i≠j the only surviving indices are l=i and m=j, with the Fourier phases cancelling. Its squared modulus on detection is one. The direct diagonal scores are indicators, with total second moment ≤η. No covariance assumption between entries is needed because squared Frobenius error sums their individual squared errors.

Divide the score means by η if known. Fill omitted entries with zeros. With D_R=Σ_{i=1}^R floor(R/i)−floor(√R) retained off-diagonal entries, total squared risk is at most

    25/(R+1)² + (D_R/a+1/b)/η.

For physical output project onto the full convex PPS1 density class. It is compact in Hilbert-Schmidt norm by uniform trace tails ≤5/(J+1)² beyond mode J and finite-dimensional compression. In detail the omitted squared kernel tail is at most twice the omitted probability by positivity. A limit preserves positivity, trace one by the uniform tail, and the moment bound by finite partial sums. Projection cannot increase error. A finite implementation is also possible: replacing all population beyond R by ground-mode mass and dropping its coherences preserves the moment bound. For the raw estimate supported in R modes this replacement of a candidate density need not reduce its objective, so instead use the following finite projection. Project onto all trace-one densities in the first R modes without the moment constraint. The projection of the compressed truth adds its missing trace times I/R. As in TPRX2, the triangle inequality costs at most 5/((R+1)²√R) extra RMS. This implementation returns a physical state without requiring it to obey the prior.

## SCC3 · PROVED · Paid efficiency and strict separation

Spend p independent electrons in a known retained mode to estimate η from clicks. Require only stationary η≥η₀=.25. Project the observed fraction onto [η₀,1] and divide by this estimate instead of η. For the gain g=η/η̂, E(g−1)²≤G²=1/(4pη₀²). Conditional noise is centered, E g²≤(1+G)² and retained squared norm is ≤1. Thus the squared risk before projection is at most

    25/(R+1)² + G² + (1+G)² (D_R/a+1/b)/η₀.

Use R=64, D_R=272, p=10000, a=85000, b=5000. The [check](checks/control.py) and [output](experiments/control.txt) give RMS below .143062 for full-class projection and below .144 including the finite projection penalty. The first rows separately report the known-efficiency calculation at R=100. This beats the .156889 floor in SCC1. It also implies that the PPS1 marginal obstruction is not a floor for coherent single-electron measurements. No claim is made about which device is cheaper to fabricate. A stable sorter for 64 coherent modes, relative phase control and a common gain require physical justification.

## SCC4 · PROVED · A general obstruction to an unrestricted comparison

For any fixed auxiliary density σ independent of the source, any joint POVM F on the signal and reference yields a signal POVM by

    E(B)=Σ_j λ_j V_j* F(B) V_j,

where σ has eigenpairs (λ_j,h_j) and V_j embeds ψ as ψ on rail one wedged with h_j on the orthogonal rail. These are isometries by orthogonality. Positivity, weak countable additivity and normalization follow termwise. The Born laws coincide exactly. Conditioning on previous data gives the same result for sequential product experiments with a known response and no coherent memory across signal copies.

Consequently an advantage over **all** unrestricted signal POVMs cannot follow from appending an independent known reference. Implementing the induced POVM can itself require additional resources. Unknown shared response, symmetry restrictions, energy conservation and limitations on coherent mode mixing must be specified before transferring this statement to a physical benchmark. The simulation does not replace two unknown input copies by one.

## OPEN

What is attainable when both receivers obey the same time-translation symmetry, finite control bandwidth and phase reference budget? A comparison charging only electron count misses the control resource exposed by SCC2.
