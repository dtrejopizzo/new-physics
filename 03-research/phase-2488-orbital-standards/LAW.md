# Cost of a trusted port before detector control
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CP2487F](../phase-2487-correlated-ports/LAW.md) by adding access to the attenuator alone. Unlike the phase 632 drift question, the object here is an unknown diagonal function on countably many orbitals.

## OS2488A · CONDITIONAL · Resources
Keep CP2487A with known radius 0≤r≤r_*<1 and real transmission amplitudes √η_i, 1−r≤η_i≤1. In addition to N signal and M separate visibility pilot trials, grant K uses of the same stationary upstream vacuum attenuator with trusted preparation and output readout immediately after it. Each use has a fresh environment and at most one incident electron. No access to the environment. Allow superpositions, ancillas and coherent interleaving isometries among these K queries, with classical choices and measurement histories retained if desired. Calibration and the original experiment exchange classical data only. Standards never traverse the gate or terminal bank. This is a new instrument assumption.
Write B=min(1,N^(−p)+1/(1+M)+(1+Nj)^(−g)) with the exponents and information floor of [PL2486A](../phase-2486-paid-loss/LAW.md). For fixed 0<s<1/2 the worst-case squared orbit risk has order
    min(1, B + r² (1+Kr)^(−2s)).
Constants can depend on r_*,s and the fixed floors. K counts channel uses, not settings.

## OS2488B · PROVED · Allocation
If Kr is bounded by a fixed constant use unit transmission estimates. Otherwise choose D a power of two comparable to c_s Kr rounded down, with c_s sufficiently small. Group orbital i by h≤i+1<2h for dyadic h through D. Use
    n_h=ceil((D/h)^a / r),   a=(1+2s)/2,
independent single electrons per orbital in group h and measure survival. Cost is at most
    (2D/r) Σ_{l≥0} 2^(−l(1−a)) ≤ K
by the choice of c_s. Clip each frequency to [1−r,1]. The resulting squared errors in expectation are ≤r/n_h≤r²(h/D)^a, since η_i(1−η_i)≤r. Use one for all later transmissions. Zero radius needs no queries.
Assign each coefficient to the group of its larger endpoint. Total squared mass in group h is ≤C_s h^(−2s). Indeed an edge ending at index l has shell slot at least l: star edges have index 2l−1 and the earliest internal edge ending at l≥2 has slot (l−1)(l−2)+2. Thus the ordered tail bounds the group for h≥4 and total norm handles the first groups. All later groups beyond D together cost O(D^(−2s)) mass. The earlier endpoint has at least the same precision. Summing by larger endpoint gives total coefficient-weighted mean squared transmission error
    ≤ C r² [D^(−2s)+D^(−a) Σ_{h≤D dyadic} h^(a−2s)] ≤ C_s r² D^(−2s)
because 2s<a<1.

## OS2488C · PROVED · Inversion
The attenuated source meets the same shell and particle cap. Reconstruct its scaled coefficients √(η_i η_l)x_il by CP2487B–D at expected risk O(B). Divide each output coefficient by √(ηhat_i ηhat_l). This diagonal inverse commutes with global phase and has norm bounded by 1/(1−r_*). The inverse factors have uniformly bounded derivatives on the allowed square. Choosing the phase minimizing the delivered error, squared triangle and B therefore give the asserted upper order, including the bounded Kr regime. Projection onto the unit ball caps the risk. No source count is used as a trusted calibration click.

## OS2488D · PROVED · Many hidden source amplitudes
Let d=ceil(16(1+Kr)). Start with vacuum and the normalized equal star sum w on pairs (0,i), 1≤i≤d, each with population 1/2 in the two-dimensional vacuum and w basis, and real coherence t=(2d)^(−s)/4. The determinant is nonnegative and support through slot 2d ensures the tail. Set η_0=1 and independently choose each of the d transmissions at 1 or 1−r, others one. Before delivery define the unknown source to be the starting state itself attenuated on each partner by transmission (1−r)/η_i. These values lie in [0,1]. This constructs allowed alternative states, with no access to that preparation granted. The original star magnitudes are t/√d or t√(1−r)/√d. Every delivered source is identical since serial independent vacuum losses multiply their transmissions: combining the two vacuum noise modes into one normalized vacuum mode proves the channel identity, including coherences. Phase rotations commute with the losses. All original records and pilots thus add no information about the hidden bits conditional on the choices made.
For a single query the attenuation isometry sends |i⟩ to √η_i |i,vac⟩ + √(1−η_i)|vac,i⟩ and preserves vacuum. Neighboring isometries have overlap operator I−c_r P_i where c_r=1−√(1−r)≤r and P_i projects onto an incident electron in orbital i, tensored with memory identity. In a purified protocol the squared vector distance for that neighbor increases in one query by
    2 c_r Re ⟨ψ_σ,P_i ψ_flip⟩ ≤ c_r (‖P_i ψ_σ‖²+‖P_i ψ_flip‖²).
Here the vectors are the respective pre-query states. Shared interleaving isometries preserve distances. Classical measurements can be stored coherently by appending outcome registers with square-root effect maps and retaining discarded registers, and conditional operations controlled by those registers. More generally a measurement with branch operators uses their isometric stack. The identical delivered sources may be appended in a common purification. Inaccessible environments are never used for control. Pad shorter protocols with vacuum calls. Summing over neighbors and averaging uniform bits gives ≤2Kr after K calls since ΣP_i≤I. Final classical total variation for each neighbor is bounded by the vector distance by reverse triangle on each effect followed by Cauchy. Hence average neighbor variation is ≤√(2Kr/d)≤1/2. This argument charges coherent parallel probes one use per input.

## OS2488E · PROVED · Matching price
Threshold each estimated modulus halfway between the two values. Average bit error is at least 1/4 by equiprobable neighboring tests. Each error costs at least t² c_r²/(4d) in squared modulus and hence at least that much toward squared orbit loss by reverse triangle for every common phase. The total lower bound is t² c_r²/16, of order r²(1+Kr)^(−2s) since c_r≥r/2. For B use the identity upstream channel throughout CP2487E's three lower subfamilies. Its calibration port is then a known, parameter-independent operation simulable internally. Taking the maximum proves A.
For desired risk order B and r²/B diverging, the required K has order at least (r²/B)^(1/(2s))/r and that order suffices. When r²=O(B) the standards can be omitted. For fixed positive r and downstream budgets supporting B of order N^(−p), K of order N^(p/(2s)) suffices and is necessary up to constants. At s=1/4 this is N^(2/5). This is an asymptotic resource law, not a finite device estimate.

## OS2488F · NO-GO · Complete extinction
At r=1 fix transmission zero on orbital zero and one elsewhere. Use the incoherent equal vacuum and first star determinant mixture versus their equal coherent superposition. Both are allowed. Tracing the extinguished mode erases exactly the coherence, so all delivered states and all standard channels coincide. The pairing norms differ by 1/2. Worst risk is at least 1/16 regardless of K. Thus the constant in C cannot be uniform through extinction.

## OS2488G · NUMERICAL · Controls
[Exact checks](checks/control.py) test slot order, dyadic budgets at s=1/4, serial losses and endpoint powers. Coherent lower bounds are analytic. Full priority and experimental access remain open.
