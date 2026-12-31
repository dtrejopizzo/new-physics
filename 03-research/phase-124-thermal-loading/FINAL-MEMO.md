# CLOSED · The passive loading frontier at fixed reservoir spectrum

## Record check

[Design](DESIGN.md), [thermodynamic context](bibliography/), [REC1–3](../phase-123-reference-entropy/FINAL-MEMO.md), [DTW1–3](../phase-121-detuned-windows/FINAL-MEMO.md). The control variable is now a loading unitary on a specified reservoir. This compares resource classes without assigning an unmeasured work value to a voltage waveform.

## TLF1 · PROVED · Same starting state and ledger

Use positive temperature and express grand energies and mean work in units k_B Θ, relative to the chemical potential. Two register orbitals start degenerate at zero with independent fair occupation. The reservoir consists of N pairs at energies ±e_i with 0<e_1≤...≤e_N. The entire initial state is the product Gibbs state of the bare quadratic H. No supplied pure path or hidden low-entropy mode. Loading uses a cyclic Hamiltonian drive with the couplings off and H restored at the end. The charged amount W is the increase in expectation of H, equal to integrated mean work by differentiating the energy along a differentiable closed evolution and using cyclicity of the finite trace. For discontinuous changes include the quench expectation jumps. The auxiliary register is isolated from the reservoir for the subsequent test.

For each trial fix the same downstream controlled π phase on a balanced register mode, sign readout and number-difference test as in DTW2. With pre-gate imbalance b the ideal branch score is b (the gate swaps populations) and the corrected phase score is one. Basis changes on the degenerate pair are included. At the end blindly exchange the used reservoir and register against fresh thermal systems of the same bare spectrum, by energy-conserving swaps, and discard the spent systems into the thermal sink without work credit. This closes local state reset under an ideal unlimited sink convention. Entropy and correlations exported to the sink have not disappeared. A fixed classical storage policy can reset each allocated degenerate bit by first randomizing and then quasistatically lifting one level to infinity, returning it empty to degeneracy. The limiting work in these units is the integral of 1/(1+exp x) from zero to infinity, equal to log 2. Use the same number of bits regardless of outcomes. This is a common charge, not an optimal finite-time erase claim. The prepared signal, control hardware dissipation and external interpretation of reports are outside this loading ledger. Equal controls on degenerate modes can be idealized as zero net bare energy changes with couplings turned off. This convention does not identify electrical costs or throughput.

For any loading unitary the relative entropy of the final total state to the initial Gibbs state equals W, by entropy preservation. Partial trace and REC2 imply W≥2j(|b|). The difference from register divergence is precisely reservoir divergence plus mutual information, by expanding all logs against the initial product state. This identifies the resources lost in blind disposal.

## TLF2 · PROVED · Exact quadratic-control optimum

Allow any one-particle unitary lifted to the fermionic Fock space. Put b_i=tanh(e_i/2), b_0=0. For desired b≥0 the minimum is

    W_min(b)=sum_{i=1}^k e_i (b_i−b_{i−1}) + e_{k+1}(b−b_k)
              for b_k ≤ b ≤ b_{k+1}, 0≤k<N.

Repeated zero-length segments may be removed. No b>b_N is feasible. Negative b costs the same by exchanging register labels.

To prove it, order the one-body Gibbs occupations from largest to smallest. For a cost H−s Z with Z the register difference and s≥0, the least expectation pairs those occupations with increasing tilted energies. Indeed the first l tilted levels receive total occupation at most the sum of the first l ordered occupations since squared unitary entries supply weights at most one summing to l. Summation by parts gives the minimum, attained by a permutation. For e_k<s<e_{k+1} the register receives occupations of pair k (the fair pair if k=0). Each reservoir pair i≤k receives the preceding pair. Its energy rises by e_i(b_i−b_{i−1}). Remaining pairs stay fixed. At s=e_{k+1} the tilted register and next pair tie on each side. Equal partial rotations on the two ties with squared sine (b−b_k)/(b_{k+1}−b_k) interpolate exactly at the same tilted minimum. This proves the claimed lower bound at each b and attains it. For repeated energies take one representative of each distinct pair and leave the rest unchanged. The extremal occupation difference cannot exceed b_N by the one-body spectral bounds. Classical random mixtures of such unitaries do not improve the convex frontier.

## TLF3 · PROVED · Matched rivals and limiting cost

At the vertices a single pair costs e b for b=tanh(e/2). A finer ladder strictly lowers that price at the same b if it introduces an intermediate positive step. The formula is the upper endpoint sum for the integral of 2 artanh u from zero to b, equal to 2j(b). For any fixed b<1 and a ladder ending at b of maximum bias step Δ, the excess is at most 2Δ artanh b by telescoping endpoint differences. This proves convergence at increasing mode count without guaranteeing bounded time or complexity.

Moreover any gauge-invariant quasifree two-mode terminal density is determined by its one-body matrix. For the same finite passive reservoir the tilted sorting proof prices its observable imbalance, not exact equality of every covariance entry. In particular the frontier loads independent occupations (1±b)/2, giving the optimal score pair at that budget, regardless of whether the stream record had residual off-diagonal coherence. Matching these means alone does not match all outcome probabilities.

## Boundary

The unbounded spectrum of the full thermal stream does not provide isolated modes for free. Conversely the finite ladder excludes continuum operations, time and interaction effects. Next challenge the extremal passive contrast with a charge-conserving interacting load under the same spectral and work caps, then embed the test in finite-width thermal bands.
