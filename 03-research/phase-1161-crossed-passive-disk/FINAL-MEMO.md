# CLOSED · Fixed global counts can recover the disk

## Record check

Reopen [1160-2](../phase-1160-traceless-disk-source/FINAL-MEMO.md). Use the crossed term in [1103](../phase-1103-passive-exchange-bound/FINAL-MEMO.md) directly. The sign-payoff obstruction there uses a different ensemble and objective. [Checks](checks/) and [screen](bibliography/).

## CPD1161A · PROVED · A single passive array

Keep 1160A with D any power of two ≥2, M=D²−1. Let R be the real sign Hadamard matrix of order D obtained by tensoring the order-two rows (1,1),(1,−1), so R*R=DI. Write

    w_rs = Σ_j (U_j)_{rs} |j⟩ /√D,     r≠s.

These are orthonormal by completeness of the full Weyl basis divided by √D in matrix space (the omitted identity has zero off-diagonal entries). Thus on the w_rs component V maps input y to √(D/M) y_s |r⟩ in Bob's bank. Use a global one-body isometry with the following output amplitudes for head input h₀, tail vector z and Bob vector y. Here σ=±1, τ ranges over 1,i,−1,−i and 0<β<1.

    I(i,σ)     h₀/√(2D) + σ √(β/(2D)) Σ_r R_ir y_r
    J(r,s,τ)   ⟨w_rs,z⟩/2 + τ √((1−β)/(4(D−1))) y_s     (r≠s).

Route remaining tail coordinates separately. Sign sums eliminate cross terms, and the two row families take fractions β and 1−β of Bob's norm. Thus empty ports suffice for a unitary extension. No filled auxiliary, branch delay or change of setting is needed.

For one I and one J click, ordered I first, the determinant amplitudes from H and V respectively are

    τ A y_s,     −σ R_ir B y_s,
    A²=(1−β)/(8D(D−1)),   B²=β/(8M).

The negative sign comes from exchanging which output receives Alice. The two paths carry exactly the same input index s. This is why mixing the banks before counting evades the plane argument.

## CPD1161B · PROVED · Continuous risk

With vacuum residuals and p=1/2, put c=D/(D+1), u=1−β, v=βc. The probability per listed pair is

    p² [a A² + b B² − 2t σ R_ir AB Re(conj(τ)x)] / D.

There are 8D²(D−1) such pairs. Report Z=−σ R_ir τ there, zero otherwise. Summing, E|Z|²=P=p²(au+bv), E Z=g x with g=p²t√(uv) since the four phases average τ Re(conj(τ)x) to x/2. Project the sample average divided by g to the disk. Independent runs give worst squared risk ≤P/(Ng²). This is for trusted optics, phase and counts. No unknown terminal response is fitted.

Take β=2/3. At D=256 and N=100000 risk is below 0.00046 including the residual allowance below. Thus feedback is unnecessary for beating the plane lower bound 0.567 on the same source. Comparing two upper bounds alone would not rank optimal receivers.

At D=2 the same design needs only six collected modes and twelve monitored I,J outputs plus one residual tail output. Risk is below 0.00057 including residuals. Here the plane lower bound is weak. The small system demonstrates reconstruction against single-bank access only, not the large-D plane separation. For both sizes the fixed [1108B](../phase-1108-shared-collector-separation/FINAL-MEMO.md) embedding used by 1160 has K=D²+D, TW/(2πℏ)=64K. Residual nonvacuum probability ≤2K 4^(−8K)<10^(−12) for K≥6. Coupling the independent runs and bounding projected loss by four adds at most 4·10⁻⁷. This prices neither preparation nor control bandwidth.

## CPD1161C · PROVED · Local information comparison in vacuum

At x=0 the two real score coordinates on these pairs equal (2g/P)(Re Z, Im Z), so their Fisher matrix is (2g²/P)I. Other outcomes have zero derivative since I,I cannot see the tail and J,J cannot see the head, while remaining tail outputs have no head contribution. Single counts have constant marginals.

In the specified 1160 exchange with failure erased, success probability p²/2 gives a normalized qubit with diagonal a,b and lower entry tx after phase correction. For any terminal POVM write effect diagonals d,e and off-diagonal f. Its contribution to Fisher trace at zero is 4t²|f|²/(ad+be) ≤4t²(bd+ae) by positivity and (ad+be)(bd+ae)−de=ab(d−e)². Sum and multiply by success probability to get trace ≤2p²t², attained by equatorial projectors. Thus the fixed array's trace divided by this optimum is 2uv/(au+bv), strictly above one for D=256. This comparison concerns single-shot terminal measurements, not collective quantum storage or every adaptive scheme. It assumes trusted readout on both sides.

## Next decision · OPEN

Can a redesigned passive network attain the unrestricted local information bound while retaining both quadratures and accepting calibrated errors? Determine the control cost of the tail basis and global bank interference. No priority, hardware or universal advantage claim.
