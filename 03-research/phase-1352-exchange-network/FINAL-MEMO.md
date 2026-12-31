# CLOSED · Charge-assisted readout of the three-electron exchange spectrum

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use [CX1351B](../phase-1351-collective-exchange/FINAL-MEMO.md) with three occupied input rails, survival one, one spin species and three orthogonal orbital labels 0,2,4. The target A is the sum of allowed label swaps divided by six. The aim is equality of POVMs on the entire one-per-rail sector. This is stronger than estimating purity on product states.

## EN1352A · PROVED · Factorization on the input sector

Let m count occurrences of the middle label 2. Let C cyclically shift the three tensor slots, P=(I+C+C²)/3 and L interchange the two outer-label slots when m=1, acting as identity otherwise. The slots selected by L depend on the location of label 2. This involution commutes with C and m. On m=0,3 the target vanishes. Otherwise

6A = (C+C²)L = (3P−I)L.

Indeed for a single middle label the two allowed moves swap it with either neighbor. Reversing the other two entries then cycling in either direction gives exactly these two words, even with repeated outer labels. With two middle labels the two cycles already give the two moves. The [check](checks/local.py) verifies the integer identity on all 27 words. Thus one needs a cyclic eigenvalue and, only at m=1, an outer exchange sign.

## EN1352B · PROVED · Instrument and fermionic sign

1. Apply the same three-port discrete Fourier matrix F_{ab}=exp(2πiab/3)/√3 to all labels. In the ordered one-electron-per-rail CAR embedding a cyclic permutation of rails gives tensor cycle C with positive sign because a three-cycle is even. The Fourier transform diagonalizes this shift, so P corresponds exactly to total output port index weighted by occupation being zero modulo three. The choice of shift direction only reverses the residue.
2. Separate the middle band without resolving the outer labels. Count middle electrons by port. For m=0 or 3 report zero. For m=2 count the remaining port and set L=+1. For m=1 retain both outer electrons coherently. Measure only their total port index s modulo three as described below. Combine with the middle port to determine P.
3. At m=1 put r=2s modulo three. Possible outer port multisets are (r,r) and the two distinct ports other than r. Bypass r and mix those other two on a balanced splitter identical on both outer labels. Report L=+1 for separate output ports and L=−1 for double occupation, including the bypass. Report (3P−1)L/6, using P here as the measured bit.

To prove step 3, identify the m=1 sector after Fourier transformation with a middle-particle space times the antisymmetric two-outer-particle space, ordering middle creation first. Moving the middle creation through the others contributes a sign depending only on its original slot, unchanged by L. In first quantization L is the swap of the two outer internal labels alone. It commutes with common outer spatial transformations and with spatial occupation projectors. Equal spatial port forces antisymmetric internal state by CAR. On two distinct input ports the symmetric internal sector has antisymmetric spatial wavefunction, staying in separate ports under a common two-port unitary. The antisymmetric internal sector has symmetric spatial wavefunction, which a balanced splitter sends to a superposition of double occupations by expanding the two creation amplitudes. The bypass and mixed branches are orthogonal even after detection. Thus the sign test is exact including superpositions of the two possible port multisets. Middle counts and the outer residue refine the commuting observables without mixing their eigenspaces. Coarsening the reported numbers therefore gives exactly the spectral projections of A, not only their first moments.

## EN1352C · PROVED · Finite control model and tolerance

Use one ancillary electron on three isolated paths b=0,1,2 prepared uniformly. On m=1 couple its number projectors n_b to the outer output port charges N_a for duration D via

H(t)=−(2π/3) f(t) Σ_{a,b} ab N_a n_b,    f(t)=2 sin²(πt/D)/D

in units ℏ=1 for 0≤t≤D, zero elsewhere. Reversing the sign and conjugating the decoding convention also works. All terms commute, the integral of f is one, and the pointer becomes the Fourier column for s. Inverse Fourier readout followed by counting the auxiliary path measures only s, preserving coherence inside a residue sector. This uses a controlled density-density interaction, not passive mixing. On the relevant sector the sum has norm at most eight. Thus peak norm is bounded by 32π/(3D) and peak derivative by 32π²/(3D²). For the rail Fourier transform, inverse and selected balanced splitter, diagonalize each finite unitary and choose Hermitian eigenphases in [−π,π] with exp(−iG)=U. Use fG as one-body Hamiltonian, second quantized on the occupied sector. This gives finite-amplitude smooth switching, without a strict Fourier cutoff. The generators are bounded on each fixed particle sector. The [positive-band embedding](../phase-1348-shared-history/FINAL-MEMO.md) permits identical rail rotations on each band with the same envelope. It does not supply the needed interaction or delay line.

The 66666 blocks use 199998 input electrons and up to 66666 additional pointer electrons, or a resettable three-state memory. Middle-band separation, charging only the selected outer paths, coherence during feedback, ideal counting and timing are explicit assumptions. The reference budget is unchanged. Total hardware resources increase.

For a conservative perturbation test suppose independent blocks with reported scores in [−1/3,1/3] and per-block total variation from the ideal law at most ε=10⁻⁵ uniformly. This is a sufficient design tolerance, not a measured value. The mean shifts by at most ε and variance increases by at most ε because E[(score−x)²] changes by at most ε on this range. Apply the one-sided centered series bound of CX1351C with cap 2/3, variance V+ε and t=0.00237−ε. The [exact check](experiments/local.txt) proves error below 0.01 with the same two-valued estimate and radius 30793/12800000. A sufficient Hamiltonian condition with ideal measurements is total integrated operator norm error ≤ε across the circuit on the occupied sectors, summing per-stage worst branch errors. Indeed integration of the propagator difference bounds state-vector distance by that integral, purification extends to mixed inputs and intermediate instruments contract trace distance. Telescoping across stages gives the claimed sufficient bound. Correlated failures are outside this test.

## EN1352D · NO-GO · Passive level-preserving scattering alone

Allow arbitrary fixed passive one-body unitaries for each label separately, vacuum auxiliary ports, resolved output number detection and arbitrary classical postprocessing. Restrict to the six-dimensional sector with one of each label. The target there is the six-cycle adjacency divided by six. Its maximal eigenvalue 1/3 is simple with constant eigenvector (equality in the sum of squared neighboring differences forces constancy).

A resolved output with one electron per label induces a rank-at-most-one effect. Ordering output creators by label and input creators by rail, its amplitude on each assignment π of input rails to labels is, up to a common phase,

sgn(π) ∏_j U^{(j)}_{a_j,π(j)}.

Here a_j is the fixed output port of label j. If these six amplitudes were a nonzero constant, multiplying the three even equations and the three odd equations would require the same product of all nine selected matrix entries to equal both the cube of that constant and its negative. This is impossible. A positive weighted sum of rank-one effects can equal the maximal rank-one projector only if every nonzero contributing vector belongs to that line, by testing its orthogonal complement. Thus even randomized classical decoding cannot realize the spectral measure. This excludes neither label-changing interferometers nor a different estimator with comparable risk. The auxiliary meter in EN1352C escapes the product form.

## OPEN

Bound achievable interaction error for wave packets of finite duration and bandwidth, including dispersion and missed particles. Test whether a weaker measurement criterion avoids the auxiliary coupling. No device feasibility, priority or grand gate closure follows.
