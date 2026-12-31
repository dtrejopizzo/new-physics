# CLOSED · A finite, calibrated separation near zero

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Constants and interval chosen after analytic bounds. Use the [RA1356B–C](../phase-1356-reference-access/FINAL-MEMO.md) ideal independent uniform rotations. Each signal has covariance 3I+2cJ before the common rotation with a fresh reference. Its unknown stationary density σ has diagonal I/3, gap-four entry 1/32 and adjacent upper vector z of squared norm x in [x₀,X]=[1/256,9/1024]. No additional jitter, loss or side information revealing angles. Take a=1/2000 and t=a². Loss is squared error for every c in [−a,a]. All risk bounds are unconditional.

## FA1357A · PROVED · A calibrated coherent upper bound

Spend m=16000 launches on known c=1 oriented pilots and n=84000 on unknowns. Use the unclipped ideal simultaneous pilot moment of [DR1355A](../phase-1355-direct-reconstruction/FINAL-MEMO.md) with D there equal to identity. The pilot average V satisfies E V=z and E‖V‖²≤x+P with P=57/(4m). The two receivers below have the same access to 100000 fresh reference particles. The comparator is even granted σ for free.

Write F=16/37, D=3F and B=i(4/37)(a_op*)² for the raising part of the unrotated score, where a_op is oscillator annihilation. Given any vector v form the strictly upper gap-two matrix Z_v with entries v and measure

T_v=3(B⊗Z_v+B*⊗Z_v*).

As in RA1356B the self-adjoint domain is the direct sum domain of the finite total-excitation blocks with square-summable images. This is an ideal coherent measurement with setting chosen from the pilots. Since T_v is invariant under common rotation its moments can be computed before twirling. They satisfy

E T_v = D c Re(v* z),     E T_v² ≤ D(1+c²)‖v‖².

Indeed the coherent displacement α has E|α|²=5/2 and E α²=2ic by the vacuum mixture. Thus E B=8c/37. Normal ordering and Gaussian fourth moments give E[(a_op*)² a_op²]=2(5/2)²+4c², E[a_op²(a_op*)²] greater by 12, and E[(a_op*)⁴]=−12c². The opposite-direction terms in the square contribute 3(4/37)²(37+8c²)‖v‖². The same-direction pair contributes in absolute value at most 9(4/37)²·12c²‖v‖²/32 by the fixed gap-four entry and 2|v₁v₂|≤‖v‖². These bounds give the displayed inequality.

Use v=V on all unknown copies. Let Y be the sample average of T_V/D. Estimate by λY clipped to [−a,a], where R=(1+t)/(nD) and λ=t x₀/((x₀+P)(R+t x₀)). Conditional independence, Cauchy–Schwarz and the pilot moments give risk at most

c²(1−2λx)+λ²(x+P)(R+c²x).

The [rational check](checks/local.py) verifies 2λX<1 and λ(R+t(2X+P))<2t. The envelope therefore peaks at c²=t and x=x₀. Its maximum is less than t−346t².

## FA1357B · PROVED · A finite likelihood remainder for arbitrary readout

For the converse fix one reference with x=x₀ and equal adjacent magnitudes, and allow N=100000 unknown copies. At c=0 the oracle in [RO1342B](../phase-1342-reference-order/FINAL-MEMO.md) is the classical displacement density f₀ times I/3. Here the full oracle at c supplies the displacement in laboratory coordinates after the common rotation, with matrix density M_c obtained by averaging the rotated normal f_c of covariance sI+2cJ, s=5/2, against the co-rotated reference. The receiver is not given the displacement. This more informative representation is used only to control remainders, since it can prepare the physical displaced vacuum and forward the reference.

Set L_c=3M_c/f₀, with inner product integrating normalized matrix trace against f₀. For a fixed physical measurement, its scalar output likelihood ratio relative to zero is the image of L_c under a linear contraction in mean square. Indeed, conditionally on displacement the induced POVM on the reference gives each event effect E. The functional tr(E L)/3 is bounded in square by (tr E/3)(tr(E L²)/3) for Hermitian L. Integrate using Cauchy–Schwarz, divide by the zero event probability and sum over a partition. Taking all partitions gives the contraction, also for N-fold products and collective POVMs.

The inner product of L_c and L_d equals K(y), y=16cd/25, where

