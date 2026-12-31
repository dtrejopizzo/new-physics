# CLOSED · Persistent reservoirs with private input substitution

## Record check

[654-1](../phase-654-matrix-loss-tomography/FINAL-MEMO.md) reopens without reservoir renewal. [651](../phase-651-complex-record-recovery/FINAL-MEMO.md) supplies the local companions. [Search limits](bibliography/README.md). Balanced mode weights, moment estimators and allocation chosen during analysis. [Rational checks](checks/bath.py), [receipt](experiments/bath.txt). Priority open.

## PBR1 · PROVED · What an arbitrary auxiliary state can change

Use the original two-block continuum code and FCC2's fixed local odd companions w_i with overlap α>.650. For a longitudinal setting select g_i. For X or Y select (αg_i+z w_i)/√(1+α²), z=1 or i. By CRR2 the projected ideal sign is now exactly r_i times the requested Pauli operator where r_Z=1 and r_X=r_Y=2α²/(1+α²)>.59. The two code orbital weights are equal and the residual fair occupation cancels the scalar. Orthogonality and the six-harmonic bounds persist (the derivative bound for each transverse row may use 6π; LCC2's combined evaluation bounds still hold). In the selected two incident modes the state is diagonal in occupation. Each block has fixed active number and independent number-invariant residual, hence independent local phase invariance after tracing the unused modes. This applies even to entangled logical states. Standards below are diagonal by construction.

Retain MLT1's passive design η=.95 and independent downstream electronics with fixed click probabilities e_i≥.95 on occupied and f_i≤.005 on empty. All auxiliary inputs, including the initial memory, may have an arbitrary joint even state conditional on the past. They may be correlated with future auxiliary systems, non-Gaussian and dependent on the current public setting. They must be independent of the fresh incident state and of the private input choice and signs before interaction. Keep the linear Markov port equations for the current attempt with separate input rails. This permits memory in states and past-dependent controls, not arbitrary instantaneous feedback or a state-dependent scattering law.

First take exact incident rows. The auxiliary rows have Gram (1−η)I and after normalization define two orthogonal bath modes. Write S_i for incident signs, T_i for bath signs and Y_i for reported signs (twice a bit minus one). Conditional on the incident word the two-port probabilities depend only on the diagonal bath word distribution. Indeed each beam splitter conserves total occupation on its own two rails; tracing against diagonal incident words eliminates every bath matrix element changing a local number. Hence conditional on both words the two report laws factor, with means

    q_i S_i + B_i,   q_i=η(e_i−f_i)>.897,
    B_i=e_i+f_i−1+(1−η)(e_i−f_i)T_i,   |B_i|≤.10.

For an incident distribution with moments m_i and m₁₂ the predictable moments are q_i m_i+b_i and

    q₁q₂ m₁₂ + b₁ q₂ m₂ + b₂ q₁ m₁ + E[B₁B₂],

where b_i=E B_i. No factorization of the last term is used.

## PBR2 · PROVED · Perturbation without a thermal replacement

Allow MLT2's integrated damping mismatch ≤.0004 and integrated detuning ≤.001 even during standards, with controls chosen before private substitution. Remove detuning first in the same physical dilation at row cost .001 by flux contraction. The zero-detuning incident map K′ differs from the design K by ≤δ=.0002. Its auxiliary row map L′ satisfies L′L′*=B′=I−K′K′*. Keep the actual auxiliary directions V=(B′)^(−1/2)L′ and compare with the fictitious exact row [K,√.05 V]. It is canonical, and PBR1 applies to the actual state on V, without imposing scalar occupancy. Since ||B′−.05I||≤2δ and both square roots exceed .22I, the additional row cost is ≤√(δ²+(2δ/.44)²). Thus total row cost is below τ=.002. By LCC3, single sign means differ by at most 2τ and product means by at most 4τ (telescope contractions). This comparison is conditional on actual histories; it does not require histories generated under two devices to coincide.

## PBR3 · PROVED · One schedule charges every standard

Use 9000 slots for each of nine ordered Pauli axis pairs and 9500 each for XX and YY coherent reference blocks, totaling 100000. The public block determines the planned data or reference state. After the apparatus and bath for that slot are specified, draw an independent fair label L=+1 for the planned input or −1 for a standard. On a standard privately draw independent fair S₁,S₂ and supply these occupations on the two selected incident modes. Supply no side channel revealing this substitution, including timing or unused modes. Every setting uses the same transfer on either label. Standards are counted within the schedule; their number is random. Coherent references are the known plus-X product of FCC4. Keep its common static logical phase rotation. Let θ denote the Pauli moments of the rotated unknown density.

For a single or product report Y use the average of 2LY. Under PBR1 this cancels b_i or E[B₁B₂] at each slot. For a single it targets u_i=q_i r_i θ_i. Pool each axis over its three partner settings. For a product it targets q₁q₂ r₁r₂ θ₁₂+b₁u₂+b₂u₁. In these formulas use the appropriate reference moments on reference blocks. Predictable offsets may be random functions of earlier records.

Compute the following additional averages. In each unknown block estimate the realized time average of b_i by averaging 2·1_standard Y_i and clipping to [−.1,.1]. Estimate q_i across all slots by averaging 2·1_standard S_i Y_i and clipping to [.897,1]. Clip each pooled single estimate to [−1,1]. The RMS errors are bounded respectively by

    b=√(2/9000)+2τ,   g=√(2/100000)+2τ,   m=√(4/27000)+4τ.

Indeed the conditional second moments are ≤2 for standard-only scores and ≤4 for label differences. Subtract predictable means to obtain orthogonal innovations, then add the perturbation bounds. Clipping contracts pathwise even for the random targets. No independence of the resulting estimates is used.

Subtract the two estimated offset-times-single terms from each product difference. Its RMS error for the scaled product is at most

    d=√(4/9000)+8τ+2(b+.1m),

by telescoping and clipping. Divide singles by estimated q_i times r_i and corrected products by both factors. With q=.897 the resulting RMS bounds are (m+g)/(qr_i) and (d+2g r₁r₂)/(q² r₁r₂), since true Pauli moments have magnitude ≤1. Sum their squares over six singles and nine products and divide by four by Pauli orthogonality. Projection onto density matrices contracts error. This bounds rotated squared Hilbert–Schmidt risk by .133810.

For each port use its two reference label differences with Y-axis orientation reversed as in FCC4. Their target vector length is q_i r_X, so normalization needs no gain estimate. Each component costs RMS ≤√(4/9500)+4τ. The same chord and telescoping inequalities as FCC4 yield squared displacement ≤16(√(4/9500)+4τ)²/(q·.59)² in expectation. Adding the two RMS contributions before squaring gives **worst risk below .338** versus the .5 lower bound for receivers restricted to one incident mode per independent copy. For the lower bound one can take the allowed memoryless subexperiment with state-independent references and use CRR2. No quantum signal is retained ahead of that restriction.

## OPEN

The private substitution and common logical phase have physical costs. Test partial label leakage, reference drift and entanglement between the incident sea and the memory. The certificate is not a claim of hardware feasibility or a witness of a nonclassical bath.
