# How much charge can a common filter hide?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [rail interface](../phase-2208-role-tags/LAW.md), [window test](../phase-2207-blind-windows/LAW.md). Internal derivation. Priority open.

## ME2209A · CONDITIONAL · What reaches the reader
After the trusted rail operations, each physical pointer is either vacuum or a single particle. For role i the occupied temporal state is a positive trace-class operator A_i of trace at most one on a separable Hilbert space H, for example positive-frequency L². The remaining mass is vacuum. Assume the temporal state is independent of the released rail label, conditional on role. Take finitely many roles, product temporal preparations conditional on roles, separate leads, and no accessible purifications. Include dummy and control modes. An output with identical occupied density for each role also has identical vacuum probability. This suffices for the table representation RT2208C at K=1 when no other tag escapes. A lost pointer can retain a fictitious private rail label for decoding a dishonest report because the swap randomization preceded loss.

A common filter cannot consult the role, inject particles, or change the rail bit on success. It may transfer a temporal record into an inaccessible neutral memory. The stricter passive class below uses only a fixed one-body scattering unitary with vacuum ancillas and discarded ports. The metrics count occupied output per attempted pointer, including losses before filtering.

## ME2209B · PROVED · General transmission law
Write D_i=A_i−A_1 for i>1. The largest common transmission is

    q* = max { tr(E A_1) : 0≤E≤I, tr(E D_i)=0 for i>1 }
       = inf over real λ of tr[(A_1 + Σ λ_i D_i)_+].

The first equality follows by pulling the occupied-output projection back to the input one-particle sector, fixing one logical rail. Vacuum cannot produce a success. Conversely, for each incident vector f put √E f into a private memory on the success branch while emitting one particle in a fixed outgoing mode, and send √(I−E) f to a dump particle on failure with public vacuum. Copy the incoming rail coherently to the occupied branch's particle in either case. Use orthogonal success and failure sectors. Inner products add to the input inner product. Vacuum maps to vacuum with a ready memory. This is a charge-preserving isometry and extends to a unitary after padding unused sectors. It gives the same output density at equal transmission. Reset and isolation of the memory are resources.

For completeness the vector of all constraint values and objective values ranges over a compact convex set. From any sequence of effects extract a diagonal subsequence converging on a countable orthonormal basis in matrix elements. The limiting form is bounded between zero and identity and gives an effect. Finite-rank approximation in trace norm gives convergence of all traces. For each ε>0 strictly separate (0,q*+ε) from that set in finite dimensions. The objective coefficient must be positive by comparison with (0,q*). Normalize it to one. Maximizing the resulting linear form over effects gives the positive-part trace by the compact self-adjoint spectral decomposition, attained by the positive spectral projection. This proves the reverse dual bound as ε decreases to zero. The forward bound follows by substitution. No finite dual minimizer is required.

## ME2209C · PROVED · Exact two-packet solution
Let A_1=x²|f><f| and A_2=y²|g><g| with unit vectors, 0<x≤y≤1 and r=|<f,g>|. Choose a global phase so the overlap is real nonnegative. Then

    q* = x²                                           if ry≤x,
         x² y² (1−r²) / (x²+y²−2xyr)                 if ry>x.

A missing input gives zero. For r<1 write g=rf+√(1−r²)e with e orthogonal to f. If ry≤x, saturate the obvious cap x² with E equal to one on f and (x²/y²−r²)/(1−r²) on e, zero elsewhere. If ry>x, let a=||√E f||=√q/x and b=||√E g||=√q/y. Contraction and the triangle inequality imply

    (ra−b)² ≤ ||√E (rf−g)||² ≤ 1−r².

This bound alone is loose. Apply Cauchy to the rejected amplitudes as well:

    r ≤ ab + √((1−a²)(1−b²)).

For q≤rxy the square of the rearranged inequality gives q≤x²y²(1−r²)/(x²+y²−2xyr). Here q≤x²<rxy. Equality is attained by the projection onto the normalized vector

    h ∝ y√(1−r²) f + (x−yr)e.

Indeed x<h,f>=y<h,g> and the squared normalization is x²+y²−2xyr. For r=1 equality of outputs forces (x²−y²)<f,E f>=0, giving the stated branches directly.

