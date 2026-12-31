# CLOSED · Sharp leading response of a filled chiral sea

## Record check

[642-1](../phase-642-gapless-window-leakage/FINAL-MEMO.md) reopens with the negative-frequency sea filled. [Search limits](bibliography/README.md). The inverse-energy variational coefficient and second cutoff were added after the order comparison. [Constant checks](checks/sea.py), [receipt](experiments/sea.txt). No priority claim.

## FSD1 · PROVED · Experiment and a neutral witness

In dimensionless frequency x=ωT use the CAR on L²(R), negative half-line filled, positive half-line empty. In excitation Fock space over positive particles and conjugate negative holes, physical annihilation is particle annihilation plus hole creation on the corresponding projections. Write Ω for the sea. Excitation energy H is second quantization of |x| (sector multiplication by summed absolute frequencies, maximal square integrable graph domain); expectations use the form domain. Its unique zero vector up to scale is Ω. All energies below are in ℏ/T units.

Local effects are gauge-invariant positive contractions in the von Neumann algebra of physical modes supported in |t/T|≤1/2 under the unitary Fourier convention of GWL1. Define D(e) as the supremum of absolute expectation difference over these effects and two normal charge-invariant states each of mean excitation energy ≤e. This uses local algebra restriction, with no projection onto an empty interval. Gauge invariance means invariance under physical charge, particle number minus hole number. In particular it permits coherent neutral pairs.

Let f and h be the unit indicators of (0,1) and (−1,0). The vector Φ=a†(f)a(h)Ω has norm one and mean energy one. Take the two unit vectors √(1−e)Ω ± √e Φ. They have identical total charge zero and excitation energy e. For the constant window mode g, its frequency amplitude is sinc(x/2)/√(2π). The CAR give |⟨Ω,n_g Φ⟩|=|⟨g,f⟩⟨h,g⟩| (annihilate the particle and refill the hole). The overlaps are real and at least (23/24)/√(2π) by cos y≥1−y²/2. Hence

    D(e) ≥ 4(23/24)² √(e(1−e))/(2π),   0<e<1.

The sign is detected by one local occupation. Dephasing between sea and pair makes these two preparations identical. This falsifies the empty-port order for this larger state family. The differing states already differ in one-body coherence; this is not a hidden-marginal witness.

## FSD2 · PROVED · Soft excitations are locally small

Let P_b project onto arbitrary excitations in |x|≤b and no excitations outside, Q_b=1−P_b. For 0<b≤1/4 and X=A−⟨Ω,AΩ⟩ for any local gauge-invariant effect A,

    ||P_b X P_b|| ≤ 5b.

Indeed the overlap from the local one-particle subspace to the low band has trace norm ≤√(b/π) exp(b/2). Expand the Fourier kernel in powers of xt/T (using dimensionless time); each rank-one term has norm ≤√(b/π)(b/2)^j/j!. In a singular basis each local direction with nonzero overlap is sin θ times a low unit vector plus cos θ times a high one, with sin θ the singular value. These pairs are orthogonal and the overlap norm is <1. Zero-overlap directions are already high. Rotate each high direction onto the local direction. The physical CAR implements these rotations by exponentiating a sum G of skew-adjoint hopping terms θ(a†_low a_high−a†_high a_low), with signs chosen for the indicated rotation. Each unweighted term has norm one by its action on two modes. The sum converges in norm and

    ||G|| ≤ (π/2)√(b/π) exp(b/2).

Consequently A=exp(G) A₀ exp(−G) with A₀ an even high-band effect, also for weak closures by unitary conjugation. In the excitation factorization high even operators act trivially on low modes. Thus P_b A₀ P_b is scalar on P_b. The first commutator compresses to zero: each term is odd in high excitations, whose vacuum has definite parity. The second-order integral remainder has norm ≤2||G||² by unitary conjugation and the double commutator bound. Subtracting its vacuum expectation costs at most another factor two, proving the claim. We also have ||A−A₀||≤2||G||≤3√b. No finite particle cutoff was imposed.

