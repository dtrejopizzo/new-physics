# Equal transmission and optimal decision require different controls
## Record check
[Screen](bibliography/), [114](../phase-114-switch-response/FINAL-MEMO.md), [117](../phase-117-rotating-capture/FINAL-MEMO.md), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [2768](../phase-2768-edge-slew/LAW.md), [2769](../phase-2769-edge-rank/LAW.md). The resonant construction below was selected after writing the design.

## CP2770A · CONDITIONAL · Units
Use ES2768 with independent dimensionless derivative caps D_B=T^(3/2) sup||dB_phys/dt|| and D_H=T² sup||dH_phys/dt||, interpreted as available budgets. Both controls vanish at the endpoints, with no separate peak bound. Arbitrary complex coupling directions are available. Write V(t) for propagation from normalized time t to 1 and R=VB. Then V'=V(BB*/2+iH), V(1)=I and (VV*)'=RR*. Equal transmission η requires V(0)V(0)*=(1−η)I.

## CP2770B · PROVED · Sharp transmission floor
The real log determinant of VV* has derivative ||B||² by Jacobi's identity. Hence A=∫||B||²=−2 log(1−η). Switching implies ||B(t)||≤D_B min(t,1−t), so D_B≥√(12A) for every H. This is sharp with sufficient Hamiltonian control. Set b=√(12A) min(t,1−t), B=b(1,0)^T and H=ω b² X for the Pauli swap X and ω=√(1/16+π²/A²). All forward generators are proportional to a fixed matrix. Their integrated exponential is

    V(0)=exp(−A/4) exp[A(−Z/4−iωX)]=−exp(−A/4)I,

since the traceless generator squares to −(π/A)² I. This realizes both transmissions at equality and D_H=12Aω suffices. Lipschitz switching admits the central kink. The matching device need not extract any prescribed contrast. It uses no bound on the second derivative.

## CP2770C · PROVED · Complex coupling alone suffices for smooth targets
For a prescribed switched Lipschitz R with ∫RR*=ηI, set P(t)=I−∫_t^1 RR*. Solve V'=RR* V^{−*}/2 backwards from I. The derivative gives VV*=P≥(1−η)I, preventing loss of invertibility or blowup, so local ODE continuation covers the interval. With B=V^{-1}R this is A with H=0. Write m=(1−η)^{-1/2}. Differentiation gives

    ||B||≤m||R||,   B'=V^{-1}R'−B||B||²/2.

Thus D_B=m||R'||∞+m³||R||∞³/2 suffices. This trades Hamiltonian modulation for a programmable complex coupling. It does not assume the physical coupler has fixed direction.

## CP2770D · PROVED · Finite success certificate
Let G be an optimal orthonormal frame in the Paper 02 decision basis. Put M=sup||G(t)||, K=sup s||G'(t)|| with s=min(t,1−t), both finite by ES2768C. Choose 0<h≤1/(4M²) and multiply by min(1,s/h). Restore the polar isometry F. The Gram loss has trace ≤2hM²≤1/2. Hence ||F||∞≤√2 M, ||F'||∞≤√2(M+K)/h by the product rule. The singular values of the tapered frame lie in [0,1], so its squared Hilbert–Schmidt distance to F is at most the Gram trace loss. Its squared distance to G is also ≤2hM². Consequently r²=||F−G||²_HS≤8hM².

Keep the winning singleton decision of Paper 02 (or relabel outcomes and hypotheses). Its signed success is one half plus half the difference of two probabilities for one occupied and one empty slot. In the common input and vacuum dilation the slot vectors are √η times the mode plus √(1−η) times its distinct vacuum port. The event probability is the state expectation of a product of four CAR factors, two per slot. Extend this polynomial to arbitrary frames. Along the straight segment from G to F each factor has norm at most one, and each differentiated factor at most r. Thus absolute second derivative is at most 12r², and the first differential has norm at most 4 in Hilbert–Schmidt units. At G it kills tangent directions by maximality on isometries (polar retraction realizes each tangent). For Δ=F−G the normal component G sym(G*Δ)=−GΔ*Δ/2 has norm at most r²/2. Taylor loss is therefore at most 8r²≤64hM². The result concerns success probability directly.

## CP2770E · PROVED · Independent budgets
For any desired absolute success loss 0<ε≤1 choose h=ε/(64M²). With R the scaled conjugate capture of F, C gives the sufficient cap

    D_B ≥ 64 m √(2η) M²(M+K)/ε + (m √(2η) M)³/2,   D_H=0.

Conversely ES2768D used only the coupling derivative and propagator contraction. By ER2769F the optimized success loss is Θ(1/D_B) as D_B grows, uniformly for any available D_H≥0, even unbounded. Reducing only the Hamiltonian budget therefore creates no asymptotic floor under these controls. A fixed coupling direction with H=0 would have rank at most one since its orthogonal storage direction is invariant.

## CP2770F · NUMERICAL · Calibration of units
[Exact control](checks/control.py) brackets the necessary transmission floor at η=4/5 and the sufficient Hamiltonian derivative for B. At T=100 ps multiply the dimensionless coupling threshold by 10¹⁵ s^(−3/2) and the Hamiltonian cap by 10²⁰ s^(−2). These are angular-frequency convention derivative units. Neither is a bandwidth in GHz. The enclosure uses the positive atanh series for log 5 and Machin's alternating atan series for π.

## CP2770G · OPEN · Remaining price
M and K in E need useful certified waveform envelopes for an explicit success budget. The sharp transmission floor cannot substitute for that budget. Temperature, independent amplitude limits, device calibration, a full continuous target and matched benchmark optimization remain separate tests.
