# CLOSED · Coherence in the order of blocking records
## Record check
[Coverage](bibliography/). DERIVED. Use the [LGC1](../phase-607-local-gibbs-chain/FINAL-MEMO.md) stationary pulse train, −1<r<1, and [LSM1](../phase-605-live-sea-minimax/FINAL-MEMO.md) addition on each target pair. Blocking returns only a local failure symbol, no access to that pair. Other pairs continue through the source. Use independent one-electron injections ρ=(I+xX+yY)/2 on the unit disk. Study the origin. No field bypass. The receiver gets the successful pair or failure, with no access to unused spectator modes. The angle settings below act on the background before injection, not on the unknown input.

## CB1400A · PROVED · Output and a negative control
Read total charge after success. Write V for one electron, D for two and F for failure. Vacuum gives V and exactly ρ. A filled pair gives F. For a one-electron background τ, Pauli antisymmetry gives D with probability 1−tr(ρτ): for pure inputs the squared exterior product is one minus the squared overlap, then extend by mixing. D has the unique filled state. No occupation superselection assumption on the receiver is needed when the incoming background is a mixture of products of local charge eigenstates. The output is then block diagonal. Conditioning on a hidden product gives independent local outcomes and conditioning on the visible word leaves exactly ρ on every V and fixed states elsewhere.

In [CE1399B](../phase-1399-correlated-electron-width/FINAL-MEMO.md) only b,c mix and c is traced out. Conditional on the original occupation string, tracing c makes b diagonal. The remaining product mixture therefore has D probability 1/2 on singly occupied targets independent of x,y. All flags together are blind. Removing the veto alone gives no additional information in that setting.

## CB1400B · PROVED · A coherent background with blind single-slot laws
Instead take consecutive nonoverlapping pairs without spectators. For each pair rotate its two background orbitals so an electron initially on the left is mapped to the positive eigenstate of u_i·(X,Y), and one on the right to the negative eigenstate, with known unit planar u_i. This is a number-preserving two-mode unitary. The one-body background remains I/2. For initial occupation signs a,b=±1 (positive occupied), put z_i=u_i·(x,y). Emissions are

* (−,−) gives V, (+,+) gives F.
* b=−a gives D with probability (1−a z_i)/2 and F otherwise.

Thus the exact flag likelihood is the sum over sign strings of the product of emissions times 1/2 times the product of (1+r s_j s_{j+1})/2 over all edges. Marginally V has probability q=(1+r)/4, D has p=(1−r)/4 and F has 1/2. Each isolated flag is completely blind. At r=0 the entire word is blind. The hidden model simulates the flag experiment classically.

Condition on V at i−1. The preceding right sign is known negative, so the next left sign has mean −r independent of the earlier history. The next probabilities are exactly

V: v=(1+r)²/4,   D: p(1+r z_i),   F: f−pr z_i,   f=1−v−p=(1−r)(2+r)/4.

In reverse order the mean of the adjacent right sign is −r, changing the sign of the D slope. In particular the ordered difference Pr(V,D)−Pr(D,V) on edge i−1,i equals qpr(z_i+z_{i−1}). This is a direct observable at fixed settings. A constant axis makes one component visible. To cover both, use repeating X,Y,Y,X for n divisible by four. The design is palindromic and has same-axis edges of both kinds for n≥8.

## CB1400C · PROVED · Extensive information and nuisance separation
Let P_w be the likelihood above and J=Σ_w (∇P_w)(∇P_w)ᵀ/P_w at zero, using x,y derivatives. This finite expression is exact. Every word is positive at zero. Conditional log-likelihood increments are martingale differences because the probabilities sum to one. Keeping just the positive semidefinite Fisher terms at histories ending in V yields

J ≥ q p r² (1+1/(2+r)) Σ_{i=2}^n u_i u_iᵀ.

The conditional score at those histories includes no hidden derivative from the past because V fixes the last sign. In the palindrome the matrix sum is diag(n/2−1,n/2). Hence the gain is extensive for fixed r≠0. Conversely revealing the initial signs bounds J above by 2p Σ u_i u_iᵀ because a single-occupation pair has conditional scalar Fisher one and the latent law is signal independent.

For unknown r, reversing both the sign string and flag word preserves the prior and negates both signal components in the likelihood for palindromic settings. Thus at zero both signal scores are odd under reversal and the r score even. Their Fisher cross terms vanish. The r score has positive variance already from V frequency in a single marginal. No local Schur-complement loss for this nuisance occurs at zero. This is not a finite-sample calibration guarantee or robustness to a drifting rotation.

At r=−9/10 the asymptotic lower bound on extra flag information divided by nq in either direction is p r²(1+1/(2+r))/2 = 32319/88000, about 36.7 percent. It is a lower bound on relative Fisher gain over the vacancy-only benchmark with the same adjacent target pair and axes. The comparator is not optimized over other separations. The input settings and detector resources must be priced separately.

## CB1400D · PROVED · Exact deficit reduction
The optimal information for any one unit direction u is uᵀJu+nq. Indeed flags are available without disturbing the V states and their scores are orthogonal to all conditional record scores. Measure the corresponding Pauli on each V for equality. A joint receiver must price compatibility only on those states. Given an entire flag word, a causal receiver defines a conditional instrument on independent V qubits, since the word law is generated externally and the non-V deliveries are fixed. The conditional derivative acts only on these qubits. Grant flags to the decoder for the converse. For full records the summed deficit relative to the two optima is exactly the mean of the conditional two-spin-direction deficits.

With the independent-projector Schur banks of TM1398, let A be expected total uses and R=E[(number of V minus one)_+]. The grouping and Jensen argument of CE1399C therefore gives

2nq+tr J−F_X−F_Y ≥ R B^(−8A/R)/(216π²)

for R>0, B the dual constant there. Signal-dependent weights are evaluated at the null after the classical score chain rule, not differentiated as fixed weights in the full likelihood. For fixed r and a nonorthogonal environment pair the matching order Θ(n log n) of expected uses for O(√n) summed deficit follows by coding only the V stream and retaining the flags. The symmetric receiver can keep calibration orthogonality because the conditional V state has no r dependence. No claim of a nonclassical witness from flags alone follows.

## Next dependency
Test a background with coherence between distinct pair-charge sectors surviving the delivered instrument. The exact reduction used here can fail when a successful pair remains coherently coupled to a retained spectator. Positive-frequency gating and physical control budgets remain open.
