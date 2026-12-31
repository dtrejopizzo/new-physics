# CLOSED · A delay resource bound for passive timing

## Record check

[520-1](../phase-520-relative-time-deficit/FINAL-MEMO.md) reopens for coherent preprocessing. [Search](bibliography/). Priority OPEN. The wedge lift, derivative budget and measurable-filter extension were selected after design. Keep the ideal EFC1 inputs, d=16, Δ=2π/d, one electron per rail, and the same invariant benchmark V of EFC2. We bound all classical postprocessing after a **fixed** energy-diagonal one-particle isometry into finitely many ports, with vacuum extra inputs. The observed variables are ordered ports and canonical relative arrival. We additionally grant the total energy. Randomizing the isometry independently of the input cannot exceed the uniform-prior bound. Port erasure or timing noise simulated from this record is allowed. No intermediate measurements with coherent feedback or additional populated reference rails are included.

## PTF1 · PROVED · Antisymmetric fibre observation

Use [RTD1](../phase-520-relative-time-deficit/FINAL-MEMO.md) notation. In the ordered two-particle representation the jth input component at fixed total E is the port tensor

    G_j(x)=[f_j(E,x) e₁⊗e₂ − f_j(E,E−x) e₂⊗e₁]/√2.

Its L²(dx/(2π)) norm is a_j(E) since the two rail tensors are orthogonal. For isometry U(x) let H_j(x)=[U(x)⊗U(E−x)] G_j(x). It has the same norm, and its Fourier image B_j(z) has components indexed by the ordered output ports. Random ordering of identical fermions gives this normalized law by antisymmetry. The change of variables and Plancherel in RTD1 still give the timing marginal. Thus the same deficit formula holds with affinity

    B_jk = Σ_ports ∫ |B_j(z)_ports B_k(z)_ports| dz /(a_j a_k).

The characteristic function at frequency δ of the normalized timing law of component j, after summing ports, is the inner product of H_j with its translate by δ divided by a_j², up to conjugation. The difference of two such characteristic functions in modulus of the difference is bounded by √(8(1−B_jk)) by factoring the difference of squared moduli before summing ports. Importantly this uses no phase assumption about the filters.

## PTF2 · PROVED · Quantitative obstruction at finite dispersion

Suppose U is Lipschitz in operator norm with constant L on the occupied band including the reference taper. A common linear spectral phase can be removed for free because its tensor action at fixed E is scalar. Put s=1/(4+L) and δ=sΔ. Use the negative-E edge regions of RTD2 with j≥3, 0<t≤s,

    E=−π+(j+t)Δ−6π/5.

The truncated cell occupies [x_j,x_j+tΔ], x_j=−π+jΔ. Its reflected interval is [−6π/5,−6π/5+tΔ]. Their gap is (j+8/5−t)Δ>δ. A shift by δ therefore has zero overlap with their union up to endpoints. The truncated timing characteristic function vanishes exactly even after mixing ports.

For every 3≤l≤j, the full cell j−l lies on the plateau. The normalized G for this cell has weak derivative norm π/Δ from the two disjoint rail components, since the sine lobes have zero traces. The tensor isometry is Lipschitz with constant at most 2L by telescoping. Hence the normalized H has derivative norm at most π/Δ+2L. One can extend U outside the band by endpoint values. The translation difference norm is at most δ(π/Δ+2L)=π/4 by integrating the weak derivative. The real part of the timing characteristic function is therefore at least c=1−π²/32. The affinity deficit is ≥c²/8.

Both signs of E give the same estimates by reflecting the input support, without needing reflection symmetry of U. The edge regions are disjoint within each sign. Counting both index orders and using the RTD2 norms yields a uniform deficit

    V − worst success ≥
    4 Σ_{l=3}^{15}(16−l)sinc(l/16) · (2/7)√(8/30) s^(7/2) c²
      / [16³ γ (8/5) 8] = C/(4+L)^(7/2).

The factor (2/7)s^(7/2) integrates t^(5/2). The [rational check](checks/passive.py) and [receipt](experiments/passive.txt) give L and downward-rounded lower bounds in units of 10^(−15). At L=4 the gap exceeds 2.17·10^(−7). These bounds certify strictness only. Neither the power nor the constant is asserted sharp.

## PTF3 · PROVED · From a circuit to a resource

For a finite cascade of frequency-independent unitary mixers and diagonal delay layers, let w_i be the longest minus shortest delay in layer i in the same Nyquist units. Centering each layer removes one scalar linear phase and leaves derivative norm ≤w_i/2. Telescoping the product, including any fixed input embedding, gives L≤Σ w_i/2. Vacuum loss ports can be carried forward as bypasses provided the stated same dispersion budget covers that dilation. Therefore approaching within ε of V requires

    Σ w_i ≥ 2 max(0,(C/ε)^(2/7)−4).

This is a necessary spread summed over layers, not a lower bound on every path's absolute transit time. Constant per-output delays can also be undone in the reported time difference if the output labels are available. No network construction attaining the exponent follows.

## PTF4 · PROVED · Even a fixed measurable splitter cannot attain equality

Drop the derivative bound. Fix j=3 and l=3 and let t decrease to zero along the same edge. The full component is a fixed sine on a plateau and its reflected translate. Its normalized output tensor converges in L² to the corresponding tensor at t=0. Indeed extend the bounded entries of U by zero off a compact interval containing all relevant energies. Translates converge in L² by density of continuous compact functions. Multiplication by the fixed bounded sine and the bounded unshifted U preserves convergence, and the reflected sine itself converges uniformly. The limiting norm is one. Thus translating this family by tΔ changes it by o(1) in L², by the triangle inequality through the fixed limit and strong continuity of translations.

The truncated component has zero autocorrelation at tΔ for every sufficiently small positive t by support. The full component's real autocorrelation tends to one. This gives a strict positive deficit on an interval of t of positive measure for this particular filter by PTF1. This does not give a uniform gap over sequences of unrestricted measurable filters. In particular nonattainment must not be confused with a bound on the unrestricted supremum.

## OPEN

Can an increasingly dispersive sequence approach V, or is a response-independent gap forced by simultaneous alignment of different energy fibres? Compare with a joint interaction constrained by the same physical resources before interpreting the gap experimentally.

