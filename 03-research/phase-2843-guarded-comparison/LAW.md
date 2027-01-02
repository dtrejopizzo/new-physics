# Matched guard stress and a terminal routing price
## Record check
[Screen](bibliography/), [cubic guarantee](../phase-2842-polynomial-gain/LAW.md), [signal comparator](../phase-2778-paid-visibility/LAW.md), [marginals](../phase-2779-thermal-marginals/LAW.md), [local records](../phase-2780-local-coincidences/LAW.md), [distance](../phase-2826-clock-offsets/LAW.md), [score stability](../phase-2830-loss-readout/LAW.md), [transmission](../phase-2829-terminal-loss/LAW.md), [bank](../phase-2831-loss-planes/LAW.md). Reopen 2842-7. The pulse length is illustrative. The numerical comparison uses a polynomial prior instead of the constant path-information cap.

## GC2843A · CONDITIONAL · Contract
Fix each temperature through .01. Keep PG2842A, one port, 65T connected clock, central aperture T, blank memories, no loss-port access. The challenger pays 43000 targets, 47000 standards and 10000 monitors. Give the comparator all 100000 commands, adaptive classical decisions and arbitrary final collective quantum measurement. Each independent preparation gives one of:

* A two-output passive field contraction K of norm ≤√.8 after independent transmission. Its central rows lie in the thermal contrast span of SG2777. Its exterior Hilbert–Schmidt norm is ≤g=.0000065 on the clock. Vacuum completion and the herald are allowed. No internal bandwidth restriction is imposed on these rows.
* The exact one-draw TM2779A time or energy oracle, including normalized blocked variants.
* The LC2780A two disjoint real-envelope count interface, with its carrier, shape and feedback restrictions.

There is no combined copy of different interfaces on one preparation. The guard allowance extends the signal comparator. The other interfaces retain their own definitions. A full-clock unrestricted signal capture, coherent queries across inputs, general time-resolved current and unbounded numbers of counters are outside this comparison.

## GC2843B · PROVED · Exterior stability
Zero the exterior rows to obtain K₀. Its channel factors through the central signal plane attenuated at .8 intensity, since K₀/√.8 is a contraction there. For any accepted endpoint field covariance C between zero and identity, telescoping the compressed covariance gives

    ||KCK*−K₀CK₀*||₁ ≤ (||K||HS+||K₀||HS)g ≤ 2√1.6 g < h=.00001645.

This uses no independence of the aperture and its exterior. CO2826F bounds two-mode endpoint state trace distance by this covariance trace norm. Apply before mixing. The herald is label independent and the failure branch gives no incident information. By LR2830E the incident information at |y|≤u is at most

    J(u)=I₀/(1−κu²)+2h(2L+L²),   L=1/(1−u).

Here I₀ and κ use PV2778D's outward formulas at .01, monotone upper bounds through that temperature. The [check](checks/control.py) repeats the thermal padding from its sharp determinant and mass bounds. J(0) exceeds .019, covering the .001 and .019 marginal and coincidence caps on the path by TM2779E and LC2780E.

## GC2843C · PROVED · Paid prior
Take v=.8 and z=−.4x with |x|≤R=.35. Every informative command has path derivative of magnitude .4 at fixed classical history and |y|≤.64+.4|x|. PV2778E's conditional score argument adds at most .16J per preparation, since the fresh state is a product conditional on the history and further instruments contract the score norm. This includes quantum storage. Thus 16000J bounds total path information. For radial t=|x|/R use the symmetric MC2841C prior with radial CDF 15(t−2t³/3+t⁵/5)/8. The prior cost is 10/R². Upper sum the increasing J on 100 equal radial cells with exact masses. The reciprocal total bounds worst-case risk below by the integration-by-parts argument in MC2841C.

## GC2843D · NUMERICAL · Separation
The [output](experiments/control.txt) gives comparator risk above .002065215. The cubic guarantee below .001995435 saves more than 3.37 percent relative to the comparator minimax risk under A. This compares a worst-case upper bound to a lower bound and does not estimate the actual improvement in a device.

## GC2843E · PROVED · Local information with nuisance
At x=z=0,v=.8 let D be the target mean minus the ordinary balanced pilot mean. Its expectation is βx identically, so every nuisance direction has zero derivative there, including common calibration changes. Its variance is at most .060504(1/43000+1/47000). Cauchy with the score along any differentiable path of unit x speed gives an information lower bound .03513²/Var D using the variance upper bound in the denominator. Taking the infimum over nuisance slopes preserves this bound. The comparator may follow C's path locally, giving upper bound 16000J(.64) on the same infimum. The certified ratio exceeds 1.16. This is an information statement about the records, not efficiency of the cubic statistic. No local ratio is identified with the finite-risk ratio.

## GC2843F · CONDITIONAL · Terminal construction
LP2831 and TL2829 use an actual independent .8 transmission after passive processing. The desired terminal contraction before this loss is a two-row matrix B on 23601 modes. Append two vacuum columns (I−BB*)^(1/2) to make orthonormal rows. Suppose the port and free drift can be isolated after capture and any specified disjoint pairs can be coupled in parallel with calibrated complex hopping. On the conjugate transpose columns, compress the first vector to one coordinate by parallel binary elimination. For a pair (a,b) use the unitary with diagonal cos θ and off-diagonals exp(iφ)sin θ and −exp(−iφ)sin θ, θ=atan2(|b|,|a|). Choose φ to align the first-row terms, so the second vanishes. Zero components are handled by identity or swap. Output phase is immaterial for counting. The second column is now zero on the isolated coordinate by orthogonality. Repeat on the other coordinates. The two isolated output amplitudes therefore implement the requested rows up to phases.

There are at most 47203 rotations in 30 layers. Each rotation is exp(−iθH) for a unit-norm Hermitian hopping generator H obtained by multiplying the skew generator by i. Use pulse 2θ sin²(πt/τ)/τ for each disjoint block with τ=.07T. Integrals equal θ and both values and derivatives vanish at joins. Direct sums take the maximum norm, giving peak <45/T and slew <2020/T² in angular units. Add 2.1T after capture. This prices the ideal routing given isolation, not the physical switch into isolation.

## GC2843G · OPEN · Platform audit
The static spectrum reaches angular frequency (11.8+2π·11800/36)/T below 2080/T, a sufficient budget below 166 THz in cycles per second at T=2 ps. Capture plus the conditional routing uses 67.1T per trial before reset and readout. Ideal simultaneous links, preservation of coherence, initialization, switching the drift and port, thermal preparation and coupler errors have no measured budget here. The comparison survives giving the rival unpriced internal control but does not validate the hardware or close the macroscopic gate. Next bound implementation error tolerable in the terminal network, including coherent accumulation and port isolation.
