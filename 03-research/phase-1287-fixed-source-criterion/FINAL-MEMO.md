# CLOSED · Fixed-source capture on expanding apertures

## Record check

[Coverage](bibliography/). FS1286D scaled the spectrum with time. Keep the packet fixed here. The matrix extension was added during analysis. All results DERIVED for passive Markov loading, without a claim of priority.

## FC1287A · PROVED · Exact scalar criterion

Take a normalized temporal packet f in L²(R) with F(t)=∫_{−∞}^t |f|² strictly positive for every finite t. Let A,D>0 be fixed. Over compactly supported complex Lipschitz couplings h with sup norm ≤A and Lipschitz constant ≤D, the supremum of |⟨f,k⟩|² equals one if and only if

h₀(t)=f(t)/√F(t)

has a representative satisfying both caps. Here k=h exp(−∫_t^∞ |h|²/2) as in AT1284A. Apertures may expand in both directions. No finite gate attains one since its squared kernel norm is 1−exp(−∫|h|²)<1.

For necessity rotate each control by a constant phase so the overlap tends to one. Then k converges to f in L² by the squared distance identity. Consequently R=1−∫_t^∞ |k|² converges uniformly to F by Cauchy–Schwarz. On every compact interval h=k/√R converges in L² to h₀. Equibounded Lipschitz controls have a locally uniform subsequential limit by diagonal compactness, giving the required representative.

Conversely ∫_t^∞ |h₀|²=−log F(t) by absolute continuity. Multiply h₀ by (1−1/n) times a cutoff equal to one on [−n,n], decreasing linearly to zero over length nA/D at either end, n≥2 in fixed time units. Both caps hold by the product rule. For each fixed t the future integral converges by domination, hence the kernels converge locally in L² to f. Their norms are ≤1, so truncating the test vector f proves overlap convergence. This argument includes equality at either cap.

## FC1287B · PROVED · Simultaneous matrix capture

Use r storage levels and c input channels, no internal Hamiltonian, instantaneous coupling H(t) of size r by c, drift −HH*/2 and operator norm caps A,D. A target kernel K of the same shape has orthonormal rows in L² and F(t)=∫_{−∞}^t KK* positive definite at all finite t. The target is simultaneous L² loading of those rows, allowing a constant unitary change of storage basis. This measures mode transfer, without asserting recovery of arbitrary many-body records.

Construct U by the right-linear equation

U'=(KK* F^{-1}/2) U,   U(∞)=I.

On every future half-line the coefficient is integrable because F is bounded below there. Iterated backward integration converges by the exponential series bound on ordered integrals, with uniqueness by the same iteration on differences. Both UU* and F solve X'=BX+XB* with terminal I for this coefficient B, hence UU*=F. Thus U is invertible and H₀=U^{-1}K is well defined. The exact criterion is again that H₀ admit a representative satisfying both caps. The multiplication order is essential to this construction.

Indeed the physical backward propagator V from t to the final time obeys V'=VHH*/2 with terminal I. Its kernel L=VH satisfies (VV*)'=LL*, so V is contractive and VV*=I−∫_t^∞ LL*. Constant output rotations are absorbed by H→WH and V→WVW* for unitary W. If L converges to K in row L² then VV* converges uniformly to F, using the matrix Cauchy–Schwarz bound on the difference of products. On every future half-line the coefficient LL*(VV*)^{-1}/2 converges in L¹ to B by uniform inverse bounds. This is precisely the left coefficient of V'. Subtracting integral equations and iterating bounds the uniform propagator difference by the coefficient L¹ difference times exp of the approximating coefficient L¹ norm, since U is contractive. Therefore V^{-1}L converges locally in L² to H₀. Compactness gives necessity as before.

Conversely U'=UH₀H₀*/2 by UU*=F. On each future half-line H₀ is square integrable by bounded inverse. The same scaled cutoffs as in A preserve both operator caps and give convergence of the right coefficients in L¹ there. The integral estimate just used, now for right multiplication, gives local convergence of the kernels. Each row has norm ≤1 by contractivity and the integrated identity, so local convergence to unit rows implies global L² convergence by testing against each target row. This handles noncommuting time slices without replacing U by a pointwise square root.

## FC1287C · PROVED · Fixed positive-frequency example

In time units τ use x=t/τ and f(x)=√(2/π)/(1+ix)² with the physical factor τ^(−1/2) understood. Its unitary positive-sign Fourier transform is 2ω exp(−ω) on ω>0 and zero elsewhere by inverse integration, with unit norm by two integrations by parts. Set a=√(1+x²). On [x−a,x] the corresponding radius is at most 2a by the triangle inequality. Thus F(x)≥a|f(x)|²/16 and |h₀|≤4/√a. Since |f'/f|=2/a and h₀'=h₀(f'/f−|h₀|²/2), |h₀'|≤40.

Take h=h₀ on [−40,40], multiplying by a linear cutoff to zero over one extra unit at both ends. The physical caps are 4/√τ and 44/τ^(3/2). Throughout the central interval the kernel is f times a positive factor ≥1 because the future damping integral only decreases. Outside, its overlap integrand remains nonnegative. The omitted mass is at most 4/(3π·40³) by integrating x^(−4). Thus squared transfer loss is below 1/70000 using π>3. With independent complementary baths and identical capture, RM1285D has μ≤12/70000, rejection below 1/400 and unchanged false acceptance, within 30400 slots. Nominal contrast retention exceeds .99991. This prices a duration of 82τ, with a known arrival center and no source rescaling.

## FC1287D · PROVED · Same density, vanishing transfer

At those same dimensionless caps shift f to exp(−iΩx)f for Ω>0. Temporal density is unchanged and energy remains positive. For any aperture the kernel has |k|≤4 and |k'|≤44+4³/2=76. Integration by parts against the carrier gives

|overlap| ≤ (4‖f'‖₁+76‖f‖₁)/Ω ≤ 84√(2π)/Ω

since |f'|≤2|f|. At Ω=1000 even the best transfer is below .045 by π<22/7. The bound tends to zero uniformly over durations. An independently tunable level Hamiltonian could change the cost of tracking phase and lies outside the model.

## OPEN

Price detuning and analyzer error jointly. The obstruction concerns this loading law, without a universal measurement ceiling or an advantage over matched marginal receivers.
