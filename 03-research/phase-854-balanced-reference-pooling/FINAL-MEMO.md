# CLOSED · Two reference preparations by balanced pooling

## Record check

[853](../phase-853-relational-terminal/FINAL-MEMO.md) RST1 gives a joint Casimir readout and RST3 prices independent references. [852](../phase-852-spin-sum-audit/FINAL-MEMO.md) SSA1 allows compression. Here shared reference noise must be calculated on the entire pool. [Search limits](bibliography/), [exact checks](checks/pool.py), [receipt](experiments/pool.txt). Independent priority open.

## BRP1 · PROVED · The cross term and its cancellation

Fix one of the two axis orders of [851](../phase-851-delayed-signal-audit/FINAL-MEMO.md). Use local z for the desired secondary axis and S_i for the carried spin of data batch i. The trusted interaction frame persists through accumulation. Keep the primary K readings but do not use them to choose pooling operations. Rotate each completed data carry around z by zero or π, with transverse sign e_i=±1. This leaves its desired component invariant. For total spin T of the rotated carries and one independent reference R polarized along z, measure total spin of the pair and use D=T·R/J as in RST1.

The expectation identities of RST1 hold for every total-spin sector j even when j>J: the action on reference weight J has components T_z and T_+/sqrt(2J) on two orthogonal reference weights. Thus replacing T_z by D preserves its mean and adds to its variance exactly

    (sum_i E[S_i,− S_i,+] + sum_{i≠k} e_i e_k E[S_i,− S_k,+])/(2J),

where S_i,± are raising/lowering operators about z. This is an unconditional moment identity; the terminal measurement need not reproduce the original distribution. Independent fair signs make every off-diagonal term vanish on averaging for any joint state fixed before these choices. The mean is independent of signs so no further variance enters. Equivalently, for the iid data carries here, with transverse complex mean μ=E[S_i,+], the second sum equals

    ( (sum_i e_i)² − m ) |μ|²

for m batches. Alternating signs deterministically therefore gives a nonpositive correction even for odd pool sizes. Independence holds after averaging the pointer outcomes and sector labels; do not condition this factorization on those labels. The two pools can be formed in the order data batches arrive within each axis. Conditioning on an accepted audit and a fixed assignment leaves these data laws unchanged by DSA3.

In particular there is no directional drift penalty relative to the fresh-reference variance bound at the same J under these assumptions. The operation uses the trusted axis before the unknown frame transformation. It is not a solution for independent unknown rotations before pooling.

## BRP2 · NO-GO · Unbalanced pooling can lose consistency

For m equal-order independent batches with no rotations and μ nonzero the off-diagonal term alone is m(m−1)|μ|²/(2J). Take signals with primary coordinate r=1/2 in this order and secondary coordinate zero, with no phase kicks. The primary component along the control direction is conserved by the shifts and has mean nr/sqrt(2). Thus |μ|²≥n²r²/2. The final two-order average weights this secondary readout by sqrt(2)/(2mncL) in the notation of RST3. Its raw variance contribution is at least

    (1−1/m) r²/(8 J c² L²).

The other pool uses independent copies and a separate reference. For fixed J the floor also survives projection onto the unit disk. Indeed the Casimir eigenvalues lie between −(1+1/J)j and j by the angular momentum endpoints, with j≤mn. Primary estimates are bounded by sqrt(2)(1+b/n). At the stipulated n=8,b=5,J=32,c,L of BRP3 these bounds give raw vector norm below four by the triangle inequality applied to the two order vectors in Euclidean norm. For a target of radius 1/2, an exterior report projects to distance at least 1/2 while its initial distance is below 4.5. The squared loss after projection is always at least 1/81 of its raw value. This counterexample concerns the unbalanced estimator, not all shared-reference strategies.

## BRP3 · PROVED · Finite gap with two spin-32 references

Keep the 960 delayed audits, trusted inverse shift and 11540 data batches of RST3, 5770 in each order. In each order use balanced pooling, J=32, and divide the single D by the pool size before the same secondary normalization. Sum the K records classically. Project to the disk only at the end. Each desired coordinate is primary in one pool and secondary in the other; no within-pool cross covariance of those coordinates enters the trace risk. By BRP1 the RST3 mean and upper variance calculation applies, with

    u = (100000/92320)/(8 J c² L²),    c=10/11,
    L=(1+702352223/708495360)/2.

For radius r and C,B the exact preprojection constant and radius coefficient in the DSA3 check, the risk multiplied by 100000 is at most

    C + 16u + 6ur + (B+28u)r².

Here 16+28r²+6r bounds the one-batch lowering-raising product by RST3. Since B+28u<0, completing the square gives C+16u+9u²/(−B−28u). This first bound exceeds 3.94 and does not certify the target gap. A tighter estimate uses the diagonal second moment omitted in RST3. Conditional on the pointer angle and phase path the secondary components on the n spins are independent and identically oriented only up to site-dependent rotations. Each variance equals

    1/2 + cos²(θ+φ_i)(1/4−v²/2) ≥ 1/2−r²/2,

where v is the secondary input coordinate. The mixed term vanishes by PPN1 and ACG2. Consequently E[S_z²]≥4−4r², by nonnegativity of the squared conditional sum mean. The corrected bound is

    C + 12u + 6ur + (B+32u)r²
    ≤ C + 12u + 9u²/(−B−32u) < 3.923.

These moment bounds apply before projection, so also upper bound the projected risk. The label interface below adds at most 0.004, leaving a constant below 3.927 versus the individual adaptive lower bound above 3.94 from [847](../phase-847-disk-information-ceiling/FINAL-MEMO.md). This is a conditional worst-risk comparison on the certified phase class with ideal coherent accumulation. The audit test and its assumptions are unchanged.

## BRP4 · CONDITIONAL · What is paid instead

Recouple one completed carry of spin at most eight to the accumulated spin at each step, keeping the new total-spin label classically and the irrep coherently. The product contains one copy of each spin from absolute difference to sum by the weight-count argument of RST2. The proof of SSA1 applies because every eventual total-spin observable, including its coupling to a future reference, is a polynomial in the sums with external coefficients. The rotation by π is applied to the incoming batch before it joins the accumulated spin. An abstract logarithm pulse as in SSA1 suffices per rotation or basis change. Timings and noise must include the extra control steps.

The largest pooled spin is 46160, so one register needs at most 92321 coherent levels (17 qubits). Two such registers accommodate interleaving. A coupling update has input dimension at most 92321 times 17. Sector labels, repacking and gate synthesis are trusted. The terminal invariant measurement couples each register to 65 reference levels. With j known there are at most 65 output sectors even if j>J, requiring seven label bits each. Together with five bits per data K and one bit per audit fringe this is at most 58674 bits. The SSA3 interface at 42 binary reads per bit stays below its earlier global discrepancy bound. Conditioning on the audit requires independent data and audit label errors as in SSA3. The rotation at terminal transport must be common to the respective pool and reference.

A spin-half realization of both spin-32 standards would use 128 polarized constituents versus 1477120 in RST4. This trades repeated preparations for prolonged coherent storage and an aligned control axis. It measures each reference only once. No catalytic reuse of a measured reference is established. The variance identity holds at arbitrary pool sizes, but the shot budget and calibration test above are the finite 100000-slot example.

## OPEN

Quantify drift or dephasing in the pooled register and its protected classical feedback. Determine the optimal pooling interval once coherence time and reset work are charged. The source is still a stored disk and no experimental viability or priority conclusion follows.
