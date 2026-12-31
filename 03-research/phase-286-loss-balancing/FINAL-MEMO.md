# CLOSED · Balancing a loss layer without measuring its eigenvalues

## Record check

[285-1](../phase-285-lossy-router/FINAL-MEMO.md) reopens for unequal transmission. Compare [PRC1](../phase-146-passive-rail-code/FINAL-MEMO.md) and [EMR3](../phase-283-packet-emission/FINAL-MEMO.md). [Search](bibliography/). This is a passive compression argument related to error correction and unitary averaging. Priority OPEN.

## BAL1 · PROVED · Exact width of a matched compression

Use n parallel replicas of the same unknown one-particle amplitude contraction. Each carries a single traversal. A fixed passive isometry V encodes k logical modes, with vacuum on unused inputs. Undo it after the loss layer and discard orthogonal outputs. The target is scalar transfer for all amplitudes in the family. Assume the amplitudes span the complex matrix algebra

    ⊕_s (M_{d_s} ⊗ I_{m_s})

as a vector space. A neighborhood of positive scalar attenuators with arbitrary sufficiently small Hermitian perturbations in that algebra suffices by linearity. Prescribe scalar response Σ tr(σ_s A_s) for input blocks A_s, with σ_s positive and summed traces one. The minimum replica count is

    max_s ceil(k rank(σ_s)/m_s).

Indeed after grouping replicas the multiplicity is n m_s. Write the s component of each orthonormal code column j as Σ_i |i⟩⊗v_{sij}. Testing matrix units requires ⟨v_{sij},v_{slh}⟩=δ_jh (σ_s)_{li}. The required Gram matrix has rank k rank(σ_s), proving necessity. Conversely choose these vectors by Gram factorization independently in each block. Their assembled columns are orthonormal by normalization and meet every matrix-unit test. Any scalar compression yields such a positive normalized functional by taking one diagonal matrix element. This proves the general statement for the specified architecture.

For equal treatment of three unknown diagonal amplitudes n=3 is necessary and sufficient. Split equally among three replicas, cyclically permute paths by the replica index and undo the permutations before recombining. Each logical path sees the arithmetic mean of the three amplitudes.
For an unknown positive three-by-three contraction and normalized trace response, n=9. For example split among the nine cyclic shift and clock products. Averaging clock conjugations cancels off-diagonals by the sum of cube roots and averaging shifts equalizes the diagonal. This requires nine or twenty-seven physical modes respectively in the loss layer, but only three at the separate phase plate. It uses one excitation across replicas, not independent signal copies. Neither construction corrects arbitrary unrelated attenuators.

With vacuum loss ports, scalar amplitude λ induces ordinary pure loss of intensity |λ|²: the residual CAR rows are orthogonal and have common squared norm 1−|λ|², and their vacuum law is invariant under orthogonalization. The guarantee of LPR2 transfers when |λ|²≥.85. For example amplitudes (.77,1,1) allow one path with intensity .5929. Replication must be physically available, and no ancillary bath excitation may replace vacuum in this argument.

## BAL2 · NO-GO · Inseparable phase and loss

Suppose one traversal instead multiplies each path by a_j exp(iθ_j) with independent unknown positive a_j varying on an open set. If a fixed encoder and decoder equalize these diagonal losses to a scalar at θ=0 for all a, their compressed coefficient of each path projector must itself be scalar by subtracting two settings. Hence at arbitrary θ the transfer is still scalar. It cannot implement the relative phase plate. This argument also works for different fixed input and output maps and any number of identical parallel replicas. The scalar can depend on phase and convey intensity information. The obstruction is to preserving the intended relative unitary, not to every possible inference experiment.

## BAL3 · CONDITIONAL · Imperfect copies

Put the matched block before the phase plate and retain LPR1's forward and return tolerances. Assume frequency-independent positive contractions A_j within operator norm 10⁻⁷ of one common positive contraction A in the selected family. These parameters may change between attempts on the same predetermined terms as LPR2. Require the actual compressed T to have λ=||T||≥√.85. No individual eigenvalues enter the estimator.

The norm of a direct sum is the maximum block norm, so T is within 10⁻⁷ of the ideal scalar compression. Factor T=λB. Positivity and eigenvalue spread give ||I−B||≤2·10⁻⁷/.92. This factors the vacuum channel too: cascading vacuum contractions realizes the product amplitude and the remaining vacuum rows have the prescribed Gram matrix. Move the common factor through the downstream passive optics as in LPR2. The residual B adds at most its norm deviation to the in-band return error by contraction. For the compression to packets, triangular comparison with the original matched link adds at most ||I−B|| directly because the new perturbation is uniform at all frequencies and both packet maps are contractions. Thus the original mixed-term allowance is used only for the unperturbed link.

The [check](checks/balance.py) repeats the LPR2 proof with pre-attenuation variation .00000677, including conditional selection weights and all 100000 attempts. The common scalar √.85 with perfect copies remains an allowed worst-case submodel. The [receipt](experiments/balance.txt) gives upper integrated risk .000224851 versus separable lower .000224886 rad². The narrow margin and stringent copy tolerance make this a sufficient mathematical example only.

## OPEN

Can differential attenuation be mitigated at a single phase-bearing layer without exact equalization, even when no replica of the apparatus is available?
