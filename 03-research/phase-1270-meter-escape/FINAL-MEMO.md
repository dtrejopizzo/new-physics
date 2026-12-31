# CLOSED · A reliability cost for periodic Fourier feedback

## Record check

[Design](DESIGN.md), [screen](bibliography/), [RM1269](../phase-1269-recycled-phase-meter/FINAL-MEMO.md). Keep its slot instrument, even block size m, n=Bm survivors, B=ceil(log⁴ N) and n/N tending to fixed p>0. Allow any common even period 2≤P≤m and at most D consecutive Fourier modes with distinct residues, D≤P. Take real normalized amplitudes, permitted to vary by block and earlier meter outcomes, independently of the angle records. Assume the signed physical charge stays within [−K√n,K√n] for a fixed K on success, with hard exit flagged and independent uniform phase reported on failure. This includes the projected protocol of RM1269 with that failure convention. We bound the probability of triggering the projection. No assumption about accuracy on success is needed.

## ME1270A · PROVED · Drift and usable conditional variance

In the unbounded diagonal experiment let q be the virtual charge just before block b≤floor(B/2), r=B−b+1, X=k−m/2 the fresh centered fair binomial count and U=s−m/2 in the integers [−P/2,P/2). Then the increment W=X−U updates q. Given the history and X, U has the Fourier readout law at center X+q/r. This diagonal experiment follows by integrating the angle pointers as in RM1269B. Set e=sign(q), using +1 at zero, and S=max(√m,P). We show uniformly for D≤√log n and large n

    E[e W | past] ≥ −|q|/r − C D,
    E[W² | past] ≤ C S².

Every output atom has probability ≤D/P by Cauchy-Schwarz. At center X the readout is X plus a circular error symmetric under reflection since the amplitudes are real. Averaging over symmetric X leaves only the unpaired endpoint −P/2 in the signed mean, whose absolute contribution is at most D/2. Shifting a center by a nonnegative integer t translates the output modulo P, increasing its signed value by at most t pointwise. For a negative integer the reverse bound holds. A remaining fractional displacement of magnitude below one changes the readout law in TV by at most 2πD/P. Indeed remove the common phase of the lowest mode and bound the input vector displacement by this amount. The Fourier isometry followed by squared moduli contracts this bound by Cauchy-Schwarz. Thus the mean changes by at most 2πD. This proves the drift bound. The second moment follows from E X²=m/4 and |U|≤P/2.

For each history there exists a real variable Z on that step with mean zero, |Z|≤C S and

    v=E[Z² | past]=E[e W Z | past] ≥ c S²/D²

for an absolute c>0. For P≥√m/4 take Z=−e(U−E[U|past,X]). The cap D/P leaves at least half the mass outside distance P/(8D) of its mean for large n, since at most P/(4D)+1 integers fit inside. This supplies the variance. For P<√m/4 use the event A={√m/2≤|X|≤√m}. Its two signs each have uniformly positive probability by the fair binomial CLT. On A, W has the sign of X and magnitude between 3√m/8 and 9√m/8. Take Z=e 1_A(W−E[W|past,A]). The two separated groups give the lower bound by independent differencing. Both cases ensure the displayed covariance identity exactly.

## ME1270B · PROVED · Escape by a controlled change of law

Put H=S√B≥√n and fix a sufficiently large constant M depending only on K. In each of the first t=floor(B/2) steps multiply the conditional law by

    1 + τ Z,       τ=M S/(√B v).

This defines a tilted law because the conditional mean of Z vanishes and |τZ|≤C M D²/√B=o(1). The conditional increase in signed mean is exactly M H/B. Relative entropy of the tilted history law against the original is at most

    Σ_b E_tilt[τ² v] ≤ C M² D²,

by log(1+x)≤x and multiplication of the conditional densities. The initial label law is unchanged. Under the tilt let ξ_b be eW minus its tilted conditional mean. Each conditional second moment of ξ_b is ≤C S² by the density bound. Since |q+W|≥|q|+eW,

    |q_b| ≥ (1−1/r)|q_{b−1}| + M H/B − C D + ξ_b.

Iterate through t. Products of the deterministic remaining factors are between 1/2 and one, since they telescope. The starting term is nonnegative. For large n the deterministic gain is at least MH/6 because BD=o(H). The weighted martingale sum has variance ≤C H² by orthogonality. Choose M so that by Chebyshev the probability of |q_t|>(K+2)H is at least 3/4. This proof allows either sign of the accumulated charge and arbitrary wrap frequency.

The physical charge after block t+1 is q_t+X_{t+1} by the delayed schedule, with that step left untilted. Since |X_{t+1}|>H has probability ≤1/(4B), the virtual trajectory exits the physical interval with tilted probability at least 1/2. For this event E, grouping the likelihood ratio over E and its complement by convexity gives

    C M² D² ≥ P_tilt(E) log(1/P_original(E)) − log 2.

