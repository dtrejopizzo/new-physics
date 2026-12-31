# CLOSED · Scalar transfer from three disjoint energy bands

## Record check

[273-1](../phase-273-control-envelope/FINAL-MEMO.md) reopens with packet capture. Use [CACT1](../phase-085-capture-action/FINAL-MEMO.md), [UPR1–2](../phase-272-unequal-risk/FINAL-MEMO.md) and [CTL3](../phase-273-control-envelope/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## PIF1 · PROVED · Exact action threshold

Let J embed three orthonormal packets into the full line and F be their restriction to a bounded interval, with G=F*F positive definite. For exact one-body response KF=√τ I into a three-mode register, 0<τ≤1, finite CACT1 action exists iff τ<λ_min(G). The minimum action is

    −log det(I−τ G⁻¹).

Indeed every solution is K=√τ G⁻¹F*+D with DF=0. Thus KK*=τG⁻¹+DD*. CACT1 requires strict contraction and prices the determinant. Eigenvalue monotonicity follows from the Rayleigh min-max principle, with a strict increase in at least one eigenvalue for D nonzero by the trace. CACT1 realizes the minimum at D=0. This threshold concerns exact equal amplitude with no slew cap. For compact frequency support no nonzero combination vanishes on an exterior interval by the entire Fourier integral and analytic uniqueness, so G<I. Exact lossless finite-window loading is excluded even before pricing action.

## PIF2 · PROVED · Explicit bounded controls

Use x=time/T on [−1/2,1/2], angular frequency in inverse aperture units and unitary Fourier normalization. Center three translated spectra at 250,700,1150 above the Fermi edge zero. Each has half-width B=200 and normalized profile proportional to cos⁴(πz/2) on |z|≤1, zero elsewhere, with z the offset divided by B. These are compact C³ packets, sufficient for the plate construction. Their energy bands do not overlap.

The fourth weak spectral derivative has norm at most (2π/B)⁴ since the first three derivatives and value vanish at the edges and the profile is a trigonometric polynomial of highest angular frequency 2π on one period. Plancherel bounds total packet mass outside |x|≤1/4 summed over labels by e=3(6.3/50)⁸. This trace bound also controls every normalized superposition.

Use a trapezoid w equal to one on this inner interval and declining linearly to zero at the aperture ends. With H=F*wF≥(1−e)I take

    K=√(1−δ) H⁻¹F*w,   δ=10⁻⁵.

Then KF=√(1−δ) I and KK*≤(1−δ)H⁻¹ since w²≤w. Thus I−KK*≥gI for g=.000009 and total action is below 36. Use CACT1's zero-Hamiltonian realization. For the kernel column R(x) of K, Fourier Cauchy gives ||R||≤√(3B/π)/(1−e)<15. Its Lipschitz constant is bounded by D=21000 using maximum frequency 1350 and taper slope four.

Write W for the terminal propagator and b=W⁻¹R. Since WW*=I−KK*+∫_start^x RR*, each fixed unit direction v with r=|v*R(x)| contributes at least r³/(8D) to the directional integral: the preceding interval of length r/(2D) fits because R starts at zero. Consequently

    ||b||² = sup_v |v*R|²/(v*WW*v) ≤ sup_r r²/(g+r³/(8D)) ≤ (8D/g)^(2/3).

The last bound splits at r³=8Dg. By differentiation b'=W⁻¹R'−bb*b/2. Hence peak is below 2700/√T and slew below 10¹⁰/T^(3/2) almost everywhere including zero extension. These are loose sufficient bounds on vector norms, not a hard Fourier cutoff.

## PIF3 · CONDITIONAL · Reference-safe finite risk

Prepare the one-electron code, possibly entangled with the decoder reference, independently of an even state on the orthogonal field modes and initial register. The latter may include a filled negative-energy sea. At positive temperature this product preparation requires replacing the code modes and removing their prior correlations. It is not obtained by simply adding an electron. Assume no correlations with the herald link.

By the terminal CAR and scalar response the three register annihilators are √(1−δ) times the corresponding code operators plus √δ times three orthonormal environment annihilators. This restriction is equivalent to three passive two-mode rotations of angle α=arcsin √δ. Each Hermitian generator i(a*e−e*a) has norm one by its one-charge matrix and vanishes on zero and double occupancy. Their sum has norm at most three. The reduced first derivative at zero vanishes by environment parity, since every first commutator contains one environment field. The full second derivative of the state has trace norm at most 36 by two commutator bounds, including a spectator. Integrating twice and taking half trace norm after reduction gives distance ≤9α²≤9δ/(1−δ)<.000091. The argument uses only six modes and the reference after the exact continuum restriction.

Process charge one as the code and replace other sectors by a fixed dummy code state, without exposing extra flags. By contraction this consumes at most .000091 of CTL3's post-herald variation allowance, leaving .000059 for other operations. The upper risk .000193719 rad² survives. For the lower comparison include vacuum among permitted independent environments. At vacuum the reduced code channel simply erases with probability δ independent of phase and replaces by the dummy. Even revealing that coin upstream gives no more phase information than UPR1: conditional on survival its experiment is unchanged and on loss there is no phase score. The lower bound therefore survives for the same restricted receiver class. See [check](checks/interface.py) and [receipt](experiments/interface.txt).

## OPEN

Can the matched response be obtained with much smaller peak and slew using additional propagation time or a different packet design? The phase plate, source preparation and joint decoder still need a physical implementation.
