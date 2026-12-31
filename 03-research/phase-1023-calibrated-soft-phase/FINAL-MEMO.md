# CLOSED · Continuous relational phase at low incident energy

## Record check

[1022](../phase-1022-filled-memory-response/FINAL-MEMO.md) route 1022-1 reopens by replacing the sign with a circle. [999](../phase-999-aperture-phase-ceiling/FINAL-MEMO.md) bounds full aperture access but its mode bound alone misses the small occupation weight. [Design](DESIGN.md), [search](bibliography/), [checks](checks/phase.py), [receipt](experiments/phase.txt). Added the real-mode optimization and periodic score argument during analysis. An initial arithmetic check counted the two quadratures twice and failed (24 versus 12). The corrected factors appear below. Priority OPEN.

## CSP1 · PROVED · Exact statistical experiment

Use FMR1 units, vacuum Ω and one memory mode. For 0<e≤1/16 put L=log(1/(4e)), n=(1−4e)/L and f(x)=√(e/(1−4e)) 1_(e,1/4)(x)/x on positive frequencies. Direct integration gives norm one and mean frequency e/n. Prepare independent copies of

    √(1−n)|1⟩Ω + exp(iα)√n |0⟩ a†(f)Ω.

Here a† acts on the port alone. Total charge is one, incident mean energy e. Both separate reduced states are constant. Tracing out memory or dephasing its charge makes all phases identical for any port measurement. This is a relative path phase encoded at preparation, not reconstruction of an arbitrary incident orbital.

Retain memory and one normalized real aperture waveform g. Reality gives sea occupation 1/2 by frequency reflection. Put s=|⟨g,f⟩| and absorb the known overlap phase into the analyzer. In occupation order 10,01 the one-charge block has diagonals p=(1−n)/2 and q=n(1/2+s²), lower off-diagonal c exp(iα) with c=√(n(1−n))s. Indeed particle addition increases occupation by s² by CAR and the exchange matrix element equals the vacuum contraction ⟨g,f⟩. Other sectors 11,00 have weights (1−n)/2 and n(1/2−s²). Write w=p+q.

Balanced mixing with phase β and compatible occupation counts gives difference Z in {−1,0,1} with mean 2c cos(α−β) and second moment w. Thus two settings identify the circle for c>0. At quadrature the Fisher information is J=4c²/w. This is optimal even among all effects on retained modes. The logarithmic derivative is 2ρ'/w on the block and zero elsewhere, since the off-diagonal derivative anticommutes with the off-diagonal part. Its symmetrized product with ρ equals ρ' and its squared expectation is J. For any effect E apply Hilbert-Schmidt Cauchy–Schwarz to √E√ρ and √E times the derivative operator times √ρ to bound squared probability derivative by probability times the corresponding squared-operator contribution. Summing proves the bound. On products the derivatives add with zero cross expectations, also bounding collective readout.

## CSP2 · PROVED · Optimal real waveform

J increases with s² since w=1/2+ns². Write the time restriction of f as h+i k with h even and k odd. Orthogonality gives the exact maximum s²=max(||h||²,||k||²) by projection of real unit vectors. On the unit window |xt|≤1/8, so h≥0.99 A and |k|≤A/8 for A=√(e/(1−4e)) L/√(2π). Hence g=h/||h|| wins. Both this mode and the constant mode give s/A=1+O(1/L), since integrating (1−cos(xt))/x costs at most ∫₀^(1/4) x/8 dx uniformly. Consequently

    J_max = (4/π) e L (1+O(1/L)).

This comparison allows a real mode per fresh copy, selected before readout. It leaves complex banks and the full local algebra open.

## CSP3 · PROVED · Calibration and global minimax risk

Use S signals at α=θ+δ and P pilots at α=δ with identical known c>0,w and arbitrary common offset δ. Without pilots the fibre is constant θ+δ modulo 2π. With both arms positive let V=(1/S+1/P)/J. Under squared chord loss for unit-circle estimates the minimax risk R satisfies

    (1−R/2)² ≤ R/V,        R ≤ min(2,12(1/S+1/P)/c²)   for S,P≥2.

For the lower bound integrate over independent uniform arm phases a,b. Apply the directional derivative (1/S,−1/P) to the likelihood and integrate by parts against sin(estimate−a+b). The mean product of sine and directional score equals (1/S+1/P) times the mean cosine. The score second moment is ≤J(1/S+1/P) by CSP1. Sine squared is bounded by chord loss and mean cosine equals one minus half the average loss. Cauchy–Schwarz gives the bound for average risk and hence minimax by monotonicity up to 2 (uniform random guessing). Finite-dimensional product likelihoods admit a trace-dominated density with bounded derivatives, with derivative zero at zero probability. Adaptive real choices with immediate counts obey the same bound using J_max by conditional score addition.

For each arm of size m split as evenly as possible between cosine and sine. Divide each sample mean by 2c. The resulting vector has mean squared error ≤2·3/(4mc²). Unit normalization (arbitrary at zero) costs at most factor four by nearest projection and triangle inequality. Multiplication by the conjugate pilot estimate costs at most twice the sum of the errors. This proves the upper bound.

In fact R/V tends to one whenever min(S,P)J tends to infinity, allowing e to vary. In each arm put t=mJ. Spend ceil(m t^(−1/3)) on the preceding rough angle. By bounded independent sample concentration (Hoeffding for range two), its angular error exceeds t^(−1/6) with probability ≤4 exp(−C t^(1/3)) for an absolute C>0: a vector error below t^(−1/6)/4 suffices and c²≥J/8. On remaining l shots measure at rough angle plus π/2. For true residual d the scaled mean X has mean sin d and variance ≤1/(lJ). Return rough angle plus arcsin of X clipped to ±1/2. On the good rough event Taylor expansion at sin d has linear slope 1+O(t^(−1/3)) and remainder bounded by a universal constant times (X−sin d)², including outside clipping by separation from ±1/2. The centered fourth moment is O(t^−2) by expanding independent bounded centered sums (only quadruples and two pairs survive). Thus wrapped angular error has bias O(1/t) and second moment ≤(1+o(1))/t uniformly, with bounded loss on the bad event. Independent arm errors subtract with negligible bias product. Chord loss is bounded by squared angular difference. Together with the lower bound this proves the limit.

Equal allocation minimizes V at fixed total N by the reciprocal sum inequality. With optimal real capture the calibrated risk is asymptotic to π/(N e L) as e tends to zero and N e L diverges. This charges every pilot but assumes a stable shared offset, independent fresh copies, and ideal exchange. No hardware or unrestricted ceiling follows. Next test complex capture with nearly full sea occupation, where w need not stay bounded below.
