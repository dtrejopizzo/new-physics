# CLOSED · Exact local addition of excitation energy
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1447-3](../phase-1447-finite-emitter/FINAL-MEMO.md). Post-design strengthening from an extensive bound to exact additivity. All measurements here are unconditional before capture, for fixed external preparations without feedback.

## SE1448A · PROVED · Energy functional
Use dimensionless time and Fourier transform with positive exponent 2πiνu so that carriers in 1447 have positive ν. Energy is hν/T. The frequency operator is multiplication by ν on its maximal square-integrable domain. Write F for negative frequencies and J for positive. For finitely many separated gate intervals let the unitary field row be (I−K,U) with K a sum of Hilbert-Schmidt kernels supported on the individual gate squares and U the concatenation of register emission columns supported in their gates. Assume U columns in H¹ and each kernel has weak simultaneous derivative D=∂u+∂v in L². Registers have independent initial preparations with block diagonal one-body density S, independent of the sharp sea.

The outgoing density is (I−K)F(I−K)*+USU*. Count particles above zero and holes below by restricting this density to J and its complement density to F respectively. Row unitarity gives the latter from (I−K)J(I−K)*+U(I−S)U*. Thus the expected total count is

    ||JKF||²_HS + ||FKJ||²_HS + ||JU√S||²_HS + ||FU√(I−S)||²_HS.

Energy above the sea in h/T inserts |ν| in each squared output norm as a weight. These positive traces are defined by increasing bounded energy truncations. The first two terms together become

    B(K)=∫ ν [F(μ)−F(ν)] |K̂(ν,μ)|² dν dμ,

using the operator transform with opposite input exponent. The weight is nonnegative and bounded by |ν−μ|. Plancherel and Cauchy give B(K)≤||K||₂ ||DK||₂/(2π). No infinite ground energy subtraction is needed.

## SE1448B · PROVED · Locality despite a nonlocal sea
For smooth compact kernels on separated squares each mixed term vanishes exactly. Split the signed weight into νF(μ) and −νF(ν). In the first term fix μ and apply output Plancherel. Multiplication by ν differentiates one transformed column in time up to a constant, preserving its support disjoint from the other column. In the second term fix ν and apply input Plancherel, using disjoint input supports. Rapid decay permits both operations.

For general kernels convolve separately on the plane with smooth compact approximate identities of radius less than a third of the minimum gap. Supports remain separated. Both K and DK converge in L² because weak differentiation commutes with convolution. The bound in A applied to differences yields convergence in the weighted norm. Hence B(Σ K_i)=Σ B(K_i). The register terms already sum by the block assumption. This proof avoids splitting divergent terms on the actual causal diagonal. It does not give count additivity, independence, or a result for a nonlinear dispersion. Identical repeated preparations give exactly N times the single-gate mean energy.

## SE1448C · PROVED · Explicit control budget
For 1447 the propagator Φ solves x'=−bb*x/2 and is contractive by norm decay. The kernel is 1(v<u)b(u)*Φ(u,v)b(v). For any unit vector w, integrating norm decay gives ∫ from v onward |b(u)*Φ(u,v)w|² du ≤1. The backward adjoint version follows by integrating the increasing squared norm of Φ(u,v)*w in v up to u. Thus ||K||₂≤||b||₂. D differentiates both endpoint factors without a diagonal delta since the indicator is shift invariant. Zero endpoint taper prevents outer jumps. Each differentiated endpoint contributes at most ||b'||₂ by the same estimates. The propagator derivative inserts at intermediate s the matrix −(b'b*+bb'*)/2 integrated between endpoints, by differentiating the simultaneously shifted evolution equation. For each s each rank-one term separates into two endpoint functions with product norm bounded by ||b'(s)|| ||b(s)|| before the half factor. Integration therefore gives

    ||DK||₂ ≤ (2+||b||₂)||b'||₂.

In 1447 ||b||₂<13 and ||b'||₂≤900000000. Thus B≤29250000000. Total expected count per gate is bounded by 148+16 even for a train after dividing by its length, by disjoint kernel supports and U contraction. The register energy is bounded by the sum of absolute first moments of all columns since both S and I−S are contractions. Each is ≤1512 by Cauchy and the derivative norm divided by 2π (carrier ≤1504 and taper harmonics ≤8 by Fourier series on the unit interval with zero endpoints).

For a lower bound discard holes and replace positive frequencies in the injected term by the signed first moment over all frequencies. The carrier first-moment matrix is diagonal since products of taper and differentiated taper have harmonics ≤16 and carriers differ by ≥97. The taper derivative integrates against the taper to zero. Every 1447 register has diagonal 1/16, so the lower bound is 0.9999 times 776.5. Moreover B is strictly positive for nonzero compact K since its entire transform cannot vanish on an open opposite-sign quadrant (apply one-variable uniqueness twice). The 1447 kernel is nonzero by continuity just below any nonzero coupling point.

[Arithmetic](experiments/local.txt). The upper estimate is deliberately loose. It proves finite linear scaling, not reasonable device energy. It excludes charging, reset, capture, drive dissipation and temperature. Next bound the scattering contribution relative to the injected energy by exploiting carrier separation, then test the information comparison at matched energy. All gates OPEN.
