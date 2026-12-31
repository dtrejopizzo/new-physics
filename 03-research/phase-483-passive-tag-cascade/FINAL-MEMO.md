# CLOSED · Passive synthesis of calibration densities

## Record check

[482-1](../phase-482-causal-tag-supply/FINAL-MEMO.md) reopens without a classical integrator. [Search](bibliography/). Priority OPEN. The polynomial, size and continuum closure result were selected after design. Passive means number preserving. External proportional couplings, preparation and resets remain resources.

## PTC1 · PROVED · Emission space and exact obstruction

Use k ordered scalar [LSC1](../phase-453-local-scattering/FINAL-MEMO.md) stages on one empty chiral channel in common retarded time. Drive every stage by cβ(t), with constant c>0 and the same hidden real HTC1 coupling β. This assumes physical distribution of the waveform with matched propagation delays. The apparatus neither reads β nor computes an integral. Prepare one electron in a fixed normalized superposition v of stage coordinates. For the emitted column the incoming amplitude is zero. By successive substitution in the flux equations the stage vector z obeys

    dz/dt = −c²β² (I/2+N) z,       output = −cβ 1ᵀz,

where N has ones strictly below the diagonal and zeros elsewhere. The action coordinate x=c²∫₀ᵗ β² is only a proof variable. The emitted amplitude is −cβ f(x) with

    f(x)=exp(−x/2) Σ_{j=0}^{k−1} (−x)^j 1ᵀN^j v / j!.

Every polynomial through degree k−1 occurs before normalization. Indeed column i of row 1ᵀN^j is binomial(k−i,j) by counting increasing paths. Reversing columns makes this a triangular system with diagonal one. Moreover ∫₀^∞ |f|² dx=‖v‖² by differentiating ‖z‖² in x using I+N+Nᵀ=11ᵀ and taking the zero limit of the exponentially damped polynomial state. Extension to infinity computes the initial norm, without extending the physical pulse.

Write b=.0001, H=−log(1−b), X=c²H and F=∫₀ᵗ g². Then x=c² log((1−b+bF)/(1−b)). Exact conditional density g² at any positive release requires |f(x)|² proportional to exp(x/c²) on [0,X] by the Jacobian. The substitution holds even for flat pieces because F is uniform under g². This would make a polynomial equal a strictly growing exponential on an interval, impossible by repeated differentiation. The obstruction extends to any fixed finite constant matrix evolution in x with output row times z and squared output integrable on the positive half-line: real analyticity would extend equality to that entire half-line.

## PTC2 · PROVED · Arbitrarily accurate synthesis in the continuum limit

More generally set s=x/X and prescribe any continuous real amplitude h on [0,1] of unit L² norm there. Choose X=2kρ for fixed 0<ρ<1 and c²=X/H. Extend h continuously by its value at one until s=1/ρ. Choose the polynomial coefficients by PTC1 so the unnormalized f at x=Xs equals

    E[h(J/(kρ)) 1_{J<k}],     J Poisson with mean kρs,

where the expression means a finite sum over j<k. On [0,1] this converges uniformly to h(s). The variance of J/(kρ) is s/(kρ), so Chebyshev bounds deviations beyond any fixed radius, and the omitted tail has probability at most 1/(kρ(1/ρ−1)²). Uniform continuity controls the rest. The total norm squared divided by X is bounded by

    ∫₀^∞ E[|h(J/(kρ))|² 1_{J<k}] ds
      = (1/(kρ)) Σ_{j<k} |h(j/(kρ))|²

by Jensen and the gamma integral (integrate each term by parts). Its limit is 1+(1/ρ−1)|h(1)|². The physical integral divided by X tends to one. Thus by choosing ρ near one and then k large, release can approach one and the normalized conditional density in s approaches h² uniformly. For g² tags the desired h² is (1−b)H exp(Hs)/b by differentiating F. This is an approximation statement with unbounded resources. At total action C=kX the instantaneous loss |1ᵀz|²≤k‖z‖² gives release ≤1−exp(−C), excluding high release at the original weak action.

## PTC3 · PROVED · Explicit finite realization

Take k=1200, X=2160, a=1/c²=H/X. Use the polynomial

    f₀(x)=exp(−x/2) Σ_{j<k} ((1+a)x/2)^j/j!.

For implementation solve 1ᵀN^j v₀=(−(1+a)/2)^j by the triangular system above and prepare v₀/‖v₀‖. This recipe uses only k and b and fixes the signs of the superposition.

On [0,X], f₀=exp(ax/2) times a Poisson lower tail with mean ≤(X+H)/2. Markov applied to exp(.1J) bounds the omitted probability by exp(λ(exp(.1)−1)−.1k)<.002 at that upper mean λ. Use H≤b/(1−b) and sum the exponential remainder from degree three by a geometric majorant. Hence the squared tail factor lies in [m,1], m=.998². Before normalization the emitted density is c²b g²/(1−b) times this factor. Its conditional density lies between m g² and g²/m.

The integral of |f₀|² over [0,X] is at least Xm. Over the whole half-line, f₀ is at most (1+a)^k times the Poisson lower tail of mean x/2. Squaring that tail only decreases it. Integrating termwise gives total squared norm ≤2k exp(2ka). Thus release is at least Xm(1−2ka)/(2k)>.896303 and a .90 direct counter supplies a registered tag with probability above .806673. The [rational check](checks/cascade.py) and [receipt](experiments/cascade.txt) certify the strict bounds. The tag density lies within the [CTS3](../phase-482-causal-tag-supply/FINAL-MEMO.md) sandwich and is invariant under sign changes. Translations shift the whole retarded response without changing release. With fresh preparations, independent .90 losses, BCD timing assumptions and unchanged weak monitoring, the same 20400+79600 attempts give combined failure below .098331 on the translated availability family. All calibration outputs except the time tag or failure flag are discarded.

## OPEN · Physical price

Each proportionality c is below 4650 since H≥b. Each peak coupling is below 192 and slew below 700000 in unit coordinates by HTC1 and the BCD shape bounds. The summed integrated squared coupling is 2592000 per calibration attempt, or 52876800000 for the full calibration allocation. This greatly exceeds the delayed classical gain action below 2.31 per attempt. Each preparation needs a coherent one-electron superposition across 1200 modes and reset of the array. The model grants exact stage matching, empty auxiliary input and synchronized propagation, without loss inside the cascade. It removes nonlinear integration but still requires proportional access to the physical drive. It is not a passive measurement of an arbitrary unknown incident state. How small can the total action be for a prescribed tag-density tolerance and release, allowing unequal stages?
