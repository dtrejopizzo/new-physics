# CLOSED · Closing the current displacement before readout
## Record check
[Screen](bibliography/). Reopen [1788](../phase-1788-dispersive-challenge/) in a different continuum device. The finite ring, gate profile, resonant harmonic and leakage ladder were selected during analysis. Priority OPEN.

## CE1789A · PROVED · Filled continuum model
Use two independent chiral fermion fields on a circle of circumference l with Fourier orbitals indexed by all integers. Use the infinite wedge with modes j≤0 filled on each rail and core of finite occupation changes. Q_i is the integer charge relative to this sea. Define
    J_{i,m}=Σ_j a†_{i,j} a_{i,j+m},   J_{i,−m}=J_{i,m}*,   m>0
on the core (adjoint identity there). Only finitely many summands act on each determinant. The bilinear CAR commutator leaves two shifted sums which cancel for nonopposite shifts: with cutoff |j|≤K their difference consists of boundary hops between equally occupied modes. For opposite shifts the commutator reduces to Σ_{j=−K}^K(n_j−n_{j+m}) once the cutoff includes all active pairs (equivalently truncate a hop and its adjoint together). The lower m occupations are full and upper m empty for large K. Thus J_{i,m}/√m are canonical annihilators, commuting across rails and with both charges.

At charge q the filled-through-q determinant is annihilated by all positive currents. Normalized current creation monomials on it are orthonormal by the commutators. They span: a determinant with occupied sites j₁>j₂>... differs from q+1−r at site index r by a nonincreasing sequence of nonnegative integers eventually zero. The sum is its excitation grade. Each creation of index m adds m to the grade. At grade n the number of monomials and determinants both equal the number of partitions of n. This proves the oscillator identification on the full charge sectors. The unbounded shifts use the usual closed weighted-shift domains (squared coefficients summable with occupation weight), and charges their maximal diagonal domains.

Let b_{±,m}=(J_{1,m}±J_{2,m})/√(2m). In angular frequency units take
    H₀=E_c(Q₁²+Q₂²)+ Σ_{s=±,m>0} m Ω_s b†_{s,m} b_{s,m},
with E_c>0 and Ω_+>Ω_->0. Use the maximal diagonal domain in the occupation basis. In rail variables the cross term is (Ω_+−Ω_-)/2 times Σ_m (J₁*J₂+J₂*J₁) at equal m, a repulsive interrail density coupling with positive energy eigenvelocities lΩ_s/(2π). This is a linear-dispersion current model, not a microscopic Coulomb derivation. The two charge states (1,0),(0,1) with neutral vacuum each add one electron at the first empty orbital. Allow any density on this charge qubit and a hidden system, initially independent of the neutral vacuum. All superpositions have the same total charge. Assume a common charge reference within the two rails.

## CE1789B · PROVED · Exact return and detuning
Apply on rail one the normal-ordered potential θ g(t)[1+cos(2πm x/l)], with |θ|≤π, g=(1−cos(2πt/T))/T over one interval and zero outside. The coupled operator is
    θ g(t)[Q₁+√(m/8) Σ_s (b_{s,m}+b†_{s,m})].
It is an infinitesimally H₀-bounded perturbation by the square-root occupation and charge bounds, self-adjoint when added on D(H₀). The spatial profile covers the loop. Peak and temporal slew are ≤4π/T and ≤4π²/T². No strict bandwidth cutoff is claimed.

In the interaction frame the evolution factors into the desired charge rotation exp(−iθ Q₁) and Weyl displacements with
    α_s=−i θ √(m/8) ∫₀ᵀ g(t) exp(i m Ω_s t) dt.
Indeed for W=exp(αb†−conjugate(α)b), W'W* is the differentiated exponent plus half its commutator with the exponent in the order [exponent,derivative], a scalar imaginary term. This follows by differentiating the exponential on finite number vectors using their convergent exponential series. A scalar phase cancels this term and is identical in both charge sectors. Other modes evolve freely. The phase is irrelevant for classical challenges, not necessarily for coherent superpositions of settings.

Write F(x)=∫₀¹(1−cos(2πu)) exp(ixu) du. Orthogonality gives F(2πn)=0 at every integer |n|≥2. Hence m=1 and Ω_−T=4π, Ω_+T=6π close both displacements for the entire phase family with nonzero coupling. For either dimensionless frequency detuned by ≤.001, |F|≤.001/2 by the first moment of the symmetric envelope. Thus the joint displacement length is ≤a=π·.001/4. Coherent vacuum overlap squared is exp(−Σ|α_s|²) by normal ordering. The half-distance from the unforced vacuum is ≤a even after free rotation. Charge readout itself is unchanged.

## CE1789C · CONDITIONAL · Collective line and recovery
Let the reader receive charge and all neutral modes but not the hidden system. Count the neutral modes in the recovery target, with only the charge marginal supplied to the recovery channel. The actual uniform trace-norm error is ≤1−V+2a by appending vacuum to the [1787 A](../phase-1787-private-visibility/FINAL-MEMO.md) map, where V is charge visibility. Sign zero displaces nothing, so the reader half-distance D for 0 versus π is ≤V+a. Therefore e_actual≤1−D+3a. Assume independent fresh sea preparations on each trial, with conditional product base marginal, and additional leakage satisfying 1788 C.

Allow countably many radiation modes of angular frequencies ≥jω₀ at index j≥1 with ω₀>0, one mode per index. Use the free radiation Hamiltonian with vacuum subtracted on its maximal diagonal domain. Require mean emitted energy across the entire batch ≤.027 ℏω₀. Project onto occupations satisfying Σ j n_j≤30. Rank is Σ_{n=0}^{30} partitions(n)=28629 and discarded probability is ≤.027/31 by Markov, even for correlated side states. This is a gapped finite-volume assumption, not a bound for arbitrary open lines. For arbitrarily many modes below any positive frequency one photon in one of 2^N orthogonal soft modes can encode every sign string at arbitrarily low energy.

Use the compulsory 100000 sign guesses and acceptance at ≤250 mistakes of 1788. Since the rank and discarded probability fit that proof, falsely certifying e_actual≤29/2800 has probability ≤.0081: a larger error implies D<1−.008 by the bound on a. This is conditional on verified side energy, spectral counting, source preparation and gate parameters. The old projected-line waveform is not assumed to close a sea displacement.

## CE1789D · NO-GO · A sea-only false positive
Remove the return requirement. Set m=32, mΩ_−T=2π and mΩ_+T=4π. Now F(2π)=−1/2, so the π challenge has displacement length squared π². A reader reporting zero on neutral vacuum and π otherwise errs with probability exp(−π²)/2. Even with no radiation leak and a maximally entangled charge-hidden pair (V=0), this reader passes the uncorrected test with probability above .988 by Markov on 251 mistakes. Yet any recovery from the constant charge marginal costs at least one by tracing away the neutral modes and comparing opposite orthogonal joint charge-hidden states. The proof of C cannot be transferred without controlling the background. This example requires access to neutral excitation detection.

## CE1789E · NUMERICAL · Decision
[Replay](experiments/local.txt) checks the partition rank, exponential tails, detuning transfer and resonant pass probability. OPEN — justify the emitted energy budget from driven circuitry and control departures from the exactly linear loop, including fresh preparation and extraction. No device feasibility or general pillar closure.
