# CLOSED · The logarithmic price of binary dephasing
## Record check
[Screen](bibliography/). Reopen [1605 B–C](../phase-1605-phase-clock/FINAL-MEMO.md) with independent interrogation noise. The two-qubit implementation uses [566 A–B](../phase-566-streaming-spectral-audit/FINAL-MEMO.md) techniques. Numerical operating points selected after bounding. The logarithmic law concerns a specified phase encoding, not a universal metrology bound.

## BD1606A · PROVED · Sharp clock frontier
Use one register of m bits, D=2^m, generator j=0,…,D−1 in binary order. Bit i receives 2^i sequential uses of the stationary phase φ, each multiplying its off-diagonal by visibility r in (0,1] in addition to the phase. Noise is independent across uses. No interleaved correction or re-encoding. A noiseless ancilla independent of φ and any final POVM are allowed. Evaluate worst expected squared chord distance of a unit-circle estimate. Let W be the real symmetric path matrix with zero diagonal and entries W(j,j+1)=w_j/2 where

    w_j = r^[j XOR (j+1)] = r^(2^(1+ν₂(j+1))−1).

Here ν₂ counts trailing binary zeros. The exponent sums the interrogation lengths of exactly the bits changed by the increment. The minimax loss equals 2(1−λ_max(W)).

Indeed grant a purification and write the input as Σ a_j |j⟩|u_j⟩ with unit conditional vectors and nonnegative normalized amplitudes. Average the first harmonic of estimation error over uniform φ. Only adjacent coherences remain. Each measurement first moment between two normalized vectors has magnitude at most one by effect Cauchy–Schwarz followed by scalar Cauchy–Schwarz and normalization. Thus the real average is at most Σ w_j a_j a_{j+1}. Maximization gives the largest eigenvalue by the Rayleigh principle (absolute values cannot decrease the form). Its maximizing nonnegative vector is strictly positive by the eigen-equations and connectivity, and unique after normalization since the first coordinate determines all others by recurrence. Equality in the average bound requires these norms and real aligned adjacent moments of modulus one, and worst-case equality additionally requires constant loss. They are achieved without ancilla by the covariant Fourier measurement with amplitude row exp(−ijψ) against dψ/(2π), normalized by Fourier orthogonality. Equivalently use a D-point Fourier grid shifted randomly by zero or half a bin, which gives the uniform 2D grid and cancels wrap in the first harmonic. At r=1 the usual positive sine eigenvector gives loss 2(1−cos(π/(D+1))).

## BD1606B · PROVED · Weak noise with optimized length
Write γ=−log r. As γ decreases to zero the infimum over positive integer m of the loss in A is

    γ log₂(1/γ) + O(γ).

For the upper bound use m=ceil(log₂(1/γ)/2), D=2^m and a_j=√(2/D) sin(πj/D). The adjacent products sum to cos(π/D), by the sine recurrence and zero endpoints 0,D. For each l=0,…,m−1 the sum over edges with 2^l dividing j+1 is cos(π/D)/2^l. Include the zero terminal product at D and expand the product as [cos(π/D)−cos((2j+1)π/D)]/D. The sampled oscillating cosine sums to zero over D/2^l≥2 equally spaced phases. Now the carry exponent equals Σ_{l=0}^{m−1} 2^l 1_{2^l divides j+1} on internal edges. Therefore its weighted sum is m cos(π/D). Since 1−exp(−u)≤u, loss is at most π²/D²+2γm. This proves the upper order with the stated leading constant.

For the lower bound extend any normalized nonnegative vector by zero to all integers. Put E=Σ(a_{j+1}−a_j)² and b_j=a_j a_{j+1}. Then Σ b=1−E/2 and Σ|b_{j+1}−b_j|≤2√E by factoring out a_{j+1} and applying Cauchy–Schwarz. In any residue class modulo q,

    |q Σ_class b − Σ b| ≤ 2q√E,

by grouping consecutive length-q blocks and comparing the selected entry with every entry in that block. Choose L=floor(log₂(1/γ)/2). Truncate the carry sum to l=0,…,L−1 and call it H_j, even if m<L (terms beyond m vanish on internal edges). Then

    Σ b H ≥ L(1−E/2) − 2·2^L √E,
    Σ b H² ≤ 4^L.

