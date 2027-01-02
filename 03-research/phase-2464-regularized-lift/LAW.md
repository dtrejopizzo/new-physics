# Two batches for arbitrary partner occupation
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [SS2463](../phase-2463-spike-subspace/LAW.md). Replace separate lifts of individual eigenvectors by one weighted column. This removes the band envelope.

## RL2464A · CONDITIONAL · Experiment
Keep the [FD2460](../phase-2460-feedback-depth/LAW.md) fixed informative flag experiment with two electronic batches, clean passive settings, unit efficiency and known visibility bounded below. Use the full continuum star class of CP2419A with 0<s<1/2, ordered squared tail and arbitrary neutral nuisance. In the first D partner coordinates let x denote the conjugated pairing column and R their occupation matrix in the same convention. Only R≥xx* and tr R≤2 are used (vacuum minor and particle cap). Set
    p=max(4s+3/2,2s+2), D=ceil(A N^(1/p)), ε=D^(−2s),
    l=ceil(√D), q=l/D, δ=ε+1/l.
Here A is a sufficiently large fixed constant. In particular D²/N≤C ε²/δ since the two lower bounds on N are constant multiples of D²/ε and D²/(l ε²). We prove minimax squared orbit risk of order ε without any rank restriction.

## RL2464B · PROVED · Compression for arbitrary spectra
Use Haar U and J=U*/√q as in SS2463B. Write R=S+E by keeping the top floor(c l) eigenvalues in S for sufficiently small fixed c>0. Then E≥0, ‖E‖≤C/l by trace. With failure exponentially small in l,
    (i) J has singular values in [1/2,2] on span(x,ran S),
    (ii) ‖J E J*‖≤C'/l,    (iii) tr(J R J*)≤C''.
For (i) the fixed-vector exponential tail in GA2461B covers the 1/16-net of size ≤33^(2(cl+1)) for small enough c, and extension is as in SS2463B. For (ii) at a fixed unit test the quadratic form is (D/l) Σ e_i X_i/Σ X_i with independent unit exponentials and eigenvalues e_i of E. Except with probability exponentially small in D the denominator exceeds D/2. For t=l/(2C), log E exp(t Σ e_i X_i)≤2t Σ e_i≤4t by −log(1−u)≤2u for u≤1/2. The probability the numerator sum exceeds K is ≤exp(−t(K−4)). Take K large enough to union bound over a quarter-net of size ≤9^(2l) and extend by factor two. Finally (i) bounds the trace from S by 4 tr S and (ii) bounds the remaining trace by C'. All events concern the fixed source and need no knowledge of its spectral spaces.

## RL2464C · PROVED · One direction
Let H=JRJ*, z=Jx. By B and SS2463C use independent first-batch scores to fit positive Ĥ and rank-at-most-one yy* with operator errors ≤C ε from H and zz*, respectively, except with exponentially small probability in l. The constants are uniform by (iii). Choose the phase of x for analysis so ‖y−z‖²≤C ε by rank two and RD2417C. Define
    M=Ĥ+δ I,    w=M^(−1)y,    V=w*Mw.
We have δ‖w‖²≤V, H≤C M and yy*≤C M since zz*≤H. Hence V≤C by conjugating the last inequality by M^(−1/2). Also
    |w*z−V|≤C √(ε V/δ).
Choose fixed K large enough that V>K ε/δ implies |w*z|≥V/2. No branch threshold needs to be estimated.

## RL2464D · PROVED · Small V and neutral lifting
If V≤K ε/δ, then
    ‖z−Hw‖ ≤ ‖z−y‖+‖(M−H)w‖ ≤ C(√ε+√(δ V)) ≤ C'√ε.
By B, ‖E J*w‖²≤‖E‖ w*J E J*w≤C V/l≤C ε, and ‖J E J*w‖≤C‖w‖/l≤C√ε. Thus ‖J(x−S J*w)‖≤C√ε and (i) yields
    ‖x−R J*w‖²≤C ε.
For w nonzero use the neutral column of AO2462C in the full band with anchor h=Uw/‖w‖ and multiply by ‖w‖/√q. Its mean is R J*w. Since h*Rh=q w*Hw/‖w‖², expected squared fluctuation is at most
    C D²/N [‖w‖²/l + w*Hw] ≤ C' D² V/N ≤ C'' ε.
For w=0 use the zero vector. Consequently the estimated neutral line misses at most O(ε) mass in expectation in this case.

## RL2464E · PROVED · Large V and exchange
In parallel for w nonzero use the exchange score of GA2461D with the same h, multiplying by ‖w‖/√q. Its mean is x conjugate(w*z) and its squared fluctuation has the same upper bound C D² V/N by partner occupation. Projecting the mean perpendicular to the estimated line, expected missed mass for V>K ε/δ is at most
    C D²/(N V) ≤ C' ε.
The inequality uses the power balance in A. The two cases include the intermediate region by using the same fixed K. All records in this batch depend only on first-batch data and fresh randomness.

## RL2464F · PROVED · Rate and scope
Take the span of both estimated lines, ignoring zero columns. Its missed mass is no larger than that of the successful line. Independent full-band exchange scores drawn concurrently in batch two validate the pairing product on this at-most-two-dimensional space as in SS2463F. Their expected projected Frobenius error is O(√(D/N))≤O(ε), and the rank-one fit gives the same squared orbit order. Unit-ball clipping handles exceptional events. Add the ordered squared tail. A bounded initial range of N uses zero estimation. FD2460F gives the reverse order with d=D, since the hard signs fit this same class. Thus
    risk ≍ N^(−2s/max(4s+3/2,2s+2)).
For 0<s≤1/4 this attains the fully sequential power, and for larger s only the two-batch order is settled. At s=1/8 the two-batch exponent is 1/9 versus the preassigned 1/10. These comparisons now use the same continuum star class. The pair coordinates outside the star, losses, and unknown visibility are outside this theorem.

## RL2464G · NUMERICAL · Controls
[Exact controls](checks/control.py) check the scalar absorptions, transition and regularized inverse on rational matrices. They do not test the continuum theorem.
