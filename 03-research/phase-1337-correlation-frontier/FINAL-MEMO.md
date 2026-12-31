# CLOSED · A shared record for continuous phase-space correlations

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Parameters for the risk example selected after deriving the comparison. The target is a phase-space shear correlation of mixed one-electron packets, not arbitrary pure-state phase.

## CF1337A · PROVED · Continuous family and controls

Use [UF1336](../phase-1336-universal-flight/FINAL-MEMO.md) domains, τ=1/2, ℏ=1. Put J equal to the two by two exchange matrix. Displace a vacuum Gaussian of covariance I/2 by a centered classical Gaussian with covariance (v−1/2)I+cJ for |c|<v−1/2. The symmetric covariance of X,P becomes vI+cJ. Every unit quadrature u gives a centered normal of variance v+c uᵀJu by Gaussian convolution (vacuum rotations preserve the oscillator ground state). Both coordinate marginals are constant in c. Thus any adaptive sequence of separate X or P measurements on fresh copies has identical law throughout the family.

Use the joint Y,Z record with additive Gaussian meter covariance M for Q,−K. Its covariance is vI+cJ+M by factoring the characteristic function of every linear combination across the product input. For a pure squeezed meter the eigenvalues are exp(±2r)/2, |r|≤R. Such states follow by dilation of the vacuum wavefunction and oscillator rotation, with mean meter oscillator energy cosh(2r)/2 for (Q²+K²)/2. Mixed Gaussian meters with the same eigenvalue ratio add independent Gaussian noise, since their determinant is at least 1/4 by Gram positivity. The pure comparison thus bounds their information by conditional expectation of scores.

To price switching, multiply the entire UF1336C generator by g(t)=sin²(πt/D) on 0≤t≤D, zero outside, D=π/2. The spectral evolution depends only on the integral D/2=π/4. Peak multiplier one, peak slew two, zero endpoint slopes. In the class with these peak and slew caps, nonnegativity and zero endpoints, duration must be at least π/4+1/2 by integrating min(2t,1,2(D−t)) (for D≤1 area ≤1/2). This prices a controllable kinetic coefficient as well as the trap. It assumes exact integrated gain, unbounded spatial aperture and continuous output. It imposes no strict Fourier cutoff. No fixed-mass electron implementation is inferred.

## CF1337B · PROVED · Sharp local comparison with unknown spread

At c=0 use meter principal axes. Write a,b for v plus the two meter eigenvalues. In these coordinates J has diagonal h,−h and off-diagonal k with h²+k²=1. With output x,y the scores for a,b and off-diagonal covariance are respectively

(x²−a)/(2a²), (y²−b)/(2b²), xy/(ab).

Differentiation of the normal density gives these formulas. Independence and fourth moments give orthogonal scores of squared norms 1/(2a²),1/(2b²),1/(ab). Projecting the c score off the v score (sum of the first two) leaves information

2h²/(a²+b²)+k²/(ab) ≤ 1/(ab) ≤ 1/(v+1/2)².

The second inequality uses the eigenvalue product and arithmetic mean. Equality requires the vacuum meter, which suffices. This is sharp for one fixed Gaussian additive parent repeated independently.

For a single quadrature with t=uᵀJu even known v gives t²/(2v²) at zero. Adaptive scores have conditional mean zero so their variances add. Equal allocation to the two diagonal directions t=±1 attains the bound even with unknown v by cancelling the cross term. Thus the balanced parent beats the best single-quadrature design precisely for v>(1+√2)/2. Below this threshold it loses. Even alternating squeezed parents aligned with J and swapped on half the shots cancels nuisance coupling, yielding (a⁻²+b⁻²)/2, tending to the single-quadrature bound as r increases. Fixed-parent optimality does not extend automatically to schedules.

## CF1337C · PROVED · Finite-sample minimax separation

Choose 13≤v≤14 and |c|≤1. Allow independent additive centered Gaussian electronics noise with unknown common covariance dI+eJ, |e|≤d≤1/4, stationary across sample and calibration. Take 92000 signal copies and 8000 independent vacuum blanks with the balanced parent. Subtract blank mean YZ from signal mean YZ. Expectations are c+e and e. A centered bivariate normal with equal variance w and covariance z has product variance w²+z² by differentiating its moment generating function exp((w(s²+t²)+2zst)/2). Hence uniform squared risk is at most

((14.75)²+1.25²)/92000 + (1.25²+0.25²)/8000 = 761/294400.

For any one-quadrature strategy allow 100000 noiseless signal reads, v=14 disclosed, arbitrary classical feedback, randomized directions and biased estimates. This oracle can simulate electronics noise or blanks. Each conditional Fisher information is t²/(2(14+ct)²) ≤ 1/338. Give c density cos²(πc/2) on the unit symmetric interval, normalized with prior score second moment π². For the joint prior and data score S, integration by parts gives E[(estimate−c)S]=1 since endpoint densities vanish. Clip estimates first to the parameter interval, which only decreases risk. Differentiation is justified by bounded variance away from zero and integrable Gaussian score moments for the finite product with parameter-independent decision kernels. Orthogonality of conditional scores and prior gives E S²≤100000/338+π². Cauchy–Schwarz bounds worst risk below by the reciprocal, strictly above 169/51690 using π²<10.

Consequently joint worst risk is less than 80% of even the oracle single-quadrature minimax risk. This is an analytic comparison in scaled units. The [check](checks/local.py) verifies rational arithmetic only.

## CF1337D · NO-GO · Unpriced drift

If e can change between blank and signal, take d=1/4, blank e=0 and signal e=−c with c=±1/4. All balanced data laws coincide at fixed v. Averaging the two squared errors gives risk at least 1/16 for one choice regardless of sample size. Calibration transfer is decisive.

## OPEN

Test the same task against arbitrary signal-subspace POVMs and correlated environments. A joint Gaussian parent itself belongs to unrestricted one-particle POVMs. Beating one-quadrature receivers cannot certify background leverage. The four gates remain open.