The exact loss E+2Σ b(1−w) is at least E+2γΣ bH−γ²Σ bH² by monotonicity and the quadratic exponential bound. For γL≤1/2 this is at least 2γL−9γ since E/2−4γ2^L√E≥−8γ²4^L and γ²4^L≤γ. This is uniform in m, including vectors localized to avoid long carries.

The logarithm is architecture dependent. In a path clock where branch j traverses the first j of the same independent random phase steps and all later storage is noiseless, adjacent branches differ by only one step. All adjacent weights are r, giving infimum 2(1−r) by A with constant weights. Equating these two noise models would falsely promote a binary cost to a universal law.

## BD1606C · PROVED · Two live qubits
Use the upper sine probe with m=9. Across each high-to-low binary cut j=2^k u+v the sine addition formula factors the amplitudes into two products, so every suffix span has dimension at most two. At an interior cut with at least two rows and columns the first two by two minor has nonzero determinant by the zero at j=0 and positive off-diagonal entries. Thus two memory dimensions are necessary for exact one-way pure generation at such a cut. Choose orthonormal suffix bases; expanding each parent basis in next bit times child basis defines an isometry by preservation of inner products. Extend it to a unitary on a memory qubit and a fresh work bit initialized to zero. The final suffix is scalar.

Emit from highest power down. Interrogate the work qubit 2^i times, then measure it and reset. For grid shift δ=0 or 1/2 in bin units, at step s=0,…,8 with bit i=8−s and previously obtained low s output bits denoting b, use rows

    2^(−1/2) [1, (−1)^y exp(−2πi(b+δ)/2^(s+1))],   y=0,1.

Append y at output position s. Multiplying the rows gives exactly the shifted Fourier row since higher output bits contribute integer phase cycles. Future isometries act only on memory and fresh work, so the earlier local channels and readouts commute past them in the unrolled circuit for each fixed outcome string. This proves equivalence with the noisy register, including conditional memory updates. No claim is made about preparing the exact noisy eigenvector with this memory.

Two dual-rail electrons suffice as logical registers if arbitrary number-preserving two-qubit gates, work readout and refresh preserving memory are available. This means four active logical rails, not a count of all device modes. The nine classical bits and feedforward are additional. Storage faults of the memory are distinct from independent phase noise on the work qubit.

## BD1606D · PROVED · Finite comparison and failure regime
Keep the common gain box, η=.999, independent standard and symmetric opposite-label errors up to .01 in 1605. Assume 511 interrogations plus 39 auxiliary slots (four per bit for preparation gate, basis change, readout and reset, plus three initialization and completion slots). Assume heralded, state-independent survival .999 per complete slot across live hardware, independent of dephasing, with fresh independent attempts. This is an aggregate assumption, not per-electron survival. Retain the 22-attempt cap, discarding failed records. Charge 550 slots even for an early abort. For r≥.999999, the argument of B using 1−r^h≤h(1−r) gives chord error ≤(22/7)²/512²+18·10^−6. Insert this in the bias bound of 1605 C, with μ and failure probability recomputed at cost 550. The [certificate](checks/local.py) yields total risk <.010051 versus >.01006 for the oracle separable class. The small margin should not be extrapolated to unmodeled gate errors.

Conversely at r=.999 even one perfect-survival nine-bit binary interrogation with arbitrary initial state and measurement has optimal chord error >.012556 by E. For the orbit in 1605 A, grant the receiver the rotated source exactly. Under uniform phase let u be the posterior first phase moment given the reference. The minimum posterior squared risk for the two disk coordinates is 2(1−|u|²), at least 2(1−|u|), the conditional optimal unit chord risk. The uniform-prior optimum in A equals its minimax value, so this also obstructs total risk ≤.01006 with one such reference. The argument covers retries carrying no phase data from failures. It does not cover pooling multiple successful probes or measurements outside the binary encoding.

## BD1606E · NUMERICAL · Certificate
[Output](experiments/local.txt) reports lower bounds on chord risk by positive definiteness of (2−loss)I−2W. Start with pivot 2−loss, repeatedly subtract w_j² divided by the preceding pivot from 2−loss. Rounding each pivot down to a multiple of 10^−24 gives lower bounds by monotonicity while positive. Only positive completed tests certify a floor. At r=.999999 the optimum lies between 55 and 56 millionths, the latter by the streamed construction. All gates and priority OPEN. Next test joint resource bounds with memory faults or multiple short clocks, without treating saturation of the binary law as a universal ceiling.
