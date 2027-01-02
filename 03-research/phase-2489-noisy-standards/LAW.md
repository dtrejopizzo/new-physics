# Two calibration paths with an inefficient reference detector
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [OS2488](../phase-2488-orbital-standards/LAW.md) by removing perfect transmission between the attenuator and the reference readout. The detector here is separate from the randomized signal and visibility banks of [CP2487](../phase-2487-correlated-ports/LAW.md).

## NS2489A · CONDITIONAL · Access and result
Keep OS2488A's ordered pairing shell, 0<s<1/2, cap, stationary diagonal signal attenuation η_i in [1−r,1], r≤r_*<1, downstream experiment and known radius. Write B for the downstream minimax order defined there. The reference arm now has independent uniform vacuum loss with unknown stationary survival α in [1−u,1], known 0≤u≤u_*<1. Grant K single-electron uses of the through channel with transmissions αη_i and L uses of a separate bypass with transmission α. Neither environment nor the stage between losses is accessible. The bypass avoids the attenuator, with no additional unknown loss. Allow the same coherent memory and ancillas as OS2488 between channel calls. The two types have fixed use budgets, including padding with vacuum, with no injection into signal trials. Direct final number measurement is available. No false positives or drift.
Define λ=r²/(r+u), set to zero when both vanish. The squared pairing orbit minimax order is
    min(1, B + r² (1+Kλ)^(−2s) + min(r²,u²/(1+Lu))).
Constants may depend on fixed floors and s. At u=0 this recovers OS2488.

## NS2489B · PROVED · Two frequency estimates
Estimate α from L bypass clicks with one known electron per call, using the empirical frequency clipped to [1−u,1] when Lu≥1 and using one otherwise. Mean squared error is bounded by 2u²/(1+Lu), since Bernoulli variance is at most u.
For r=0 no standards are needed. If Kλ is bounded by a fixed constant use unit transmission estimates, charging O(r²). Otherwise choose D dyadic comparable to c_s Kλ rounded down and a=(1+2s)/2. At group h≤i+1<2h, h dyadic through D, take
    n_h=ceil((D/h)^a / λ)
through trials per orbital. The OS2488B geometric sum bounds the total by K for small c_s. Each click frequency estimates αη_i with variance at most (r+u)/n_h≤r²(h/D)^a. Divide by the bypass estimate and clip to [1−r,1]. The positive denominator floor and bounded interval give per-orbital mean squared error at most
    C [r²(h/D)^a + min(r²,u²/(1+Lu))].
This follows by bounding the ratio perturbation by the two absolute errors divided by 1−u_* and separately using the interval diameter. Unmeasured orbitals use one. No conditioning on detected events occurs.

## NS2489C · PROVED · Signal cost
Apply CP2487 to the delivered source without asking it to identify upstream attenuation. Divide each estimated pair by the square root of the product of its two fitted transmissions. By OS2488C the squared risk is O(B) plus a constant times the sum of the two endpoint mean squared errors weighted by the original squared pair amplitudes. The shared bypass term costs at most twice its bound because total mass is at most one. Using the larger endpoint's group, OS2488B bounds the other sum by
    C r² [D^(−2s)+D^(−a) Σ_{h≤D dyadic} h^(a−2s)] ≤ C' r² D^(−2s).
This proves the upper order. Only direct single-orbital injection and counting are needed on the reference paths.

## NS2489D · PROVED · Through-channel obstruction
For scalar survival p write c(p,q)=1−√(pq)−√((1−p)(1−q)), one half the squared Euclidean distance between the two square-root probability vectors. Fix α=1−u and grant its value. For p=α and q=α(1−r) we have
    c(p,q)≤C r²/(r+u).
Indeed the transmitted contribution is O(r²) by the positive floors. For the lost contribution rationalize the root difference and use 1−q=u+(1−u)r≥(1−u_*)(r+u). The zero-radius case is immediate.
Use OS2488D's d independent partner bits with d=ceil(C₀(1+Kλ)), a common central orbital, amplitude t=(2d)^(−s)/4 and compensating input losses. Delivered signal states coincide exactly. The bypass channel is also identical. The overlap operator of the two neighboring through isometries is I−c(p,q)P_i for the flipped incident orbital. The purified squared-distance telescope of OS2488D therefore bounds the sum of neighbor distances squared averaged over bits by 2K c(p,q). Choosing C₀ large keeps average variation below 1/2. The original modulus gap per bit is at least t r/(2√d). Thresholding gives risk at least a constant times r²(1+Kλ)^(−2s), even for coherent calibration protocols.

## NS2489E · PROVED · Bypass obstruction and budget
For ru>0 set α₀=1−u/2 and α₁=α₀+Δ with
    Δ=c₀ min(r,u/√(1+Lu))
for sufficiently small fixed c₀≤1/4. Take constant upstream survival one in world zero and α₀/α₁ in world one. The latter is at least 1−r since α₁≥1/2. The entire through channels coincide. In world one use the equal vacuum and first star pair superposition. In world zero use that source after vacuum attenuation α₀/α₁. Both obey the shell and the delivered states coincide because vacuum attenuation commutes with the phase rotations. Original pairing amplitudes differ by Δ/(2α₁).
Only bypass queries distinguish the worlds. Both loss probabilities are at least u/4, so c(α₀,α₁)≤C Δ²/u by rationalization. The same overlap telescope bounds total squared distance by 2LC Δ²/u≤2C c₀². For small c₀ total variation is at most 1/2, so nearest-target testing forces order at least Δ². If either radius vanishes this term is zero. Identity reference channels on the CP2487 downstream lower families retain the B term. Taking the maximum gives A up to constants.
For a single budget J=K+L the optimized order is
    min(1, B + r²(1+Jλ)^(−2s)).
Indeed K≤J gives the lower bound. Splitting nearly equally loses only a constant. When Jλ≤1 the bypass term is at most r². Otherwise it is ≤C u/J≤C r²/(Jλ), absorbed because 2s<1. This proves order optimality of an equal split without claiming an optimal fraction.

## NS2489F · NO-GO · No bypass
At L=0 the two worlds in E have identical complete records for arbitrary K and squared separation of order min(r²,u²). Thus increasing through traffic alone does not recover absolute amplitude uniformly for fixed positive radii. The failure is caused by the unresolved product of two transmissions. A trusted bypass changes the experiment. For fixed r and u with a positive floor the shared-budget calibration power is J^(−2s), but for u much larger than r the onset scale is of order u/r² instead of 1/r for ideal reference detection.

## NS2489G · NUMERICAL · Controls
[Exact tests](checks/control.py) check serial channel identities, the two-world construction and the split inequality. Independent priority, hardware realization, drift and false counts remain open.
