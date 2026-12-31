# CLOSED · Three simultaneous causal capture rows
## Record check
[Search](bibliography/). DERIVED. Reopen [1429](../phase-1429-gibbs-pilots/) with bounded capture in the ideal one-input passive Markov model of [085](../phase-085-capture-action/FINAL-MEMO.md). Preserve the original spectral support of the sources. The control has bounded slew, not compact frequency support.

## CL1430A · PROVED · Exact loading and action
Scale time to u in [0,1]. Let R be the column of conjugate [1427](../phase-1427-band-clock/FINAL-MEMO.md) port functions in these units times √(1−ε), with ε=10^−10. Use three initially empty register modes per triple, no internal Hamiltonian. Solve backwards W'=RR*W^(−*)/2, W(1)=I, b=W^(−1)R. As in [200](../phase-200-occupied-line-loader/FINAL-MEMO.md),

    A=WW*=εI+∫₀ᵘ RR*,    W'=Wbb*/2.

This follows by differentiation and orthogonality. It bounds W and its inverse, ensuring continuation of the locally unique solution. Terminal rows are R and W(0) is √ε times a unitary. Thus this is exactly local vacuum loss with probability ε per occupied mode, even on a correlated input. The schedule is computed offline and uses no future observations. Differentiating log det A gives ||b||². Action per triple is 3 log(1/ε), also necessary for these exact rows in the three-register model by the determinant identity with arbitrary Hermitian internal Hamiltonian.

## CL1430B · PROVED · Peak and slew
For a vector x, ||W^(−1)x|| is the supremum of |z*x| over z*Az≤1. Hence for any such z the scalar f=z*R has past squared integral ≤1 and ||z||≤ε^(−1/2). The following bounds cover both the design and a post-design residual 10^−14. For u≤0.1 use the latter norm bound 10^7. The normalization constant is <3 since the integral of sin^32(πu) is binomial(32,16)/2^32 by exponential expansion. Thus

    |f| ≤ 6·10^7 (π/10)^16,
    |f'| ≤ 6·10^7 [16π(π/10)^15 + 198π(π/10)^16].

For u≥0.1 put h=1/512 and write f=a p where a=sin^16(πu). For 0≤y≤3h, concavity of sine gives a(u)≤3a(u−y) since (1−30h)^−16<3. The three exponential frequencies of p imply for every step t that p(u) is a combination of p(u−jt), j=1,2,3 with coefficient moduli ≤3,3,1. Indeed the recurrence polynomial has roots exp(2πi k t), k=65,82,99. Average absolute values over 0≤t≤h and use Cauchy on the past integral. This gives

    |f(u)| ≤ 3(3+3/√2+1/√3)/√h < 18/√h <420.

Demodulate p by 82 cycles to q. Write q_j=q(u−jt), ω=34π, c=cos(ωt). Expansion in 0,±ω gives

    q'(u)=ω[2(1+c)(q₀−q₁)−(q₀−q₂)]/[2 sin(ωt)].

On h/2≤t≤h the prefactor is ≤2/h by sin x≥x/2. Averaging a(u)|q_j| for j=1,2 over this range costs ≤3√(2/h)=96 each. Thus a|q'|≤(2/h)(5·420+5·96). On [0.1,0.9] the logarithmic derivative of a has magnitude ≤160 by cot x≤1/x on the positive half. Above 0.9 bound |f'| directly by the reflected startup estimate. Consequently ||W^(−1)R'|| is bounded by the larger of the startup derivative estimate and

    (164π+160)420 + (2/h)(5·420+5·96).

Since b'=W^(−1)R'−b||b||²/2, physical peak and slew are bounded by 420/√T and 41000000/T^(3/2). Both b and its derivative vanish at the ends. These are conservative sufficient caps.

## CL1430C · CONDITIONAL · Risk after loading
Assume fresh vacuum memories, exact controls and unchanged subsequent clock operations and timing. For M=300000 loaded modes the no-loss Kraus operator is K=(1−ε)^(N/2) for number N, by expanding the independent vacuum beam splitters. Then ||I−K||≤Mε/2 and total jump probability ≤Mε. The half trace norm change is at most 3Mε/2 by expanding ρ−KρK and adding the positive jump part. This holds with flags and ancillas. Clipping costs at most 0.04 times this distance in risk. A slot-separable control after loading pulls back to one before loading, so its floor remains >0.000160365.

[Arithmetic](experiments/local.txt). At ε=10^−10 action <70 gives risk <0.000157233. At ε=10^−14 action <98 gives risk <0.00015543318, retaining over 3 percent relative reduction. Both action bounds use log 10<7/3 via a finite exponential sum. These are sufficient points, not an efficiency threshold. The global distance penalty counts every lost particle as a possible train failure. Next propagate register loss directly into the clock and pilot score laws to test substantially larger loss. Reset cost, source synthesis and microscopic hardware remain open. All gates OPEN.
