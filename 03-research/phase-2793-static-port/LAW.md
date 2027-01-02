# Static drift versus dynamic cost at a physical port
## Record check
[Screen](bibliography/), [clamped kernel](../phase-2792-clamped-plane/LAW.md), [optimal lift](../phase-2790-covariant-capture/LAW.md). Reopen 2792-7. The convex enclosure, adaptive grid and mixing extension were selected during analysis.

## SP2793A · CONDITIONAL · Price
Keep the exact CL2792 complex two-row response z on [0,1] and the constant physical port B=b e, b=3.5. In the finite passive model write H=H₀+L(t), H₀ any constant Hermitian matrix. Charge sup ||L|| in ℏ/T units and report separately whether static mixing is allowed. L is continuous and zero outside the interval. Require zero exterior response, including a positive guard with the same port. The first class satisfies H₀e=δe, with arbitrary real δ and unrestricted dark block. No input phase programming, source translation, extra line, or direct feedthrough. This is a peak norm, not thermodynamic work. No common bound on slew for varying drift.

## SP2793B · PROVED · Exact detuning law
Take U(t)=exp(i(H₀−δI)(t−1)). It fixes e and equals identity at the terminal time. In these bank coordinates the Hamiltonian is δI+ULU*, preserving charged norm. Factoring the scalar from terminal propagation leaves the response zδ=exp(−iδ(t−1))z to be synthesized by ULU*. This is an inverse design equation, not a change to the physical field. Conversely applying the scalar drift to that design restores z, and inverse rotation restores any allowed dark block.

In CC2790 notation W is unchanged, v gains the same phase, u is unchanged and g becomes the phased g−iδv. The real inner product determining j is unchanged. Consequently the exact least squared peak at fixed δ over all finite banks is

    max_t (||g−iδv||²+j²)/b².

Necessity follows from CC2790C. CL2792D attains it with one hidden slot and vanishing endpoint drive because z and z' vanish there. Outside the window the port line stays invariant and the selected rows are dark. The maximum of these convex quadratics is continuous and coercive for nonzero z, so the minimum over δ exists. Pointwise phase optimization only lower bounds that minimum.

## SP2793C · PROVED · Convex enclosure
Identify complex vectors with real pairs, J multiplication by i. Write x for the two unnormalized polynomial values in CL2792 and y=x'−b²x/2. A common conjugation of the raw pair merely reverses δ. The Gram correction, circular output basis, attenuation and inverse W give a complex linear map S with v=Sx and g=Sy (use the corresponding conjugate convention throughout). The real metric P=S* S lies between f₋I and f₊I, where

    f₋=4/[1.001(1+9t)],   f₊=4/.999.

Indeed the raw Gram bounds follow by rational row sums, WW*=.2I+∫₀ᵗ zz*, and CL2792C gives ||z||²≤.8·9/4=1.8. Before division by b² the cost at zero detuning equals

    yᵀ(P⁻¹−xxᵀ/b²)⁻¹y
    = sup_w [2yᵀw−wᵀP⁻¹w+(xᵀw)²/b²].

Rank-one inversion yields the j² term. This is increasing in P and jointly convex in x,y for a fixed metric by the supremum formula. For the upper bound use f₊ and paired Bernstein controls for x,y, checking strict positivity of the inverse argument at each vertex. For the lower bound use f₋ at actual times and minimize over y−δJx. Since xᵀJx=0 this subtracts f₋(yᵀJx)²/||x||² for nonzero x. The same subtraction covers arbitrary time-dependent scalar offsets as a necessary bound.

## SP2793D · NUMERICAL · Detuning cannot remove the peak
The [rational replay](checks/control.py) uses the same rounded coefficients, exact final two constraints, physical derivatives scaled by 33 times the actual inverse leaf width, and degree elevation. Split to depth seven everywhere and to at most ten near the boundaries. Left endpoints are lower witnesses only. [Output](experiments/control.txt) reports maximum depth, upper squared ceiling 2651, lower squared floor 2150 and the separate mixing witness 297. Thus every detuning requires peak above 46.3 while zero drift suffices below 51.5. The previous 90 was a loose sufficient envelope for the same design. Even the best free static detuning saves less than 11 percent of the true zero-drift peak, since the retained fraction exceeds 46.3/51.5. This does not assert a positive saving.

## SP2793E · PROVED · Static mixing rival
Allow H₀e outside the port line. Let M=BB*/2+iH₀ and V(1) propagate to the final selected slots. During the post-guard the retained kernel is V(1) exp((s−1)M)B. Exact silence on a positive interval forces this entire finite-matrix function to vanish identically. In particular V(1) exp(−(1−t)M)B=0. Subtract that unforced propagation from the true one. Variation of constants and contractivity of V and exp(−rM) for r≥0 give

    ||z(t)|| ≤ b(1−t) sup ||L||.

This argument uses no bound on H₀, its spectrum or bank dimension. The replay uses ||z||²≥.8||x||²/1.001 at leaf endpoints and proves peak above 17.2. It does not extend by analytic continuation to merely small tails.

## SP2793F · PROVED · Minimal bank
For three slots the two retained rows at time one are independent because VV*=I there by zero exterior response and orthonormal terminal selection. Their kernel has dimension one and contains B. Differentiating the silent exterior kernel gives V(1)MB=0, hence H₀ preserves the port line. The stronger detuning price therefore holds for arbitrary static drift in the minimal three-slot implementation. Extra hidden slots are necessary for a static mixing bypass, not proven sufficient.

## SP2793G · OPEN · Robust continuation
A hardware conclusion must tolerate nonzero exterior response and varying statistical kernels. Next replace the analytic silence argument by a stable estimate, explicitly pricing the drift spectrum or memory dimension where necessary. No macroscopic gain, general statistical ceiling or independent priority claim follows.