## FSD3 · PROVED · Sharp variational coefficient

Define, with inverse powers zero on Ω,

    S = sup_A ||H^(−1/2) X Ω||.

Then for 0<e≤1/256,

    |D(e) − 4S√e| ≤ 132 e^(5/8),       0.58 < 4S < 60.

The coefficient is variational, not evaluated in closed form. Here are the uniform estimates needed for the supremum.

On Q_b, H≥b. For dyadic r=b,b/2,… the shell P_r−P_(r/2) has energy ≥r/2 and its component of XΩ has norm ≤5r. Thus squared inverse-energy norm below b is ≤Σ 50r=100b. Above 1/4 it is ≤4 since ||X||≤1, giving S≤√29. For a unit purification ψ of any admissible state (all projections act on the physical factor), telescoping the nested compressions gives

    |⟨P_b ψ,X P_b ψ⟩| ≤ Σ 2·5r √(2e/r) ≤49√(eb).

Indeed each difference uses the compression at r and the norm of the removed shell. The limiting projection is vacuum, where the centered expectation vanishes.

Set b=e^(1/4), c=b². The Q_b diagonal costs ≤e/b. In the cross term between P_b and Q_b replace P_b ψ by P_c ψ at cost ≤2e/√(bc). Rotate A off the c band as in FSD2. Replacing X in this cross term by A₀ costs ≤6√(ec/b) since the scalar has zero cross term. On P_c the high modes are vacuum. Therefore

    ||H^(−1/2) Q_b A₀ P_c|| ≤ ||H^(−1/2) Q_b A₀ Ω||
                              ≤ S + 3√(c/b).

For the first inequality, Q_b depends only on the high factor, A₀ acts there alone and nonnegative low energy can only reduce the inverse weight. For the second use the norm approximation on Ω and H≥b on Q_b. Weighted Cauchy–Schwarz now bounds the remaining cross term by twice √e times this norm. Taking the difference of two states gives the stated upper error since each state's excess over 2S√e is bounded by

    49√(eb) + e/b + 2e/√(bc) + 12√(ec/b).

For the converse fix A and put s=||H^(−1/2)Q_b XΩ||. When s>0 take v=H^(−1)Q_b XΩ/s. It has energy form one, squared norm ≤1/b and charge zero. The normalized states √(1−e||v||²)Ω ± √e v have expectation difference 4√e √(1−e||v||²)s. The discarded inverse-energy norm is ≤10√b. Using √(1−e/b)≥1−e/b and S<15 bounds the coefficient error by 4(10√b+15e/b), also trivially for s=0. Take the supremum without assuming attainment. FSD1 yields the strict lower constant by passage to the limit.

## FSD4 · PROVED · Control with only one injected electron

For any positive-frequency unit packet f the distance from the sea on this algebra is exactly p=||1_window f||² in time coordinates. To see this, write a(f)=√p a(g)+a(outside) with g the normalized local projection. For even A, the expectation change is ⟨Ω,[a(f),A]a†(f)Ω⟩ because a(f)Ω=0. Replace the product by its anticommutator inside the expectation since ⟨Ω|a†(f)=0. Graded locality removes both outside terms. In the first-mode matrix decomposition for g, { [a(g),A], a†(g) } is the repeated diagonal block A₁₁−A₀₀, of norm ≤1. Thus the change is at most p, attained by n_g. The zero projection case follows directly. All identities extend by normality.

For mixtures of sea and one-particle injections this bounds distance to sea by mean capture, with GWL1's upper estimate under the mean energy cap. Its subnormalized packet construction attains the matching two leading terms against sea by the same test. Thus simply filling the negative frequencies does not force the square-root response for that restricted control.

## OPEN

Determine S or tighter certified bounds, test which finite counters attain it, and extend beyond the sharp free sea. The neutral witness requires coherent source control. It establishes neither a calibrated hardware advantage nor a universal uncertainty principle.
