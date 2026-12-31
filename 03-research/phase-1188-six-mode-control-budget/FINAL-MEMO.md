# CLOSED · A simultaneous sufficient control budget

## Record check

Reopen [1187-1](../phase-1187-interleaved-phase-reference/FINAL-MEMO.md) using the aperture of [1108B](../phase-1108-shared-collector-separation/FINAL-MEMO.md), [085A](../phase-085-capture-action/FINAL-MEMO.md) and [114 SWR1](../phase-114-switch-response/FINAL-MEMO.md). See [search](bibliography/) and [rational check](checks/control.py). This is an assumed linear chiral Markov model. No device parameters were measured. The budget was selected for sufficiency.

## SCB1188A · PROVED · Six-row capture

Use duration T, normalized time s in [0,1] and u=s−1/2. Keep the same two Alice and four Bob modes of 1187. The six orthonormal temporal functions span w(u) exp(2πi(576+2j)u), j=0,...,5, with w the 48-box convolution in 1108B. Remove 581 cycles per aperture by a common locked rotating frame. This requires a carrier angular frequency 2π·581/T or equivalent known register detuning with the appropriate sign. The control bounds below apply to the complex envelope.

Let R(s) be the column of conjugated demodulated functions scaled by √λ, λ=197/200. Then ∫RR*=λI, ||R||≤√12 and ||R'||<780. Indeed the central half-aperture implies the coefficient norm of every normalized combination is ≤√2. Pointwise evaluation therefore has norm ≤√12. Differentiating one box of width 1/192 gives a difference of two translates of a function in [0,1] times 192, and residual carrier frequencies are at most five cycles. Thus the derivative bound is √12(192+10π). Both envelope and first derivative vanish at both endpoints.

Assume known uniform register damping γ/T, 0≤γ≤0.001 during capture, with independent empty loss ports and empty initial register. In normalized units, with no residual internal Hamiltonian, use

    W'=γW/2+RR* W^(−*)/2,   W(1)=I,   β=W^(−1)R.

The terminal input kernel is Wβ by linear variation of constants. Differentiation gives WW*=exp(γs)[exp(−γ)I−∫_s^1 exp(−γt)R(t)R(t)*dt]. Its minimum eigenvalue is at least 1−γ−λ=0.014 or larger. Hence the solution continues backwards with inverse norm <8.5. The terminal register is equivalent to the six collected modes attenuated by λ with independent vacuum completion by row orthogonality. The physical coupling is β/√T. Since β'=W^(−1)R'−(γ+||β||²)β/2,

    ||β|| < 30,    ||β'|| < 21000.

A known first-order envelope line with response time τ≤T/1000 and zero initialization implements β exactly using drive β+(τ/T)β', of norm ≤51. This assumes arbitrary synthesis of that drive, not a strict Fourier cutoff. Its angular pole frequency is at least 1000/T. The exact dimensionless coupling action is −log det(W(0)W(0)*)−6γ by the determinant derivative. It is at most 6 log(1/0.014), and at zero damping equals 6 log(200/3). The latter is necessary for this equal capture spectrum in the lossless one-port model, whereas the slew and response limits are sufficient only.

## SCB1188B · PROVED · Thermal replacement cost

Prepare the signal independently on the specified positive-band modes with band [384,768] in cycles per aperture. On their orthogonal complement take a gauge-invariant quasifree state with covariance the compression of the Fermi multiplier at chemical potential zero and dimensionless temperature k_B Θ T/h ≤4. Here h is Planck's constant. This preparation replaces the selected modes, and assumes independence between shots. The residual six ports are the normalized differences between temporal modes and their signal components with signal transmission p=1/2. Below frequency 192 the signal components vanish. The 1108B tail proof applies with distance 576−192=384=8·48, so each normalized residual has squared mass at most 2·4^(−48) there. Above 192 the occupation is at most exp(−48)<2^(−64), since exp(3/4)>2. The total expected residual count is at most

    ε = 12·4^(−48)+6·2^(−64).

Gauge invariance makes the vacuum sector a mixture component and its complement has weight at most ε. Thus the projected squared disk risk changes by at most 4Nε for either strategy. The capture loss ports are separately assumed empty. This estimate does not thermalize the prepared source.

## SCB1188C · CONDITIONAL · Timed controller and finite risk

Use the same timing distinction as 1187. The classical arm has unrestricted measurement of the six ideal collected outputs completed before the label, all 100000 signal slots, oracle phase and at most 0.01 bit of advance label information per trial. Only the quantum arm pays the extra capture attenuation above. Assume the following schedule per slot.

* Capture for T. Rotate and measure Alice during the next T. Receive the correct label by the end of that interval, after the classical record deadline. Rotate and measure Bob during the following T. Reserve T for reset and classical overhead. Readout is ideal at the rotation endpoints.
* For each bank choose a Hermitian logarithm H with norm ≤π of the required one-body unitary exp(−iH). A pulse 2 sin²(πs)H/T in angular units over duration T realizes it by integration. Peak and slew are ≤2π/T and 2π²/T². The same first-order compensation needs peak ≤(2π+2π²/1000)/T. This assumes independently programmable Hermitian couplings and exact basis conventions.
* After capture assume uniform independent erasure rates ≤1/(2000T) on both banks, constant across slots and independent of settings. Survival over the combined 3T is at least exp(−3/2000)≥1997/2000. Assume Bob depolarization toward I/4 at rate ≤1/(2000T) during the 2T wait and rotation, hence contrast ≥0.999. These channels commute with their respective rotations. Alice is otherwise coherent. Require common source phase offsets within each block as in 1187. At slot spacing 4T a continuous offset sampled once per preparation with angular drift ≤1/(80000T) suffices since 3996/80000<0.05. This does not bound waveform distortion within a shot.

Use the interleaved product estimator with 50000 pilots and 50000 signals. Coincidence probability in the vacuum component is at least η=(1/4)λ²(1997/2000). In 1187 the reciprocal-count bound and empty-group probability both decrease with the common success probability. Thus substituting this lower bound and the thermal allowance above suffices. The [receipt](experiments/control.txt) gives normalized worst risk <2.256641 versus >2.280070 for the classical arm, using NP/4=6250 throughout. No survival calibration is required beyond the guarantee. The strict comparison is small and specific to delayed disclosure.

## Next decision · OPEN

Test control miscalibration on the actual six-row carrier, especially whether pilot cancellation survives non-scalar mode errors. The assigned bandwidth, losses, reference, preparation, reset and isolation have not been validated jointly in hardware. The result neither optimizes the complete control frontier nor resolves the original unrestricted fixed-source problem. Priority remains open.
