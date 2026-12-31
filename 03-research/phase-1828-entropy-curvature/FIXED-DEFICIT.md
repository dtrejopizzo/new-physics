# Energy cost of a nonvanishing Weyl recovery deficit

## Record check

[Design AO](DESIGN.md), [AJ–AL](WEIGHTED-GAP.md), [AM–AN](ENERGY-RATE.md), [Q–R](FIXED-SHIFT.md), [thermal realization O](PREPARATION.md), [source log](bibliography/). Reopen 1828-40 because the earlier family has vanishing Γ. Local searches for fixed deficit, fixed Weyl deficit and three signed thermal frequencies did not identify this constraint in the preceding recovery comparison. Priority open.

## EC1828AO · PROVED · Uniform obstruction

Keep AM's faithful joint preparations, dimensionless signal displacements and finite curvature. Write Γ=K−F for the deficit of the actual shared readout, I for labelled recovery error, W for summed score variance, V for signal variance sum, S=CΓ−I and C=C_* of AD. With a bare signal energy budget E, for a universal l>0,

    S/Γ ≥ l min{1,(Γ/E)^(1/3)}.

This applies to all classical readouts. By AM, Γ>0. Use its t and τ. For t≤τ we have both Γ≤BWt and t²≥W/(96V), where B is AJ's constant. Hence Γ≤96BVt³ and S/Γ≥(C−1)t/B. Since V≤2E this gives the assertion with coefficient (C−1)/[B(192B)^(1/3)]. For τ<t≤1 the lower bound is (C−1)τ/B, and for t>1 it is C(C−1)/(C+3). Take the minimum of these three positive constants. AM's inverse-energy bound still applies independently.

## EC1828AP · PROVED · Matching construction at exact deficit

Fix γ>0 in the same displacement units, independent of E. Let Rγ(E) be the supremum of I/Γ with Γ=γ and full-access Fisher-trace-optimal readout under the signal budget E. As E tends to infinity,

    C−Rγ(E) = Θ((γ/E)^(1/3)).

The conclusion also holds with Γ≥γ, for arbitrary rather than optimal readouts, and with the sum of all three bare oscillator energies charged in the construction. The thresholds in E may depend on γ. This is not an assertion of uniform asymptotics as γ tends to zero.

### Three independent constraints

Use q, a, λ, D_z and H_z from AN. In particular 0<λ<1, a=1+λq, H_{−q}=0, D_{−q}>0 and D_z,H_z=O(z²) near zero. Take signed frequencies 2s, −s, −q for small s>0. Use unnormalized generator weights w=(U/s³,L/s³,J), so V=Σw. Determine them by

    2U−L−s² qJ = s²,
    8U/(1−2λs)² − L/(1+λs)² − q³J/a² = 0,
    4U D_{2s}/s + L D_{−s}/s + q²J D_{−q} = γ/4.

These are respectively Σwz=1, Σwz³/(1−λz)²=0 and Σwz² D_z=γ/4. The coefficient matrix extends analytically to zero with determinant 6 q² D_{−q} (first two rows begin with (2,−1) and (8,−1)). Its limiting solution is

    J₀=γ/(4q² D_{−q}),   U₀=q³J₀/(6a²),   L₀=2U₀.

All are positive. Inversion near zero gives a unique positive solution equal to these values plus O_γ(s). Thus positivity, canonical normalization and exact deficit hold together for every sufficiently small s. There is no rescaling of the two laboratory parameters.

### Realizing the generator weights and paying for the spectator

Prepare independent centered thermal modes of quadrature variances 1/(2|z_j|) as in O, with j=1,2,3. Define c_j=√(w_j |z_j|), so c₁²−c₂²−c₃²=1. Rotate the last two modes by a real orthogonal transformation on positions and the same one on momenta to obtain modes b,d, with b along (c₂,c₃)/b₀, b₀=√(c₂²+c₃²). Apply R's two-mode coordinate transformation to modes 1,b with coefficients c₁,b₀, leaving d unchanged. The signal has position Σ c_j Q_j and momentum c₁P₁−c₂P₂−c₃P₃. The transformation is unitary by coordinate substitution with inverse transpose on momenta, with the Schwartz core and closures of O. Equivalently transform the preparation and keep the signal shifts fixed. Domains and trace-norm differentiation follow from O on the three thermal factors, with tensor product Schwartz core. The resulting finite-product density is faithful and has finite curvature at each s.

Let e₁,e_b,e_d denote mean bare energies just after the rotation, in units with one half per vacuum mode. The rotation preserves e_b+e_d=1/(2s)+1/(2q) and mode 1 remains independent of b. Both Q and P variances within b coincide. Signal energy is c₁² e₁+b₀² e_b=V/2. The transformed b energy is b₀² e₁+c₁² e_b=V/2+e_b−e₁. Thus the total is exactly

    E_tot = V + 1/(2s)+1/(2q)−1/(4s)
          = (3U₀+O_γ(s))/s³.

Correlations between b and d do not enter this bare Hamiltonian sum. The price does not cover implementing the active transformation or reading the pointers.

### An optimal record and its recovery error

As in Q the signed spectral weights of the generator columns are w_j, and the score components are those columns multiplied by 2z_j. Use reports obtained by dividing the latter by 1−λz_j. Their Weyl commutation phase vanishes for all translation parameters by the second equation, since the symplectic pairing is 4Σwz³/(1−λz)². The joint spectral measure saturates Q's completed-square upper bound at pointer parameter −λ. This certifies optimality against arbitrary joint POVMs. As in AN the reports coincide with the posterior scores and the projective readout has zero pointer defect. Orthogonality of the three thermal column pairs gives

    Γ = 4Σ w z² D_z = γ,
    S = 4Σ w z² H_z = 4(4U H_{2s}/s + L H_{−s}/s).

In particular, using AN's expansions on both sides of zero,

    S/γ = [4(C−1)(1/3+λ²)(16U₀+L₀)/γ] s + O_γ(s²).

Choose s=(6U₀/E)^(1/3). Then E_tot/E tends to 1/2, proving feasibility for large E and the matching order, since U₀ is proportional to γ. AO supplies the converse, also when only a lower floor Γ≥γ is specified. For the latter variant one may use the same exact-deficit construction.

### What stays finite

I tends to Cγ and Γ stays equal to γ. However W=4[(4U+L)/s+q²J] diverges, so Γ/W vanishes. The absolute deficit is a local curvature difference, not an increase of γ in success probability. With a fixed positive fractional floor Γ/W≥ρ, AJ instead implies S/Γ≥min{(C−1)ρ/B²,C(C−1)/(C+3)} at every energy. No inference about a macroscopic detector advantage follows from holding the absolute deficit fixed.

## OPEN

The optimal prefactor, feasible tradeoff at fixed fractional deficit and cost of the active transformation remain open. Priority for the fixed-deficit exponent has not been established.

Update: [AQ–AS](FRACTIONAL.md) distinguish the two normalized losses and their small-floor slopes.
