# A count obstruction for a single control direction
## Record check
[GS screen](bibliography/), [clock](../phase-2823-command-clock/LAW.md), [dynamics](../phase-2815-drive-table/LAW.md), [source](../phase-2777-source-geometry/LAW.md), [paid experiment](../phase-2778-paid-visibility/LAW.md). Reopen 2823-7. Replace waveform tracking by statistical risk. Post-design choices include the bias path and outward rounding. No claim of priority.

## RC2824A · CONDITIONAL · Class
Use PV2778A, θ in [0,.01], the SG2777B source, efficiency .8, vacuum bank, independent trials, two retained dark slots and a combined guard Hilbert–Schmidt cap 6.5·10⁻⁶ as in 2822. Use the DT2815 zero-diagonal generator with real scalar port in the time basis relative to the Fermi level. Allow the delivered internal column to be any real scalar function times one fixed complex unit vector per shot throughout the clock. Allow arbitrary passive terminal rotation of the retained pair. Commands and orientations can change adaptively with classical history. The bright slot and other fields stay inaccessible. No independent carrier modulation or diagonal detuning.

## RC2824B · PROVED · Reduction
Rotate the dark slots by a constant unitary carrying the direction to the first coordinate. Only that coordinate and the bright slot interact, by a real differential equation. Thus only one retained mode receives a field kernel k, real up to a constant phase. The other is vacuum. Initial vacuum noise adds no occupancy. With r=||k||≤1 by passivity, the background mean before attenuation is exactly r²/2 by the even Fourier intensity and F(ν)+F(−ν)=1. This remains true on nonsymmetric time supports. A complex carrier shift would invalidate that identity.

Conditional on success the reduced state is number diagonal by gauge invariance. Counting its occupation therefore dominates any terminal analysis, even storing copies for a joint measurement: sample that bit and prepare the corresponding known number state. Future feedback can be simulated from the same bits and parameter-independent operations. The herald has no coherence score since the two endpoints have equal success probability. Failure gives no further information.

## RC2824C · NUMERICAL · Contrast
At zero temperature restrict U,W of SG2777B after Fourier transformation to the central unit interval, obtaining columns V. Their Gram matrix G is real by reflection. The slope operator VYV*/2 has trace zero and nonzero eigenvalues ±√det(G)/2 by polar decomposition. [Exact replay](checks/control.py) uses the degree-70 profiles of [2792](../phase-2792-clamped-plane/LAW.md) as in 2808. Integrating the monomials with centered measure dy/2 gives G, with 10⁻¹⁴ padding per entry by the profile L² error below 10⁻¹⁶ and contraction. The slope norm is below .056.

For θ≤.01 the normalized thermal endpoint orbitals differ on the aperture by at most s=12θ²E+2·288θ³E with E≤.01 by SG2777's band-edge estimate. Each rank-one update changes by ≤2s. Taking half the endpoint difference costs ≤2s. On the entire clock each normalized orbital has norm ≤1 by L²≤L for vacancy multiplier L. Replacing k by its central restriction in each squared overlap thus costs ≤2r times the guard cap g by factoring the difference of squares. For the attenuated success probability p of an occupied slot,

    |∂p/∂y| ≤ .8[(.056+2s)r²+2rg] ≤ c r,    c=.8(.056+2s+2g)<.0449.

## RC2824D · PROVED · Information
The rank-one addition is positive and the full conditional covariance is a contraction, also after mixing. Hence .4r²≤p≤.8r². Concavity gives p(1−p)≥.16r² by checking both endpoints. At r=0 the record is constant. Otherwise success Fisher information in y is at most I=c²/.16, also an upper bound per attempted trial. It includes all count outcomes. The positive floor is essential for this bound.

## RC2824E · PROVED · Minimax
Take v=.8 and z=−.4x throughout |x|≤R=.35. This stays inside the nuisance box. Both the target and each standard conditional on the observed history have absolute coherence derivative .4. Adaptive scores have zero conditional mean so their variances add. Give k of n informative attempts even the incident endpoint mixing label on each such attempt. This dominates unrestricted analysis by conditional simulation and gives Fisher information in y at most 1/(1−.78²), since |y|≤.64+.4R. Here k denotes a budget, distinct from the kernel in B. Off-source trials contribute zero.

Use prior cos²(πx/(2R))/R with score variance π²/R² by direct integration. The joint score paired with estimation error has expectation one by integration by parts with vanishing boundary, after clipping estimates. Cauchy therefore bounds worst squared risk below in the sense of a lower bound

    risk ≥ 1 / [π²/R²+.16((n−k)I+k/(1−.78²))].

The label argument uses classical source mixing, with no preparation-side access to the unknown command other than the emitted states.

## RC2824F · NO-GO · Verdict
[Output](experiments/control.txt) gives lower bounds .003822924 for 90000 informative attempts and .003550064 even for 100000, both above .002028031. With 90000 informative attempts, at least 570 must escape this class to reach that target, even granting perfect label access on those exceptions. This is necessary only. The comparison uses the paid nuisance class and all estimators. It does not presume successful tracking.

## RC2824G · CONDITIONAL · Clock implication
At 10 mK and θ≤.01 the aperture is shorter than 48 ps. With a common 20 GS/s clock, zero internal state and command before the aperture, at most one new vector can be loaded within it. If later commands are zero or real multiples of this vector, a common real pole including ringdown keeps the direction fixed. Thus F applies, even with free scalar gating. A preloaded different level or independent mixing on the post-guard evades this argument. Two distinct command levels can produce a complex temporal kernel. OPEN — bound or realize the paid count advantage allowing an independently preloaded direction and one switch.