K(y)=average over θ of 3 tr(σ U_θ σ U_θ*) (1−2y cos(2θ)+y²)^(−1/2).

To verify, integrate the product of two rotated normal densities divided by f₀. After whitening, their covariances are A=I+(2c/s)J and G=I+(2d/s)J_θ by rotation invariance. The Gaussian integral gives the inverse square root of det(A)det(G)det(A⁻¹+G⁻¹−I), valid near zero by positivity. Multiplying the middle quadratic form on the left by A and right by G reduces this determinant to det(I−(A−I)(G−I)). The product of the two reflections has eigenvalues exp(±2iθ), giving the formula.

The weight is nonnegative, has average one and equals 1+6x₀ cos(2θ)+6|σ₀₂|² cos(4θ), using level indices 0,1,2. Thus K has constant coefficient one and linear coefficient 3x₀. All higher coefficients have absolute value at most one: expand the two factors (1−y exp(±2iθ))^(−1/2) by the binomial series, whose absolute convolution is the series for (1−y)⁻¹. Differentiation in the oracle Hilbert space is legitimate since near zero all density derivatives of fixed order are polynomially bounded times a Gaussian with variance at most 2.75 and their squares divided by f₀ are integrable.

For N copies use K(y)^N. At y=16t/25 set b=3x₀ y, r=y²/(1−y), u=N(b+r)<1. The squared norm of the even average of the two endpoint likelihoods minus one is bounded by E₂ below, and that of the odd half-difference minus a times the zero derivative by E₃:

E₂ = Nr+u²/(2(1−u)),

E₃ = Nyr+N²(br+r²/2)+u³/(6(1−u)).

Indeed combining the inner products at ±y selects the even or odd coefficients. Pairing with the derivative at zero subtracts precisely the linear term from the squared odd norm. For degree at least two a single active factor contributes at most Nr. For degree at least three a single factor contributes Nyr and two active factors must include at least one higher order term. The rest follows from the binomial bound N^j/j! and a geometric tail. The contraction transfers both estimates to the actual outcome likelihoods.

## FA1357C · PROVED · Separation even for biased collective reference-first protocols

Let p± denote the endpoint outcome densities relative to the zero law, h=(p₊+p₋)/2, g=(p₊−p₋)/2. For an arbitrary collective measurement of all references with only classical output followed by any collective conditional signal POVM, the zero derivative has squared norm at most 2Nx₀F by RA1356C. Thus ‖g‖₂≤√(2Nx₀Ft)+√E₃. This step uses the restricted physical derivative, not the oracle derivative.

The equal-prior endpoint Bayes risk is t(1−J), J=E₀[g²/h], by posterior means with zero contribution at h=0. For 0<δ<1 and |g|≤h,

g²/h ≤ (g²+(1−δ−h)₊)/(1−δ).

This follows directly by subtraction when h<1−δ. The positive part is bounded by (1−h)²/(4δ) by completing a square. Consequently

J ≤ ((√(2Nx₀Ft)+√E₃)² + E₂/(4δ))/(1−δ).

With δ=1/125 the [certificate](experiments/local.txt) gives J<344t. The worst risk is therefore greater than t−344t², strictly above the calibrated upper bound. Separate pilot calibration reduced to classical settings before the experiment can be simulated for known σ. The classical interface prohibits retaining any pilot quantum system correlated with the reference stage, since such a system could transmit quantum information across the cut. This comparison does not cover keeping quantum reference memory or interleaving signal and reference operations in both directions.

## FA1357D · NO-GO · Large-effect interpretation of this certificate

The computed lower bound on the difference exceeds 213 times 10⁻¹⁵ in squared parameter units. This is a small guaranteed separation on a narrow interval, not a measured improvement. The zero estimator alone costs only t=2.5 times 10⁻⁷. To bound the possible improvement, replace 2Nx₀F above by the unrestricted 3Nx₀F of RA1356B. The resulting J is below 0.001 by the checked arithmetic. Thus even an informed coherent oracle has risk above 0.999t, while the classical minimax risk is at most t. A large relative risk reduction is impossible on this interval. At a=1 the geometric tail condition already fails, so this proof gives no global separation.

## OPEN

The pilot receiver assumes ideal alignment and full spectral measurements, without the aperture and drift errors of earlier work. Seek a wider parameter range, finite readout and a macroscopic resource-matched risk advantage or a converse. This phase is not a grand gate closure or a priority determination.
