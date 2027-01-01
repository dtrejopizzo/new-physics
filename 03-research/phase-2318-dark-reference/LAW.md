# Dense support with general blank commands
## Record check
[2317 D](../phase-2317-dense-sweep/LAW.md) reopens because the entire waveform is free. Local searches including context for dense support and one-sided Bessel arguments found no equivalent result. [Metadata](bibliography/). The plateau envelope and stopped comparison were chosen during analysis.

## DR2318A · CONDITIONAL · Contract
Keep [2317 A](../phase-2317-dense-sweep/LAW.md) including its real signs, either modulation type, fixed positive known thermal temperature, fixed ε, nominal hardware and one independent terminal blank per attempt. Replace the command family by all complex Lipschitz drives b with fixed positive peak and slope caps and zero endpoint values. Write T=√C on the line. The row is v=conj(Fb) exp(−∫_t^{1/2}|Fb|²/2), extended by zero, and the click probability is ||Tv||². Its complement is uniformly positive since ||v||²=1−exp(−∫|Fb|²). Only the blank is read.

## DR2318B · PROVED · Dark reference construction
Write J=ceil(log K), s=D J for a sufficiently large fixed D. Start with a real smooth bump between zero and one equal to one on [−1/4,1/4], supported in (−3/8,3/8). Convolve it J times with the uniform probability density on [−1/(16J),1/(16J)] to obtain u. It retains a plateau covering [−1/8,1/8], compact interior support and uniform derivative bounds of every fixed order. Then ||T M_s u||=O(K^−6). Indeed below angular frequency πs after modulation, the original frequency has magnitude at least πs, so each convolution multiplier sinc(ξ/(16J)) has modulus at most 16/(πD). Above πs the thermal square root is exponentially small. Choose D to meet both powers. Larger positive shifts obey the same estimate.

For each candidate site j (both choices per cell) and z in {1,−1,i,−i}, prescribe the nominal row

    w=c u (M_s/s + z M_{s−j}/K).

Set b=conj(w)/√(1−∫_t^{1/2}|w|²). Differentiating the denominator squared proves the exact nominal row identity. Uniform bounds on w and its derivative are O(c), so small fixed c fits both caps. Actual survival relative to nominal differs from one by O(K^−2). Indeed for amplitude modulation the linear exponent change is proportional to K^−1 ∫ R|b|². The periodic mean-zero R has a primitive of sup norm O(K^−1): multiply its Fourier coefficients by χ(l/K)/(2πil), where χ is smooth compactly supported away from zero and one on both signed bands including the pilot. This kernel has L¹ norm O(K^−1) by periodizing the rescaled inverse transform of χ(x)/(2πix) (integrable by two integrations by parts, with the stated Fourier coefficients by substitution). Integrate against |b|² by parts. The quadratic change is O(K^−2) directly and phase modulation has none.

Put τ=1 for amplitude and −i for phase. The actual filtered row equals

    c u [z M_{s−j}/K + τε M_s conj(H)/(Ks)] + O_L²(K^−2).

Indeed the nominal positive term is dark, the first-order perturbation of the reference is O(K^−2), and the uniform profile Taylor remainder is O(K^−2). The positive H shifts are suppressed and T can be replaced by identity on the displayed negative shifts to arbitrary polynomial order by uniform smoothness and the thermal tail for 1−C. The coefficient sum grows at most polynomially. Thus each probability is O(K^−2) and its displayed-row approximation costs O(K^−3).

## DR2318C · PROVED · Joint inversion
Write h for the coefficient vector of H over all candidates and the pilot, padding absent entries by zero. For the Gram matrix G of u M_{−j} on this list, phase cycling gives

    K² s [(p₁−p₋₁)+i(pᵢ−p₋ᵢ)]/(4c²ε) = τ(Gh)_j + O(s/K).

Here the inner product is linear in the second slot. Include the pilot as another reference setting. G has spectrum in [1/4,1] by integrating on the plateau of length 1/4 for the lower bound and all I for the upper bound, using frequencies divisible by four. Use ceil(K³ log⁵ K) attempts per probability. Each complex estimate has variance O(K²s²/(K³ log⁵ K))=o(a²), and squared bias O(s²/K²)=o(a²). Applying G inverse gives total expected squared error o(m a²) for τh. Choose the larger modulus in each cell. A mistake costs at least a²/2 in squared error by the triangle inequality. Thus O(K⁴ log⁵ K) attempts give vanishing worst expected error fraction without knowing the signs or type.

## DR2318D · PROVED · One-sided information budget
Use the fixed signs and admissible vertices from [2317 D](../phase-2317-dense-sweep/LAW.md). Fix a word and command. Write x=Tv and x_i for the filtered row after a valid bit flip, d=εa/K. Uniformly for unit vectors y,

    Σ_i |⟨y,x_i−x⟩|² ≤ const d².

To verify, write R_i−R=a r_i where each r_i is a signed sum of four distinct exponentials, disjoint across i. The conjugate profile change is d r_i times a common bounded function (1 or −i conj(F)) plus O(d²). The survival exponent change is zero for phase and −d∫_t^{1/2} F|b|² r_i plus O(d²) for amplitude. Taylor expansion therefore gives the row change as d times a common bounded linear map on L²(I) applied to r_i, plus O(d²) in norm. The map consists of bounded multipliers, the interval integration operator (norm at most one), zero extension and T. Bessel applied to its adjoint gives the assertion since m d² is bounded.

Charge an edge to the word with larger click probability for this command. If ||x||>0 the positive norm drop is at most |⟨x/||x||,x−x_i⟩| by convexity. At zero there are no positive drops. The squared difference of complement square roots is bounded by a constant times squared norm drop by A. Thus the sum of charged one-step squared Hellinger distances (sum of squared root differences) is O(d²), even at dark settings.

For each edge stop both history laws on leaving likelihood ratio [1/2,2], including singular exits. Condition on a common random seed. The stopped squared Hellinger distance is the sum over active prefixes of the geometric mean of prefix probabilities times the conditional squared Hellinger distance, by telescoping affinity. This weight is at most √2 times the prefix probability at whichever endpoint is charged. Sum over edges, drop the active indicator and use the preceding budget separately at each vertex and prefix. The total is O(2^m n d²). Stopped total variation dominates full total variation up to factor three: the common mass on exit leaves that could be separated later is at most the sum of absolute probability differences there by the exit ratio. Stopped variation is at most Hellinger distance by Cauchy–Schwarz. Averaging over seeds and surviving edges gives mean full variation O(√(n d²/m)). The edge testing argument of 2317 D now forces worst expected error fraction at least 1/2−o(1) for n=o(K⁴ log K). This proves power four up to logarithms for either modulation.

## DR2318E · NUMERICAL · Limits
[Control](checks/control.py) enumerates finite stopped comparisons and exact complex cycling only. The gain over 2317 uses broader commands at the same fixed peak and slope caps. Neither the dense calibration task nor its power is automatically the risk of reconstructing a bare electron pair. Arbitrary profile classes, unknown hardware drift and joint use of source records require separate arguments.