## ME2209D · PROVED · Passive cost and randomization
For a fixed passive device the occupied public map is f↦Tf for a contraction T (projection of one-particle scattering). Exact equality at q>0 forces xTf and yTg to be collinear with equal norm. Projecting onto that common output direction reduces the problem to one row of norm at most one. If r<1 its minimum squared row norm at prescribed q is

    q (x²+y²−2xyr)/(x²y²(1−r²)).

Indeed the first coefficient has modulus √q/x and the second must solve the g constraint. Matching the phases minimizes its modulus by the triangle inequality. The normalized row of C attains this bound for both branches. Hence the passive optimum is the rational second expression throughout r<1. For equal survival and orthogonal packets the passive cost is half the available charge.

On any finite packet span of dimension d the general optimum needs no neutral quantum memory if fresh private classical randomness is available. Implement √E on transmitted ports and √(I−E) on dump ports by isometric mode scattering. Apply a uniform random cyclic shift and a uniform random diagonal Fourier phase to the transmitted basis, identically on both rails. The phase average kills off-diagonals and shifts equalize diagonal entries. The result is q I_d/d for every role. The extension to a unitary follows by orthonormal completion, and second quantization acts number conservingly on the fermionic modes. Fresh independent settings are essential for product outputs. This argument does not assert a uniform mixture over infinitely many modes.

## ME2209E · PROVED · Singular approach to identical shapes
Set δ=1−r and Δ=y−x. In the second branch,

    q* = xy(1−δ/2)/(1+Δ²/(2xyδ)).

For fixed unequal survival this tends to zero linearly, with q*/δ tending to 2x²y²/Δ². If both amplitudes tend to s>0 and Δ²/δ tends to finite L, the limit is s²/(1+L/(2s²)). For L=0 this also holds along the first branch, where Δ≤yδ. For divergent ratio the limit is zero. Thus a vanishing survival mismatch can impose a finite transmission cost near coincident shapes. Allowing trusted role-dependent attenuation removes this obstruction: at r=1 attenuate the stronger input by amplitude x/y. A private replacement source would likewise change the optimization. The singularity is specific to exact common processing.

## ME2209F · CONDITIONAL · Continuous modes and implementation
Take normalized smooth functions f,e with disjoint compact positive-frequency supports and g as in C. The proof is on the full one-particle space including arbitrary unused modes. A matched port can rotate h into an empty storage mode b using the bounded self-adjoint generator b†a(h)+a(h)†b on fermionic Fock space (canonical anticommutation gives bounded operators of norm at most one each). In the one-particle sector an integrated coupling π/2 swaps the two modes up to phase. Use identical rotations on both rails. The other occupied modes must remain private. This prices one extra ideal swap slot T from RT2208F for the single-row branch, plus packet access, storage and release latency. Full spectral mode access is an assumption. Compact-band inputs have temporal tails and the abstract mode coupling is not a demonstrated local time gate. No claim is made that these slots fit the aperture or that role-dependent losses after filtering are harmless.

## ME2209G · PROVED · From charge to decisions
Use 192 lanes and the BW2207 parameters with no further tag. Under the null allow arbitrary downstream reading. A hidden independent swap on every pointer gives the same table argument even if a reader invents a report on vacuum. The table is independent of allocation by identical public states. Thus retain v from BW2207C for size and randomization. For power specialize to an ideal rail reader reporting blanks on vacuum, with independent transmissions q across pointers conditional on all roles. Each product survives with probability q². On a constant target its bank is correct if at least 18 of 30 survive. There are no wrong constant votes or failed control screens. Use

    u = Σ_{i=0}^{17} choose(30,i) (q²)^i (1−q²)^(30−i).

Unlike BW2207's deterministic table envelope this averages actual fresh independent losses. All pairs have this same bound, so set B=0 in its decisive-pair proof, retaining the .01 X pre-read allowance and even the conservative v charges for power. Independent pairs give the product and concentration bounds directly. This is conditional on the ideal reader, not a prediction for every reader obeying size.

## ME2209H · NUMERICAL · Matched comparison
[Exact replay](checks/control.py), [output](experiments/control.txt). At x=.97, y=.99 and r=.99 the passive optimum equals the general optimum, q>.936004. On 100000 pair cycles the endpoint power lower bound is .992449 against visible upper .991808 with 76800000 attempted pointers. At r=.999 survival falls below .795 and the sufficient proof fails its bank-erasure check. This does not exclude a better decoder. The r=.90 point uses randomized mixing. The overlap and amplitudes are design inputs, not measurements. Aggregate bandwidth and external validation remain open.
