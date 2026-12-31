# CLOSED · Sharp deterministic charge cost across two counted cuts

## Record check

[Design](DESIGN.md), [sources](bibliography/), [check](checks/cut.py), [receipt](experiments/cut.txt). Reopen [1071](../phase-1071-fermionic-gate-teleportation/FINAL-MEMO.md) route 1. Sine envelopes have prior art in [007](../phase-007-finite-reference/FINAL-MEMO.md). Priority OPEN. Numerical packet lengths selected during analysis.

## CCT1072A · PROVED · A charge-only converse

Consider a deterministic channel on two input modes implementing the density sign (−1)^(xy) for occupations x,y. A resource independent of the input supplies two sender banks with joint number law p(j,k). Two resolved counts p,q must equal j+x,k+y before decoding, without coherent bypass or exchange across these cuts. More precisely on basis input x,y the count distribution is exactly this translated law. Allow arbitrary further processing, including classical corrections based on all records. Repeated use after counting cannot erase a classical copy of the totals. The cost refers to all particles contributing to these totals, regardless of source. A bound on non-Gaussian charge alone when extra filled Slater modes participate in the counts is not assumed.

Let f be the nonnegative square root of the law, extended by zero, and S,T the two unit translations. For a uniformly entangled input with four orthogonal reference labels, choose complementary reference occupations so every term has total charge two. Test the ideal output by its pure-state projector. Its actual acceptance F satisfies

    F ≤ ‖(I+S)(I+T) f‖² / 16.

Indeed condition on both counts, retaining a purification of the conditional operation. Projecting the output against the ideal entangled state sums four environment vectors with coefficients of modulus 1/4. Each norm is at most the square root of its conditional branch mass on that basis input. Apply the triangle inequality and sum squared norms over counts. Thus the worst half trace distance including references is at least 1−F. This holds for entangled banks and arbitrary orbital multiplicity.

For support 0≤j≤n and 0≤k≤m the right side has maximum

    cos²(π/(2(n+2))) cos²(π/(2(m+2))).

In each coordinate the Gram matrix divided by four has diagonal 1/2 and adjacent entries 1/4. The sine vectors sin((j+1)lπ/(n+2)), l=1,...,n+1, solve the recurrence with zero exterior endpoints. Their strictly decreasing eigenvalues give a basis. The two-dimensional matrix is the tensor product and the first sine in each coordinate is positive.

Even with only mean sender charge at most H, put L=ceil(2H). At least half the squared norm lies at j≤L. Telescoping from j=−1 and applying Cauchy–Schwarz gives 1/2≤(L+1)(L+2)‖f−Sf‖²/2. Since (I+T)/2 contracts, the error is at least 1/(4(L+1)(L+2)). Thus increasing orbital support alone cannot make this class converge.

## CCT1072B · PROVED · Matching channel including endpoints

In FGT1071A replace the uniform amplitudes by normalized first sines f_j g_k with the same sign (−1)^(jk). Keep all counts. For p=0 only x=0 occurs; output a vacant rail. For p=n+1 only x=1 occurs; output one of the certainly occupied measured rails by ideal individual nondestructive readout. Treat q similarly. This uses perfect recycling, or two extra occupied reserves for destructive counting. At either endpoint the remaining rails are fixed independently of the possible input. The ordered Fourier determinant ratios, known crossing signs and single-mode corrections of 1071 still apply to each interior coordinate. The algebraic identity for the resource sign holds also at endpoints. Hence after discarding the pattern the effective Kraus operator for p,q is the ideal gate times the diagonal amplitudes f_(p−x) g_(q−y). Normalization over Fourier rows follows from exterior unitarity.

The channel is therefore the ideal gate followed by two independent dephasings with coherence factors Σ f_j f_(j+1)=cos(π/(n+2)) and its m analogue. A dephasing with factor c is a random phase flip with probability (1−c)/2. The probability of any flip is one minus the displayed maximum. Convexity upper bounds the worst half trace distance by this probability, matching the entangled test. Packet charge n+m therefore gives quadratic error decay for balanced lengths, versus the inverse-length failure probability of the earlier heralded construction. The error criteria differ: here corrected outputs need not be exact on any particular count.

## CCT1072C · CONDITIONAL · Thermal implementation with shorter packets

Use the same [1061](../phase-1061-joint-classical-phase-record/FINAL-MEMO.md) experiment, hard access cap and [1062](../phase-1062-passive-readout-obstruction/FINAL-MEMO.md) circuit. Set n=m=4000. By the union bound over at most 432 gates and π²<10, the chance of any flip per pair is at most e=2160/(n+2)². Pad unused branches by dummy random errors to obtain an input-independent fault mixture. This mixture representation is used only after discarding teleportation records. The first-grant decision uses no premature access.

Randomly choose the circuit or its entrywise conjugate in the real source basis, negating both reported scores for the conjugate. Complex conjugation of the passive settings is allowed, and the packets are real. This averages each response with its reflected version at (−u,−v). The ideal score means are unchanged because they are odd; second moments and ideal request probabilities are even. The perturbed means now vanish at the origin. Each first-moment operator differs from the ideal by norm at most 6e by the bounded outcomes and the fault mixture. With r²=u²+v² and generator diameter ≤2r, the mean error per pair is at most 12er by integration from zero. The second moment increases by at most 9e. The stop probability decreases by at most e.

For 50000 pairs the summed mean error relative to Jt for either coordinate t is at most Ar+Lr³, A=12·50000e, J=60000, L=200000. The variance is at most J+9·50000e+18·50000r². The receipt uses the radial moments of JCP1061B to integrate these bounds with the original clipped estimator. It charges overflow using the positive margin 0.02−e and transfers both estimates through the same thermal input distance. Its columns give length, charge per pair including the flag, and outward MSE upper bound in trillionths. The shorter two test lengths do not certify both comparisons.

At length 4000 each MSE is below 0.000010172092 rad², below both fresh lower bounds 0.000010494752 and 0.000010263929. The resource is 3456001 ancillary electrons per pair including the flag, a 25-fold decrease in packet charge versus FGT1071C. This remains impractical. Collective gates outside the two counted cuts, calibrated sources, synthesis cost and bandwidth remain unresolved.
