# Imperfect phase commands and an unknown common origin
## Record check
[GS comparison](bibliography/), [joint calibration](../phase-2686-twirled-memory/LAW.md), [flag](../phase-2685-memory-timeout/LAW.md), [aperture](../phase-2684-heralded-pairs/LAW.md). Route 822-1 randomized rail pulses. Reopen TM2686 with systematic phase-command errors, keeping storage and flags unchanged. Priority open.

## RT2687A · CONDITIONAL · Two targets
Keep TM2686 including a common fixed instrument, phase jitter phasor |a|≥g=0.995, tilt ≤0.1 rad, unknown memory multiplier |λ|≤1, |1−λ|≤0.001, incident transmission η≥0.8, q=η², b=0.1, 92000 signals and 8000 standards. Input and inverse decoder phases are kπ/2+α_k and −kπ/2+β_k with each error bounded by u radians. Arbitrary fixed patterns across k, shared between batches. No amplitude error or extra setting dependence. The random command k is uniform and discarded after decoding.

Absolute task: estimate z with |w−1|≤0.01 on the standard. Relative task: allow 0.99≤|w|≤1 with unknown orientation and estimate z times conjugate(w)/|w|. In the second task absorb the common orientation into a, so the standard in the rotated coordinates is |w|. The physical flag instrument acts on the resulting state, and all phase commands commute with the change of input origin. The separate lower bound still holds by restricting to w=1. A stable common origin across batches remains necessary.

## RT2687B · PROVED · Before conditioning
For a commanded input coordinate x before the flag, write acceptance probability divided by its center value as 1+ℓ(x) with real-linear ℓ. HP2684C gives true probability within 0.000121/2 of q. Its slope norm is at most this deviation by antipodes. Classical flag errors multiply the slope by at most one and the recorded center exceeds 0.639. Thus ||ℓ||≤h=0.0001. For the Bloch vector after the fixed tilt but before decoding, multiply its conditional value by 1+ℓ(x). The resulting vector is affine by linearity. Its transverse part is C+A x+B conjugate(x), and its longitudinal component is t₀+T(x).

Let e be TM2686B's 0.0004 plus twice the false-accept fraction bound. At zero the vector norm is ≤e. On opposite unit inputs subtract the two weighted vectors and halve. Their ideal tilted vectors are opposite so their linear contribution survives unchanged. The weighted errors average to at most e because the weights sum to two. The linear map therefore differs from the tilted ideal by at most e in operator norm. Its two planar coefficients each differ from the ideal by ≤e by Fourier extraction. Using TM2686B gives

    |C|, |t₀| ≤ e,  |B| ≤ 1/400+e,  ||T|| ≤ 0.1+e,
    g−e−1/400 ≤ |A| ≤ 1.

The last upper bound follows by averaging the weighted norms over the unit circle to extract A.

## RT2687C · PROVED · Residual harmonics
Put D=A mean_k exp(i(α_k+β_k)). Write F=g−e−1/400. Then F(1−2u²)≤|D|≤1 by the cosine bound. At radius r the pooled denominator differs from one by at most hur, since the nominal input phases sum to zero and |exp(ix)−1|≤|x|. After decoding the constant term leaks by at most eu. The conjugate harmonic contains (−1)^k exp(i(β_k−α_k)), hence leaks by at most 2u(1/400+e)r. Dividing only after averaging gives

    |μ(z)−Dz| ≤ E(r)=[eu+2u(1/400+e)r+hur²]/(1−hur),
    |t| ≤ T*=[e+(0.1+e)u]/(1−hu).

The longitudinal estimate uses the same cancellation of nominal input phases. Individual flag probabilities still obey MT2685B's lower bound. The two pooled success probabilities can differ, so their age distributions need not coincide.

## RT2687D · PROVED · Paid comparison
Use the good records and raw estimator of TM2686C–D. Its proof uses only the two lower bounds on acceptance for the two tail estimates. With deadline d≤8 the two age multipliers differ by ≤s=0.0018, independent of their underlying probabilities. The reference and signal gains relative to D have common floor G=F(1−2u²)−s after including age. For the single and paired variance bounds use T* in place of e and the reference transverse lower bound m=[0.99F(1−2u²)−E(1)] × (1−0.001d). Denote the resulting scaled variance bounds by V_c,V_s, using zero lower transverse magnitude for samples. Require positive G and m.

Conditional on the flag records the reference mean differs from the effective signal gain by at most 0.01+s+E(1). The signal mean differs from this gain times its target by at most E(b). Applying RC2679D's inverse with floor G, centering signal noise and taking the mean-square triangle inequality for the remaining error yields

    q risk ≤ {V_s + [E(b)+b√(V_c+(0.01+s+E(1))²)]²}/G² + 10⁻¹².

Here q≤1 allows deterministic biases inside the scaled bound. The final term covers the two failed batch events. The denominator for the risk ratio is the separate oracle floor L of TM2686D, which permits arbitrary separate adaptive measurements and biased estimates.

## RT2687E · NUMERICAL · Envelope
[Exact scan](checks/control.py), [results](experiments/control.txt). These are sufficient choices selected from the stated grid. At u=0.04 and d=3 the ratio is ≤0.998726. At u=0.06 and d=5 it is ≤0.997232. The latter tolerance with d=4 fails this bound. A failed certificate does not imply loss of the underlying advantage. The same bound applies to the two targets under their respective standard assumptions.

## RT2687F · NO-GO · Absolute origin
If the standard orientation is allowed anywhere in [−φ,φ] with 0≤φ≤π/2 and the common phase is unknown, take z=b exp(±iφ), w=exp(±iφ), a=exp(∓iφ). All commanded inputs after the unknown rotation coincide for both signs, even conditional on every k. No downstream measurement distinguishes them. Their midpoint gives the minimum average squared error b² sin²φ. Thus absolute minimax risk cannot fall below this regardless of trial count. The relative coordinates agree. For φ=0.08 this floor exceeds 0.000063, above the relative upper bound at u=0.04,d=3 even for q=0.64. The comparison concerns distinct estimands.

## RT2687G · NO-GO · Independent origins
If the unknown and reference batches can instead have unrelated phase offsets, choose opposite radius-b signals, compensate with opposite signal phasors, and keep the reference and its phasor fixed. Every available law agrees while the relative targets are opposite. Averaging squared errors forces risk ≥b², attained by reporting zero. Hence even the relative task needs a shared phase relation or additional data.