Hence the original escape probability is at least exp(−C_K D²) for some finite constant independent of n and P. This remains valid when counting all slot exits rather than just the tested boundary.

## ME1270C · PROVED · Dimension lower bound for hard exits

The actual first rejection probability equals the virtual first exit probability when testing the same interval. Indeed the successful projections are diagonal in charge, and summing the angle records kills all unequal incoming bit strings. Equal final charges then force equal initial reference labels. The surviving diagonal paths have precisely their original probabilities with the interval indicators inserted. The argument also applies to a smaller allowed interval by inclusion. It requires that no angle-dependent feedback alter the virtual law. Shortage of survivors is independent and negligible in the flagged model.

A uniform random report costs two in expected squared chord loss for every phase. Therefore order-1/n risk in this architecture requires D=Ω(√log n): for D≤√log n take logarithms of the escape bound, and for larger D the claim is immediate. Bounded D gives a strictly positive asymptotic risk floor, potentially tiny. Together with RM1269C this brackets the necessary growth and an achievable growth within this family. The exact exponent remains open.

## Scope and next test

This argument prices an architecture that aborts at the boundary. The escape probability bound by itself does not quantify the loss of a receiver that continues coherently, uses an informed fallback or changes the instrument before the boundary. It gives no universal dimension converse. Test whether the loss from boundary intervention can instead be witnessed by the adjacent Gram deficit of [DG1266](../phase-1266-dynamic-gram-rigidity/FINAL-MEMO.md). See the [finite checks](checks/escape.py) for elementary identities only. Priority pending.

## ME1270D · PROVED · Early exact charge disclosure obstructs leading efficiency

Post-design extension prompted by the fallback limitation. Consider any invariant acquisition with an irreversible prefix record. Suppose that with probability bounded away from zero it discloses, at a stopping time i≤αn for fixed α<1, the exact unspent total l+k_i (initial reference label plus incoming prefix weight). Use the auxiliary experiment of [PT1261](../phase-1261-prefix-translation/FINAL-MEMO.md), with uniform reference basis label l and fair binomial full symmetric weight J. Disclosure means the corresponding branch annihilates all other prefix total sectors, with the disclosed total a function of the record. No such sequence can attain o(1/n) uniform excess, even with unrestricted later decoding.

Indeed record A, the event of early disclosure, and on A record τ=i/n and Z=(l+k_i−i/2)/√n, setting both to zero otherwise. These are available by the deterministic cut floor(αn). Write Q=l/√n and T=Q+(J−n/2)/√n. On A, conditional on Q and this record, T has law Z plus an independent centered fair binomial of length n−i divided by √n. To see this for each stopping branch, expand the symmetric input at that cut. Orthogonal suffix weights remove cross terms, and the fair prior on J converts the squared Schmidt coefficients to the product of fair prefix and suffix binomial masses. The branch selects exactly one prefix weight at each l. Summing branches with equal record preserves the suffix law, since the decision to stop uses no future inputs.

The recorded variables are tight since T is tight and the conditional residual has bounded second moment. Take a subsequential limit retaining positive A probability. On A the conditional law of T given Q and the record is normal with mean Z and variance (1−τ)/4, independent of Q. This follows by testing joint characteristic functions using cos(u/(2√n))^(n−i), uniformly convergent to exp(−(1−τ)u²/8) for fixed u. In particular Var(T | record)≥(1−α)/4 there.

By the first conditional independence step in PT1261A, leading saturation requires Q independent of the record given T. Thus

    E[Q | T, record] = g(T),
    g(t)=∫₀ᴰ q exp(−2(t−q)²)dq / ∫₀ᴰ exp(−2(t−q)²)dq,

where d/√n→D>0 (here D denotes the limiting reference span, separate from the meter mode count). Differentiation gives g'(t)=4 Var(Q | T=t)>0. Yet on A conditional independence in the opposite direction forces g(T)=E[Q | record], impossible for the nondegenerate conditional Gaussian. This proves the obstruction.

In ME1270B the tested boundary occurs before 3n/4 eventually. At first hard slot exit from a fixed integer interval, the old charge was inside and the increment is at most one in magnitude. The exiting side and cumulative emissions therefore determine the unspent total, after removing any known offset. A projection with the two sides separately recorded satisfies the hypothesis. Even a single binary rejection test suffices here when y is predetermined, since y=0 permits only upper exit and y=1 only lower exit. The diagonal escape proof holds for the uniform auxiliary label too: the symmetric binomial mixture has the same diagonal bit probabilities, and slot integration removes cross terms. Hence bounded consecutive meter dimension obstructs the ideal leading coefficient even with an informed fallback after this hard test. This last conclusion is qualitative and does not transfer the logarithmic rate to informed fallback. It leaves soft coherent interventions open.
