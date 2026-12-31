# CLOSED · Finite relative-time kernels and bounded switching

## Record check

[523-1](../phase-523-coded-energy-comb/FINAL-MEMO.md) reopens on control costs. Keep CEC1 inputs, decoder tolerance, reference offsets and loss convention. [Search](bibliography/). Window size, discretization, pulse shape and constants selected after design. Priority OPEN.

## WEX1 · PROVED · A finite-rank kernel per energy fibre

Use ℏ=1 and the same envelope units. Work on the one-electron-per-rail sector. In the fibre of total envelope energy E extend first-energy functions by zero outside the physical interval (−carrier,E+carrier). Let J be this extension followed by unitary Fourier transformation from dx/(2π) to dz. The conjugate z is relative arrival. All maps act fibrewise with the same formulas, hence are measurable and preserve total energy.

Add an initially blank degenerate register sector orthogonal to the d output labels. Define W from blank to labels by

    (Wg)_j(x) = 1_{|x|≤w/2} g(x+c_j)

on the physical interval, with zero extension understood. This contraction uses disjoint source intervals. On the incident vector a it is isometric because translated signal and reference remain physical by the carrier margin. Put b=Wa, so W* b=a by positivity of I−W*W. The off-diagonal self-adjoint block G with lower block W and upper block W* rotates a to −ib at area π/2. This realizes exactly the occupied action of CEC2, with a separate blank sector.

Project in z onto constants on each bin of length h inside [−L,L], zero elsewhere, with 2L/h integral. Write P for this orthogonal projection and B=J*PJ acting identically on all labels. Replace G by D=BGB, a self-adjoint contraction. Its relative-time representation before physical compression is P(JGJ*)P, supported on the finite square and of rank at most (d+1)2L/h per fibre. Equivalently D=J* [P(JGJ*)P] J. The physical J image is a proper subspace. Its projection JJ* can regenerate tails, so the outgoing wave is not asserted to have compact support. The square describes the kernel in the interaction form, with arbitrary coherent coupling between bins and total-energy dependence.

## WEX2 · PROVED · Uniform control error

For any normalized vector v in span(a,b), the first envelope energy obeys |x|≤1/4 on its support since n_j≤508. Consequently ‖∂z Jv‖≤1/4. Also ‖zJv‖≤M=65152π+1. Indeed in x at fixed E the product rule differentiates the signal and the shifted reference. The normalized cosine has derivative norm π/w and zero traces. The tapered reference including offset has squared derivative norm 5/(γπ²)+τ²<1 by direct integration of its two ramps. Translation preserves the derivative bounds. Before transfer the terms are disjoint in x, afterwards orthogonal in labels, and blank and occupied sectors are orthogonal. Zero extension creates no jump for these inputs. These estimates integrate over total energy as in CEC1.

Outside the window the norm loss is at most M/L by the second moment. On each bin the norm error from replacing a function by its average is at most h times its derivative norm, by averaging differences and applying Cauchy–Schwarz to the integral of the derivative. Thus ‖(I−B)v‖≤M/L+h/4=:e. The same holds for Gv. Expanding G−BGB=(I−B)G+BG(I−B) gives error ≤2e on this entire trajectory. Integrating the derivative of exp(−i(π/2−s)D)exp(−isG)a over s gives final vector error ≤πe. No approximation in operator norm on arbitrary inputs is needed.

For any duration T>0 take interaction Hamiltonian

    H(t)=(π/T) sin²(πt/T) D on [0,T], zero otherwise.

It has area coefficient π/2, peak norm ≤π/T and peak derivative norm ≤π²/T². Thus positive peak and slew caps A,S suffice with T≥max(π/A,π/√S). The bounded interaction commutes with free total energy by construction, so this evolution is exact in the interaction picture. T controls switching only. It is independent of the latency required to collect or store the two input fields. A strict Fourier bandwidth cap is not assumed.

## WEX3 · PROVED · Decision margin

For L=8000000 and h=1/100 the [rational check](checks/window.py) charges 1600000000 bins per fibre. This is a sufficient basis size, not a lower bound or a device count. Every effect probability differs by at most the vector error (pure-state trace distance). Only the joint survival branch changes. By CEC2 the worst success is therefore at least

    0.446005 − (16/25)πe > 0.389492.

Against the lossless CEC1 upper bound 0.227108 the gap exceeds 0.162384. See the [receipt](experiments/window.txt). This bound is for a designed continuous code with the original long signal tails.

## OPEN · Causal implementation

Finite relative-time support of an interaction form and a smooth external pulse do not supply a causal local Hamiltonian. The model still grants general two-body kernels, a continuum of energy fibres, ideal storage and degenerate register readout. In particular a kernel can couple an early bin to a late bin in either direction. Next test whether a forward-only delay network with an explicit memory bound realizes the same occupied action. No hardware or universal ceiling verdict follows.
