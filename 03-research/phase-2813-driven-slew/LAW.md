# Three driven slots and the derivative of the physical port column
## Record check
[Screen](bibliography/), [static price](../phase-2812-tail-design/LAW.md), [inverse coordinates](../phase-2790-covariant-capture/LAW.md), [completion](../phase-2792-clamped-plane/LAW.md). Reopen 2812-7 by changing the resource class to driven routing, revisiting 2792 with a different kernel and a differentiated physical completion. Degree, penalty and envelopes selected after exploratory solves. The extra control is charged explicitly.

## DS2813A · CONDITIONAL · Experiment
Retain PD2809A's affine commands, pilots, injection and readout assumptions. Use a fresh empty three-mode passive bank on the entire symmetric clock and one port of norm b=3.5, fixed direction e (last coordinate). Permit arbitrary internal Hermitian routing, zero outside the aperture. Price the full normalized Hamiltonian and its first derivative. No direct field feedthrough. The terminal selection retains the first two slots. This does not establish a three-slot static realization.

## DS2813B · NUMERICAL · Kernel
The [replay](checks/control.py) fixes two raw columns in the CL2792B basis in units of 10⁻⁷. Last four coefficients solve the two parity constraints of TD2812B. Values and first two derivatives vanish at both ends. Exploration used alternating CL2792B solves on the constrained subspace, with 18 basis pairs and curvature weight 3·10⁻⁸ for this witness. Apply inverse positive Gram square root, circular rotation, conjugation for input kernels and √.8 attenuation to obtain z. The raw Gram exceeds .999 I. The same CL2792F checks enclose sharp contrast between .06698 and .0671. The count mass and risk use the full rational values.

## DS2813C · PROVED · Port derivative identity
Use CC2790B–C and CL2792D. Put c=b²/2, v=W⁻¹z, u=√(b²−v*v), p=(v,u)/b, g=W⁻¹(z'−cz), j=−Re(v*g)/u, d=(g,j)/b. A star denotes adjoint. With K the skew block in CC2790C, p'+Kp=d. Write A=dp*−pd*−(p*d)I and U'=U(K−A), U(1)=I. Then Up=e. The actual skew generator is

    J=UAU*=De*−eD*−(e*D)I,    D=Ud.

Since Re(e*D)=0, the same formula applies to D'. Squaring the matrix on span(e,D') and its orthogonal complement gives ||J'||=||D'||, also when D' is collinear with e. Likewise ||J||=||d||. As Ad=−p||d||² and Re p*(d'+Kd)=−||d||² by differentiating Re p*d=0,

    ||J'||² = ||d'+Kd||²−||d||⁴.

This avoids an independent triangle bound on the rotations. The Hermitian Hamiltonian is −iJ. Endpoint zeros in B imply d=d'=0 there, hence C¹ extension by zero. The retained rows are dark to the port before and after the aperture by CL2792D, giving exact guard silence.

## DS2813D · PROVED · Local envelope
Write (h,k)=b(d'+Kd). Differentiating W with W'=Wvv*/2 gives

    h=W⁻¹(z''−cz')−i v Im(v*g)/2,
    Im k=u Im(v*g)/2,     u Re k=−b²||d||²−Re(v*h).

On a cell let n bound ||v||² strictly below b² and G bound ||g||². Then ||d||²≤P=G/(b²−n). With Y bounding ||W⁻¹z''||+c||W⁻¹z'||+n√G/2, C yields

    ||J'||² ≤ [Y²+(√n Y+b²P)²/(b²−n)+b²nG/4]/b².

All inverses exist by the positive Gram floor and the cell slack.

## DS2813E · NUMERICAL · Peak and slew
Convert degree 19 to Bernstein coordinates and bisect five times. Use successive differences scaled by 19·32 and 18·32 in physical normalized time. Elevate the first derivative before subtracting c times the original points. The squared vertex maxima multiplied by 4/.999 account for attenuation, column normalization and WW*≥.2 I. Cumulative derivative maxima in the replay only enlarge Y. [Exact output](experiments/control.txt) gives peak below 31 and slew below 2482, compared to the earlier sufficient 90 and 236000 in CL2792E for another plane. At 2 ps the peak energy divided by Planck's constant is below 2.47 THz. Slew in energy per second is bounded by 2482 ℏ/T². Neither quantity specifies a hard Fourier cutoff.

## DS2813F · NUMERICAL · Paid decision
Apply [PD2809C–E](../phase-2809-plane-deformation/LAW.md) with twice the thermal cost, upper coherence response .054, 43000 targets, 47000 standards, 10000 monitors and floor increment .00067. The replay checks the pilot atom estimate and gives uniform squared risk below .001976011, clearing .002028031. The strict comparison to the exact sine class concerns different internal controls. It is not a matched macroscopic gain over every benchmark.

## DS2813G · PROVED · Sampling stress test
Join exact samples of J linearly on M equal aperture intervals. Convexity preserves peak and the slope cap holds almost everywhere. The uniform error is at most 2482/(2M) by interpolating the two Lipschitz inequalities. For a unit clock input the ideal internal trajectory has norm at most one at every time by the energy identity. Subtracting equations and integrating the perturbed contraction against the drift error gives terminal operator error at most this same bound, including prehistory. Thus combined two-row leakage is at most √2 times it. By [PS2810F](../phase-2810-selective-storage/LAW.md) take endpoint variation four times the operator bound. With M=300000000 the joint guard is below .0000065 and risk below .001979849. This sufficient sample count assumes exact coefficients and is prohibitive. OPEN — exploit the dark endpoint conditions and time ordering to price a much coarser waveform without treating a peak-energy bound as modulation bandwidth.
