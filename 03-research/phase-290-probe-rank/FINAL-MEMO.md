# CLOSED · Two incident directions suffice for a hidden coherence test

## Record check

[289-1](../phase-289-thermal-response/FINAL-MEMO.md) reopens with variable incident direction. [GW1](../phase-091-paired-mixture-witness/FINAL-MEMO.md) supplies the direct fidelity bound. Here the hidden pair is never read directly. [Search](bibliography/). Priority OPEN.

## PRK1 · NO-GO · One incident direction

Fix four orthogonal bath inputs, four counted outputs, a passive unitary with all remaining inputs source ports and no extra loss. Rank means rank of the entire source-to-counted matrix, fixed across trials. Record the unnormalized one-charge block by arbitrary terminal rotations and pool all other events. Use vacuum or one independent incident particle per copy. The target bath has exactly two particles.

At rank zero no single occurs. At rank one the bath transfer has singular values 1,1,1,s by row unitarity. In singular coordinates only bath orbital e of transmission amplitude s can leak. The complementary three orbitals pass perfectly. Split the bath into e wedged with one complementary orbital and two complementary particles. The latter branch always puts at least two particles in the terminal, even with the source present. All interference between branches is therefore invisible. Dephasing the e occupation preserves every allowed law, including adaptive schedules on fresh copies. Each resulting block is a mixture of Slaters. Indeed every two-vector in three dimensions lies in the exterior square of a plane by unitary rotation of its Hodge dual. Thus even a pure target always admits a convex Gaussian substitute. This obstruction does not cover extra loss ports or retuning the coupled subspace.

## PRK2 · PROVED · Sharp rank and sharp Gaussian score

Write bath rails A and B of dimension two each. Pass B intact. Mix each A orbital with its corresponding source on the same splitter, bath transmission 1−t and source transmission t in probability. The discarded row is (√t,−√(1−t)) in bath, source order. Fix 0<t<1. These four bath packets can be any orthonormal functions in a bounded time interval, with matching source copies. Extend the splitter by identity on orthogonal complements. Only the four counted modes enter. This is an ideal mode unitary, without a causal hardware claim.

For an arbitrary bath density let R be its unnormalized one-A one-B compression. Pick axis i uniformly among X,Y,Z (usual Pauli matrices), and sign a uniformly. Inject the A spinor of eigenvalue a through the source. Record b if exactly one particle arrives in total and it is in the B eigenmode b of axis i. Otherwise score zero. On success score −s_i a b with s=(1,−1,1).

Exactly one B must be present initially. Two A particles plus probe cannot fit into two discarded ports. Zero A gives probability (1−t) times the B outcome weight in that sector, independent of a, hence cancels. Different total numbers cannot interfere. For one A with spinor w both particles must exit discarded. Their determinant amplitude has squared modulus t(1−t)|det(w,u_a)|², selecting the opposite spinor. By polarization the effect on R is t(1−t) times the product of projectors onto −a and b. Consequently the unconditional score mean is

    μ = t(1−t) tr[R (XX−YY+ZZ)] / 6
      = t(1−t) (4F−p) / 6,

where p=tr R and F is the weight of Φ=(00+11)/√2 in A-before-B order. The second identity follows by multiplying the Pauli matrices. GW1 after a local sign flip gives F≤1/2 for all convex Gaussian baths, including pairing and number fluctuations. Since p≥F the ceiling is t(1−t)/4. It is attained by the product of two normalized vacuum-plus-pair factors on A0 B0 and A1 B1 (each factor is Gaussian since the annihilators a−b† and b+a† kill it). The target Φ has p=F=1 and attains t(1−t)/2. This proves rank two sufficient for existence, without universal tomography. Equal splitting maximizes this score gap by completing the square.

## PRK3 · CONDITIONAL · Trials

For independent fresh copies, trusted settings and ideal counters at equal splitting, threshold 3/32 separates means ≤1/16 and 1/8. For either tail the centered log moment generating function has second derivative at most one by tilted variance on [−1,1], and vanishes with its derivative at zero. Exponential Markov optimized at 1/32 gives error ≤ exp(−3125/64) per side at 100000 shots. [Check](checks/ports.py) enumerates the target determinants using exactly representable small Gaussian integers and rational thresholds. [Output](experiments/ports.txt).

## OPEN

This excludes a trusted preparation class. An unrestricted classical table can sample each setting law. No contextuality, calibration budget or macroscopic reconstruction claim follows. Next determine how unmonitored loss on the previously perfect complement changes the rank obstruction.
