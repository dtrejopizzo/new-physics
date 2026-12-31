# CLOSED · Sufficient speeds for an equalized smooth receiver

## Record check

[Protocol](DESIGN.md), [sources](bibliography/), [CACT1](../phase-085-capture-action/FINAL-MEMO.md), [CD1](../phase-083-correlation-disk/FINAL-MEMO.md) and [XC1](../phase-084-cross-calibration/FINAL-MEMO.md). All rates below are sufficient within a specified Markov control model. They are neither measured capabilities nor minimum requirements.

## SC1 · PROVED · Smooth four-mode capture

Take the four real half-sine spectra of FR3 on successive intervals of width W Hz starting at W Hz. Let J be the time-domain column map and T=100/W seconds. On the centred aperture use a real multiplier l equal to one for |s|<=T/4, cos²(2 pi (|s|-T/4)/T) up to |s|=T/2 and zero beyond. Both l and its derivative vanish at the endpoints. Its derivative is bounded by 2 pi/T. Define

    S=J* l J,    epsilon=16/(WT)²,    eta=999/1000,
    lambda=sqrt(eta(1-epsilon)),    K=lambda S^(-1) J* l.

By the frequency derivative estimate in FR3 applied to the central half window, I>=S>=(1-epsilon)I. Since l²<=l, K K* <= lambda² S^(-1) <= eta I. The identity KJ=lambda I holds exactly. Hence CACT1 with zero internal Hamiltonian realizes K on four memory levels. Use its kernel R(s), terminal propagator U(s) and b(s)=U(s)^(-1)R(s). The stored fields split into lambda times the four signal fields and orthogonal environment fields. The latter include initial register noise, all unobserved input modes and the Fermi background. This is an operator identity by linearity, independent of the input state.

## SC2 · PROVED · Explicit controls in physical time

Write d=1-eta, w=||b||² and M=integral w. Then M<=-4 log d <28. Indeed exp(7)>1000 by the finite Taylor sum through degree 11. The inverse propagator has norm at most d^(-1/2). Each rail has time amplitude at most sqrt(W) by Cauchy–Schwarz on its support and time derivative at most 10 pi W sqrt(W) by the same estimate at frequencies <=5W. Thus for L=2040 W^(3/2),

    ||U^(-1) R'|| <= 2(10 pi W + 2 pi/T) sqrt(W) / sqrt(d(1-epsilon)) < L.

Differentiating gives b'=U^(-1)R'-w b/2. At the positive maximum of w the derivative vanishes, giving w^(3/2)<=2L. Consequently w<=256 W and ||b'||<=4088 W^(3/2) everywhere. The endpoint values and derivatives vanish, so extending b by zero creates no edge impulse.

For the actuator tau b'+b=u choose tau=1/(200 pi W), corresponding to a 3 dB frequency 100 W. Precompensation starts at zero. The peak command has norm below 23 sqrt(W). With C=integral ||b'||² the integrated cross term in ||b'+wb/2||² equals the endpoint change of w²/4, hence

    C <= integral ||U^(-1)R'||²
      <= 4(10 pi W+2 pi/T)² / [d(1-epsilon)] < 4200000 W².

Here Plancherel bounds each derivative in L² and the product rule bounds the taper. Therefore integral ||u||² = M+tau² C <40. This is an amplitude and slew certificate with a first-order pole, not strict Fourier support. Faster electronics can use the same b with smaller tau. Arbitrary scaling to small W extends storage times.

## SC3 · CONDITIONAL · Converter, temperature and two-axis response

Assume programmable parity-even bilinear controls with a stable phase reference, negligible free evolution in the rotating frame and isolated memory during rotation. Write c_j=a_j+a_j* and d_j=i(a_j*−a_j). They obey i c_j d_j=2 n_j-1. For any orthogonal Majoranas p,q the Hamiltonian i hbar Omega(s) p q /2 gives p'=Omega q and q'=-Omega p in the Heisenberg picture by direct commutation. First rotate c_1 into cos(phi)c_1+sin(phi)d_1 by the required setting phi=0 or pi/2. Next run the two commuting rotations (d_1,c_2) and (d_3,c_4) through pi/2. Reading n_1,n_3 and negating the sign product implements H(phi) on the register. The pullback through the second stage replaces d_1,d_3 by c_2,c_4, and the first stage then rotates c_1. The second stage contains both hopping and pairing terms. It cannot be inferred from passive tunnelling alone.

For each active quarter-turn on [0,D] use Omega=(pi/D) sin²(pi s/D), with D=1/W. Area is pi/2, peak pi W and derivative at most pi² W². Allocate both stages even for the zero setting. These bounds are per generator. The model has no specified electrical realization of independent hopping and pairing drives.

Assume a prepared CD1 two-electron state replacing the four input rails independently of the remaining state. The exterior may be the restriction of a thermal quasifree state at any temperature Theta with occupation 1/(1+exp(h nu/(k_B Theta))) in frequency at zero chemical potential, where h is Planck's constant, or its zero-temperature limit. An ideal register swap with four independently prepared modes would implement replacement and discard initial rail correlations. This is a source assumption, not a consequence of injecting into a thermally occupied band. With fixed exterior state all terms of degree below four in signal fields have zero derivative in either parameter, so only the four-signal term contributes. Temperature can change offsets. It does not affect this coefficient under replacement. The coefficient before read errors is lambda^4 in the selected direction. Uniform extra independent vacuum transmission l_0 before the converter multiplies it by l_0².

With independent identical symmetric bit errors e and fixed phase error beta common to both axes the response matrix has diagonal

    lambda^4 l_0² (1-2e)² cos(beta)

and cancelling off-diagonal sum. For l_0>=0.9995, 0<=e<=0.0005 and |beta|<=0.04 radians the diagonal exceeds 0.99 by cos(beta)>=1-beta²/2. The assumptions imply XC1, including its endpoint variance control. Independent fresh shots, reliable endpoint standards and the same response at calibration and inference remain necessary. This sufficient point leaves almost no loss margin. It does not establish a hardware-realistic advantage.

## Interpretation

For W=1 GHz the schedule has 100 ns of capture, two 1 ns rotation slots and a sufficient 100 GHz 3 dB pole. The peak rate bound is 256 per ns. The converter and pole specifications are mathematical inputs. The useful lifetime, detector fidelity, thermal preparation and control resources have not been jointly validated. Next test which part of the required visibility is intrinsic by analyzing the sufficient parity experiment with calibrated loss and drift rather than adopting 0.99 as an absolute physical threshold.
