# Two guard sensitivities under a common pole
## Record check
[Screen](bibliography/), [actuator](../phase-2816-actuator-frontier/LAW.md), [table](../phase-2815-drive-table/LAW.md), [paid experiment](../phase-2813-driven-slew/LAW.md). Reopen 2816-7. Tolerance boxes and tests selected after inspection. Initial hand estimates of ringdown amplitude were too high. The replay uses the integrated squared kernel. A preliminary 2·10⁻⁶ remainder for the outer box failed and was replaced by 2.5·10⁻⁶.

## PL2817A · CONDITIONAL · Model
Keep AF2816E's actual rounded command, nominal τ₀=1/96, initially relaxed actuator, symmetric clock [−32,33], b=3.5 and c=b²/2. Write g=1+α and τ=τ₀(1+β). Both errors are unknown, constant across calibration and target trials. No delay, additional noise, shot-dependent pole or coherent command queries. Charge both exterior guards in Hilbert–Schmidt norm against .0000065. For the paid decision use the static affine family and allocation of DS2813.

## PL2817B · PROVED · Uniform expansion
Let Hτ be causal exponential averaging and d the unfiltered ideal DT2815 table, extended by zero. For unrounded commands the drive deviation is exactly αd+(1+α)βrτ, with rτ=−τ₀ Hτ d'. Its first variation is αd+βr where r=H₀d−d and H₀ denotes the nominal filter. Write A=|α|, B=|β| and t=208/96. The AF2816F estimates give integrated deviation at most

    L=9A+(1+A)Bt+(1+A)2⁻³¹.

Since Hτ−H₀=−β(I−Hτ)H₀ by the transfer functions, replacing the deviation by its first variation costs at most tB(A+2B)+(1+A)2⁻³¹ in integrated norm. In the trajectory difference formula use nominal propagation and the actual input-to-bank state, then substitute the nominal state. State error through each time is bounded by the preceding integrated deviation by passivity. Integration against the next deviation costs at most L²/2. Thus the combined guard of the actual rows differs from the linearized guard by at most

    E=2·10⁻⁹+1.42[tB(A+2B)+(1+A)2⁻³¹+L²/2].

Here the initial term covers the table residual and the factor 1.42 covers two retained rows. No probabilistic independence across guard intervals enters.

## PL2817C · PROVED · Separate guards
Write J for the skew map of DT2815A and F=−c e₃e₃*−J(d). On [0,1] solve

    p'=96(d−p),   x'=Fx,   G'=FG−J(d)x,   Z'=FZ−J(p−d)x.

Start with x=e₃ and all others zero. In the following formulas evaluate these variables at 1 and use subscript D for the first two coordinates. The prehistory input produces a scalar bright amplitude at 0 by integrating against b exp(cs) for s≤0. Its norm is √(1−exp(−64c)). Thus its linear guard vectors are this factor times

    G_D,    Z_D−p x₃ (1−exp(−32(96+c)))/(96+c).

Indeed the bright state after 1 decays at c while the pole variation decays at 96. The post-window input at 1+s has zero gain derivative and pole derivative

    −b p exp(−96s) (1−exp(−(32−s)(96+c)))/(96+c).

Integrating its squared norm gives a factor between (1−10⁻⁸) and 1 times b²||p||²/((96+c)²192), by restricting the lower integral to s≤16. These exterior input intervals contribute orthogonally to the squared row norm.

## PL2817D · NUMERICAL · Forward certificate
The [replay](checks/control.py) regenerates the previous tables. On each cell reverse the local polynomial by binomial expansion and form order-24 forward recurrences in scale 2⁴⁶. Carry the exact polynomial endpoint to the next cell. Reassemble every equation including products through degree 48 with the physical factor 128. The [residual report](experiments/control.txt) bounds all four differential defects by 10⁻⁸ in Euclidean norm. Hence p,x errors are at most 10⁻⁸ by contraction. G error is at most (1+9)·10⁻⁸. Z error is below (1+t+2)·10⁻⁸ by splitting the forcing difference using the true r and approximate x of norm below two. Endpoint rounding in the final product is below 10⁻¹². Replacing the prehistory exponentials by zero costs below 10⁻¹² since 64c=392.

Consequently ||G_D|| lies in (.329,.330), the prehistory pole coefficient in (.0243,.0244), and ||p|| in (2.815,2.816). The joint gain and pole column norms lie respectively in (.329,.330) and (.025,.026). Their real inner product has magnitude below .00321 by the checked unrounded-product interval with the above error allowances. The post-window pole coefficient alone is about .00697. The two sensitivities are not collinear.

## PL2817E · NO-GO · Leakage
The joint guard is bounded above by .330A+.026B+E and below by max(.329A−.026B,.025B−.330A)−E. In addition, orthogonal projection away from the gain column in the real Hilbert space gives the bound

    B√(.025²−(.00321/.329)²)−E > .0229B−E

for B>0. Thus at 400 ppm absolute relative pole error, even adjusting gain within ±50 ppm cannot meet the guard cap, since E<2.5·10⁻⁶. At 21 ppm gain error with exact pole the guard also exceeds the cap. These exclusions are specific to the stored command and the leakage requirement.

## PL2817F · NUMERICAL · Paid robustness
For simultaneous A≤5 ppm and B≤70 ppm, the guard is below .000003532. For the whole response, use the direct bound 2·10⁻⁹+1.42L<.00028. DS2813's ideal thermal accepted endpoint single mass is below .078 after dividing out acceptance. Its covariance trace is below .32² by TD2812F's two-step argument (first below .39, then below .078/.805). Thus [.64+.00028]·.00028 bounds endpoint variation by .00018 using [occupation-sensitive transfer](../phase-2812-tail-design/LAW.md). For the risk reuse the sharp 75355 ppm single mass bin from DS2813 with its 10⁻⁹ error, checking the upper thermal allowance .0762. Apply [PS2810F](../phase-2810-selective-storage/LAW.md) including possible intercept and unequal pilot nonzero masses. The replay gives risk below .002020803. Compared with the AF2816F tracking certificate these sufficient gain and pole radii increase by factors 100 and 350 respectively. No necessity of these inner radii follows.

## PL2817G · OPEN · Next decision
Can the command be designed so both first-order guard columns vanish while preserving paid information and actuator limits? The post-window formula demands control of the exponentially weighted endpoint moment. The prehistory terms additionally require cancellation in the driven bank. No general hardware limit or macroscopic gain follows from the current command.
