# CLOSED · Saving a partner without losing the nominal tangent

## Record check

[Design](DESIGN.md), [search](bibliography/), [certificate](checks/pair.py), [receipt](experiments/pair.txt). Reopen [1052](../phase-1052-mixed-bank-frontier/FINAL-MEMO.md) route 2. The single-plane charge attenuation of 1051 loses information to first order in discarded mass. Here the test uses the first partner and the exchange symmetry of opposite labels. Priority OPEN.

## APC1053A · CONDITIONAL · Matched resources

Use exactly MBF1052B with h=0.005, 50000 opposite-label pairs, k=93600 and known midpoint. Grant ideal storage and coherent number-conserving instruments. Rank counts individual orthogonal partner directions. First open the symmetric partner of each pair. A binary projective test on the five accessible modes determines whether to request its antisymmetric partner. If more than 43600 requests occur, report zero without exceeding the cap. Otherwise implement the readout below. No charge information beyond the binary flag is resolved in that test.

## APC1053B · PROVED · Lossless nominal score before capping

Work in the projected product reference. At zero, for each label the occupied orbitals before loss are s and a of RCF1051B. Change label coordinates to symmetric and antisymmetric, denoted by subscripts S and D. The four occupied orbitals are s_S, s_D, a_S, a_D with a_i=(u_i+j′_i)/√2 after fixed rephasing. Each survives with probability d=4/5 independently. The path unitary is exp(itH), where H exchanges m_S and m_D in second quantization (the original difference of memory numbers). Its Fock norm is one. All matrices defining the modes and H can be taken real.

In the four-charge sector the normalized input is the wedge ψ of the four occupied orbitals with weight d⁴. Let v be the wedge replacing a_D by u_D. Project the five available modes onto exactly this four-charge vector, leaving j′_D untouched. On the total support (charge at most four), the skip projector B is just |v⟩⟨v| in charge four and zero below. In particular the test requires no hidden occupation query. Its nominal probability is d⁴/2. Both v and ψ have exactly two antisymmetric particles. H changes that count by one, so BHψ=0 and ⟨ψ,Hψ⟩=0. This cancellation is why this test differs from measuring the charge of a single plane.

Give skipped cells score zero. On continuation request j′_D. Below charge four use the original pair symmetric score at zero (sum of signed single scores). On charge four the unnormalized continuing vector is w=(I−B)ψ with derivative z=iHψ orthogonal to w. Use the self-adjoint score

    L₄ = 2 (|z⟩⟨w| + |w⟩⟨z|) / ‖w‖².

It solves the symmetric derivative equation for the unnormalized continuing state. Its weighted second moment equals 4d⁴‖z‖², exactly the original four-charge contribution. Here ‖z‖²=2·(3/4)(1/4)=3/8 by the independent original Slaters and ‖w‖²=1/2. Thus ‖L₄‖=√3. Lower sectors have score norm at most two by the single-triple construction of 1051. The lifted score observable L, zero on skips and on unused sectors, has norm at most two, is imaginary in the real basis and is measurable by the stated tree. Its nominal mean vanishes and its mean derivative and second moment equal the full J_pair=6/5. This recovers all nominal information in the unbounded-request protocol. No equality is asserted for hard caps or for nonzero phases.

## APC1053C · PROVED · Finite thermal risk reversal

The skip probability is even in t and its second derivative is bounded by four by the commutator norm. Throughout |t|≤0.1 it exceeds or equals 0.2048−0.02. The independent skip fraction need only reach 0.128. Its lower-tail probability is bounded by exp(−2·50000·0.0568²)<10^−120. Indeed the log moment generating function of a centered Bernoulli has second derivative at most 1/4 (tilted variance), so summing and optimizing the exponential bound gives this exponent. Charge overflow by comparing with the uncapped readout on the same flags.

For the uncapped sum A use the fixed zero-phase score measurement. Each mean is odd by conjugation and each second moment even. The third derivative of the mean has magnitude at most 16 and second derivative of the second moment at most 16 by ‖H‖≤1 and ‖L‖≤2. Thus the upper calculation of MBF1052B applies with n=50000, J=6n/5, L coefficient 16n/6 and V=8n. Explicitly with v₀=h², b=1/(J+1/v₀), clip bA to the prior interval. Conditional independence gives Var_t A≤J+Vt² and |E_t A−Jt|≤(16n/6)|t|³. Integrating the squared error as in MBF1052B and adding 1600v₀ times the overflow probability bounds the capped risk. Transfer the entire tree and fresh lower bound separately by RCF1051D with cost 1600v₀·10^−30 each. No thermal independence is assumed.

In rad² the actual stored risk is below 0.000010009001 and every mixed fresh tree has risk above 0.000010110931 by the integrated score lower bound with fresh information 412320/7. Hence the gap exceeds 10^−7 rad². This proves a strict comparison to the whole fresh class without proving stored optimality. The gap is modest and storage duration, coherent projection and midpoint calibration are not priced.

## APC1053D · PROVED · Asymptotic projected consequence

For any fixed rank fraction above 1−d⁴/4=0.8976, the projected nominal information per slot tends to 3/5 under this schedule with a hard cap rounded down. Indeed the skip margin is eventually bounded below by a positive constant, so overflow decays exponentially. Resolve flags and scores on nonoverflow and give overflow value zero. At zero every uncapped joint outcome has derivative equal to probability times the sum of its local score eigenvalues by the symmetric equation. The removed contribution is at most (2n)² times overflow probability. Full access bounds the result above. Thus the optimum has the same limit. This is a sufficient fraction, not a necessity theorem. It concerns the projected product sequence, since the fixed thermal approximation is not uniform in unbounded stream length. Next determine whether a lower fraction can retain the complete tangent or whether the skip event is optimal under one missing direction.
