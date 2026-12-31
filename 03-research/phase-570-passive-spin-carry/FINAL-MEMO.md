# CLOSED · Passive collective protection of the streaming carry

## Record check

[569-1](../phase-569-leakage-symmetrization/FINAL-MEMO.md) reopens by changing the physical memory and restricting its noise. [Search limits](bibliography/README.md). The spin multiplicity construction is background mathematics. Resource and perturbation budgets selected after design. Priority OPEN.

## PSC1 · PROVED · Six spins for the collective algebra

Use n distinguishable sites with one electron in each of n orthogonal spatial orbitals. Fixing site order identifies the singly occupied CAR sector with n spin halves: ordered creation products of spin basis vectors are orthonormal by the anticommutation relations. On this sector the even on-site spin bilinears act as the corresponding tensor factors since the two ordering signs cancel. No hopping or double occupation is allowed during protected operation.

Let J_z count half the up-minus-down imbalance, J_+ flip down to up summed over sites and J_− be its adjoint. Direct two-by-two multiplication gives [J_+,J_−]=2J_z and [J_z,J_±]=±J_±. In weight j=n/2−k≥0 choose an orthonormal basis of ker J_+. For a highest vector v there, commuting J_+ through r lowerings gives

    J_+ J_−^r v = r(2j−r+1) J_−^(r−1) v.

Taking inner products gives the squared norm recursion, so the ladder ends after 2j lowerings. Normalized ladders from orthogonal vectors remain orthogonal by the same identity. For distinct highest weights, move lowerings off the higher ladder until a raising hits the lower highest vector, giving zero at common weight. The ladders exhaust the space: an invariant orthogonal complement would have a highest remaining weight, necessarily nonnegative by the first norm identity, contradicting inclusion of its highest vector. Thus the number of ladders at j is the dimension difference between that weight and the next higher one,

    m(n,k)=binom(n,k)−binom(n,k−1).

The collective algebra acts as identity on the multiplicity and as the same spin matrices on each ladder. Conversely J²=J_z²+J_z+J_−J_+ acts as j(j+1) by the recursion. Polynomial interpolation isolates each spin block, then each weight via J_z, and the nonzero ladder steps generate all matrix units within the spin factor. Consequently the commutant consists exactly of independent full multiplicity matrices times spin identities. A unital logical matrix algebra of size eight on a nonzero reducing code requires at least eight multiplicities in some block: in that block the eight diagonal logical projections must have equal positive rank by the off-diagonal units.

The [count](experiments/passive.txt) gives a maximum of five through n=5. At n=6 the spin-one block has nine copies. Select eight multiplicities as the logical carry and retain the three-dimensional spin factor as an unobserved auxiliary system. Six sites are minimal for this passive subsystem task under the full collective algebra. A single fixed loss generator or a code with active recovery is a different task.

## PSC2 · CONDITIONAL · Loss and gates on the same instrument

During a spectral attempt let each site have the same bounded piecewise continuous spin Hamiltonian h(t) and positive two-by-two loss rate G(t). Use independent local loss channels with jump amplitudes given by the rows of √G acting on a site's spin into its empty state. Thus the no-jump generator on the occupied sector is the sum of local copies of −ih−G/2. A hole is persistent: no refill and no coherent return. The model permits arbitrary common time variation and noncommutation at different times. It excludes collective emission terms mixing site indices.

On the spin-one block write G=g I+b·σ, g≥|b|. The summed rate is 6g I+2b·J. Its largest eigenvalue is 6g+2|b| since a common spin rotation aligns b with z (diagonalize G on one spin and apply that unitary on all sites). Equivalently this is 2 tr G+2‖G‖. If its time integral is at most 0.45, the no-jump squared norm is at least exp(−0.45)>0.63 by integrating the differential norm inequality. This allows anisotropy and does not require knowing the spin axis.

Implement each [SSA2](../phase-566-streaming-spectral-audit/FINAL-MEMO.md) carry and working-bit unitary on the selected multiplicities and bit, tensored with identity on the spin ladder. Extend by identity elsewhere. Its spectral logarithm defines a bounded Hermitian gate generator commuting with all collective spin operators. Such a generator can in principle be expanded in spin Pauli products by trace orthogonality and hence in number-preserving products of on-site bilinears. This grants many-site interactions, not a synthesis from available two-site couplers. The remaining bit controls, electron delays and measurements act outside the ladder. Initialize the spin factor independently of signal and logical memory. Use a fixed padded schedule and common rates independent of the transcript. The full no-jump evolution then factors into the original continuum instrument and a spin-only contraction: this follows by differentiating the tensor product during gates and commuting the factor past every bit readout. Hence all bin and click probabilities on that branch acquire the same unnormalized survival factor. This argument includes the measurement process rather than just idle storage.

## PSC3 · CONDITIONAL · Broken symmetry and flags

Allow an additional bounded difference of no-jump generators on the occupied sector with integral of operator norm at most ε=0.00005, requiring both propagators to be contractions and jumps to remain persistent. For example it suffices to integrate Σ_i(‖δh_i‖+‖δG_i‖/2) below ε. Variation of constants gives norm error at most ε by bounding the two propagators on either side of the difference by one. Include transcript registers as in LSY2 and telescope intervals, with the same bound for joint electron inputs. Ideal logical controls and existing SCB error allocations are as in LSY3.

Read total occupation at the end, using the four conditional monitor checks of LSY3. Under those assumptions the no-jump alarm amplitude at outside population ≥0.00032 is at least 0.014−ε before the technical allowance. The [exact check](checks/passive.py) gives 0.99(0.014−ε)² above the HMA2 required pre-allowance floor. The clean alarm ceiling including technical and missed-jump allowances is below 489 ppb. Thus both [HMA2](../phase-568-heralded-memory-audit/FINAL-MEMO.md) errors remain below 0.005 under the inherited source, detector and pilot contracts.

This removes the 237568 averaging intervals of LSY3 in this model. It uses six occupied spin sites plus a working bit and a number monitor, with the original 58 feedback rounds. There is no demonstrated reduction in total physical gate count, latency or power.

## PSC4 · NO-GO · Independent spin noise

Allow arbitrary independent local Hamiltonians. Products of their Pauli generators span the full matrix algebra by tensor-product trace orthogonality. Its commutant is scalar and it has no proper nonzero reducing subspace, so no nontrivial passive multiplicity survives in this representation. An occupation monitor cannot detect such rotations. This does not exclude bounded perturbations under PSC3.

## OPEN

Replace the granted many-site logical generators by a constructive exchange or other limited-body control model. Price the resulting time against the integrated loss budget. No hardware or priority verdict follows.
