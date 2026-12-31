# CLOSED · Sampling time is a physical resource

## Record check

[930 ENMX1–3](../phase-930-noisy-environment-monitor/) prices a synchronous monitor. [912](../phase-912-pilot-pair-extrapolation/) uses a different clock with a shared detuning. Here slopes can vary by exposure. [Search](bibliography/), [control](checks/slopes.py), [receipt](experiments/slopes.txt). No priority clearance.

## CLMX1 · PROVED · One past sample per tagged pilot

Keep ENMX1 including its ordinary calibration, independent copies and separate pilot channels. At each exposure the bypass samples phase φ(0). A tag samples φ(−h) or φ(−2h), h>0, at a classically selected lag. The two alternatives cannot be queried coherently or both used in this model. Each exposure has its own real phase path fixed before private settings, with |φ'|≤L and |φ''|≤A on [−2h,0] (absolutely continuous derivative). No across-exposure smoothness. Tags are conditional product states as in 930, visibility v. Earlier outcomes can be stored. Assume preset pilot inputs within each call, as in 930, and arbitrary processing after the call, including adaptive choices between calls. Put

    t=Lh,    b=min(t,Ah²),    s=min(1,1/(v√(Pη))),

for P tagged pilots. For t sufficiently small, the worst expected source half trace distance is at least c_M max(s,b,t³), and at most C_(M,c)(1/d+s+b+t³) with the baseline calibration and data budgets of 930. The lower bound permits unlimited ordinary pilots and data copies. Thus at target O(1/d) the extra requirements are precisely s,b,t³=O(1/d). This does not assert the ideal source minimax term is 1/d.

Pure readout latency differs: if the synchronized tag outcome arrives later with the exposure index intact, ENMX2 uses only paired classical products and the same risk holds after waiting. This statement assumes no reporting deadline or degradation in storage.

## CLMX2 · PROVED · Extrapolate before extracting angle

Write x=φ(−h)−φ(0), y=φ(−2h)−φ(0). Then |x|≤t, |y|≤2t and |2x−y|≤min(4t,Ah²) by integrating the derivative difference. Choose lags h,2h privately with probabilities 2/3,1/3. Multiply the complex ENMX2 product score by 3 or −3 respectively. Its conditional mean is vz times

    F=2 exp(ix)−exp(iy).

The real part is ≥1−t² and the imaginary part has magnitude ≤4b+10t³/6 by the sine remainder. Thus even its average over unrelated paths has the same bounds. Each score has modulus ≤12. Normalizing the average therefore gives the desired scalar orientation with expected chord error O(s+b+t³) by the bright-coordinate condition and the ENMX2 variance argument. No amplitude extrapolation error need enter the inverse. Absorb this angle into the source as in 930.

## CLMX3 · PROVED · Three separate lower tests

Constant paths include the ENMX3 lower bound s. For curvature, take one experiment with zero phase, another with φ(u)=δ(1+u/h)(1+u/(2h)), δ=b/2. The derivative bound follows from |3/2+u/h|≤3/2 and the second derivative equals δ/h². Both past samples agree exactly. Rotate T by δ and the source oppositely as in 928. The bypass at zero also rotates by δ, making the pilot channel identical including losses. The vacuum/pair source witness gives risk at least √(p(1−p)) sin δ, with p from 928.

For affine drift let r=t/2>0. Use independent uniform φ(0) and iid slope choices making x equal to r or −2r, with probabilities p_r and 1−p_r, and y=2x. Define m_j=E exp(ijx). Choose p_r so Im(m₂ conjugate(m₁))=0. Such a choice exists by continuity since the endpoints give −sin(2r) and sin r. As r decreases to zero every such choice tends to 2/3 because the equation divided by r is 3p_r−2+O(r²) uniformly. Both moments are near 1, so their arguments agree, say θ.

To see the size, write μ_j=E x^j. The same equation first gives μ₁=O(r³). Now Im(m₂ conjugate(m₁))=μ₁−7μ₃/6+O(r⁵), since both real parts differ from one by O(r²) and imaginary parts are O(r³). Hence θ=μ₃+O(r⁵) and θ/r³ tends to −2. Remainders are uniform by |x|≤2r and Taylor bounds.

Reflect the slope distribution, conjugating m₁,m₂, and rotate T by 2θ with opposite source rotation. Averaging the current uniform phase leaves exactly the transmitted-bypass cross block in ENMX3 multiplied by m_j at lag jh, plus its adjoint and unchanged diagonal blocks. The factor exp(2iθ) restores both conjugated moments. Thus the two one-tag channels coincide for either chosen lag on every input including ancillas. Independent draws extend equality to adaptive transcripts. These priors on admissible paths prove worst-case risk at least √(p(1−p)) |sin(2θ)| of order t³. At t=0 both bias terms vanish. The lower bound does not cover continuous choices of sampling delay.

## CLMX4 · PROVED · Two past samples remove the affine ambiguity

Now allow two independent monitor electrons conditional on each path, one at each lag. In the same P tagged exposures, average the ENMX2 product using the first tag and pilot, with mean vz times the average of exp(ix). Also average the second complex tag score times the conjugate first tag score. Its mean is v² times the average of exp(i(y−x)). The two averages can be dependent. The underlying phasor averages differ by at most 4b and both have real part ≥cos t since |y−x|≤t. Divide their normalized phases, with arbitrary fallback at zero. By triangle inequality and bounded variances the resulting risk is

    O(1/d + b + s + min(1,1/(v²√P))).

For affine paths the systematic term vanishes exactly. The curvature construction survives both samples. This upper bound charges 2P monitor electrons. It does not prove optimal dependence on visibility for two monitors or simulate a common phase physically. Next ask how an occupied fluctuating fermionic environment changes the independent-tag assumption.
