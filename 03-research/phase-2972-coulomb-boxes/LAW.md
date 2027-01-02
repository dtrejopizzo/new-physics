# Coulomb phase with all orbital excitations retained
## Record check
[Design](DESIGN.md), [screen](bibliography/), [encoder](../phase-2971-repulsive-encoder/LAW.md). Reopen 2971-7. Unlike the propagation models of 1339–1340, confine both particles during the gate and control the exact evolved vector on the input space. Constants selected analytically for sufficient slack.

## CB2972A · CONDITIONAL · Four boxes
Write κ for the repulsive energy-length coefficient, m for effective mass, a=ℏ²/(mκ), D=5a, E=κ/D. Two arms each have two aligned cubic Dirichlet boxes of side D/10. Centers are (0,i√3 D,0) and (D,j√3 D,0), i,j in {0,1}. Use one polarized electron per arm. Disjoint supports identify the antisymmetric sector unitarily with the ordered tensor product by normalized wedging. Infinite walls make rail sectors invariant. In each sector use the sum of Dirichlet kinetic operators plus κ/|x−y| for duration πℏ/E. In cube products the kinetic domain is the sine-series domain with square-summable energy-weighted coefficients. The real potential is bounded by 2E since interarm separation exceeds .825D, hence the sum is self-adjoint there with compact resolvent. Assume ideal preparation of the product ground orbitals of the empty boxes, isolation during dwell, switched interaction and subsequent common transfer as in RE2971. No claim about fabricating the walls or switch.

## CB2972B · PROVED · Point-charge accuracy
Use D,E units. Let R be the center displacement, l=|R| equal to 1 or 2, and u the relative displacement from centers in the product kinetic ground distribution. Each centered coordinate has density 2 cos²(πx/L)/L on the side interval of length L=.1. Integrating x² gives L²(1/12−1/(2π²)). Thus v=E_ground |u|² is six times this value, the covariance is isotropic and |u|≤√.03<r=.175.
Write V=1/|R+u|. Its expansion is 1/l times the power series of (1+2ct+t²)^(−1/2), with t=|u|/l and c the angle cosine. Factoring into conjugate factors with phases ±arccos(c) bounds every coefficient by one by convolution of the absolute binomial coefficients (the coefficients of 1/(1−t)). Odd terms vanish on averaging by inversion. The quadratic term (3c²−1)t²/2 averages to zero by isotropy. Consequently

    |μ−1/l| ≤ .03 v/(1−r),    μ=E_ground V.

Also the standard deviation is at most b=.067 since the mean minimizes squared distance to constants and |V−1/l|≤|u|/(1−r)². The mean bound is fourth order in box width and needs cubic symmetry.

## CB2972C · PROVED · Full orbital bound
Subtract the common kinetic ground energy. The next kinetic level is at 3π²·100/(2·5)>270. Let φ be the kinetic ground vector, Q its orthogonal complement projection, H the shifted interacting operator. Its ground energy e satisfies 0≤e≤μ<2 by positivity and trial expectation. On Q the compression is at least 270. Therefore a normalized ground vector ψ has nonzero φ component and

    Qψ=−(QHQ−e)⁻¹ QVφ ⟨φ,ψ⟩

with inverse on Q. Since ‖QVφ‖≤b, projection back gives 0≤μ−e≤b²/268. The formula also forces simplicity and ‖Qψ‖≤b/268. The projection of φ off ψ has the same norm. Evolving this remainder instead of multiplying it by the ground phase costs at most twice that norm by unitarity, uniformly over the entire excited spectrum. At normalized time π the distance from exp(−iπ/l)φ is at most

    ε=2b/268 + π(.03 v/(1−r) + b²/268).

This is an input-space bound. The full interaction need not be small in operator norm integrated over the gate.

## CB2972D · PROVED · Transfer to the joint experiment
The ideal phases in order 00,01,10,11 are −1,−i,−i,−1. Multiply both second rails by −i and remove a global minus sign to obtain controlled Z. Different rail sectors have orthogonal error vectors. Thus the maximum sector error bounds the isometry difference even on entangled inputs by summing squared norms. Purification and contraction give the same trace distance bound for arbitrary common downstream channels including any fixed treatment of excited orbitals consistent with the ideal map on ground inputs. No postselection on surviving orbitals is used.
Allow additional independent-attempt input trace error plus integrated bounded Hamiltonian mismatch divided by ℏ up to .0002 per attempt. The triangle inequality and RE2971 sensitivity then give the .001 budget. Apply that proof to the vacuum comparison first, then transfer to the thermal record under its unchanged bath assumptions (excited source leakage must be routed to local dumps before the same four lane ports). Thus radius below .097 and both tests for max(|x|,|y|)≥.9 retain joint confidence above .95 at 100000 attempts. This is a power result under the alternative.

## CB2972E · NUMERICAL · Rational margins
[Rational replay](checks/control.py), [output](experiments/control.txt). Using 3<π<22/7 gives ε≤1316177/1694000000<.0008. The reserve is sufficient, not a measured precision.

## CB2972F · NO-GO · Identical distances
Move the second arm's rail separation to the z direction with both arms centered transversely, keeping x separation D. All four distances now agree. Independent reflections of y and z unitarily identify all four orbital Hamiltonians and their kinetic ground inputs. In particular the projected ground-to-ground amplitudes coincide at every time. Even after arbitrary local rail phases this projected map cannot realize a nonzero multiple of controlled Z since its diagonal entries factor. This excludes a phase gate on the original orbital outputs, not every use of excited orbitals.

## CB2972G · OPEN · Real barriers
Infinite walls exclude tunneling by construction. A finite barrier changes domains and need not be a small bounded perturbation. Seek a direct dynamical estimate allowing tunneling and an always-on interaction during switching. The trine inputs, detector efficiencies and ideal lane coupling still need physical audit.
