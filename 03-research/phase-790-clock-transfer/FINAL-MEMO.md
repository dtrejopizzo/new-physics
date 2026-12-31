# CLOSED · Fixed-duration flags control the entire driven experiment

## Record check

[789](../phase-789-finite-control-synthesis/FINAL-MEMO.md) FCS3 knows the clock. [786](../phase-786-mask-information/FINAL-MEMO.md) MSI4 separates widely spaced survival parameters. [717](../phase-717-blank-clock-calibration/FINAL-MEMO.md) treats a different blank experiment. Here compare every pair of survival parameters, including nearby ones. [Search limits](bibliography/README.md), [check](checks/clock.py), [receipt](experiments/clock.txt). The rescaled flag polynomial and sample-dependent mesh were developed during analysis. No priority or implementation claim.

## CKT1 · PROVED · Uniform comparison

Use four independent exponential slot lifetimes at common fixed exposure T. Write u=exp(−γT). Pair dynamics preserve slot occupancies as in LDC1. Programs are fixed when comparing parameters, so conditional on the removal times the state transformation is independent of u. All-empty true output leaves no quantum memory. Any true-rail reset is fixed and known, including zero. A stationary independent draw F with arbitrary law μ on subsets fills vacant slots with independent maximally mixed bits. Let P_u μ denote the reported-set distribution on occupied inputs. Assume at least one designated slot is unmasked with probability ≥κ>0. A lower bound on the probability of a wholly clean mask is unnecessary.

Write H for the Euclidean distance between probability square roots. For the same arbitrary input and program, the two downstream outputs at u,v have purifications at distance at most

    C_κ H(P_u μ,P_v μ).

The constant is independent of survival, field, control speed, number of program choices and output rank. The coupling can depend on the input. The converse comparison for this output follows by measuring its flags. This is a state distance result, not a channel norm bound with an entangled bypass.

## CKT2 · PROVED · Clock histories

Let 0<v≤u<1, Δ=u−v and H₀=H(P_u μ,P_v μ). A designated-slot marginal gives κΔ≤H₀ by total variation. With parameter t, a fixed survivor set A of size k has weight w=t^k(1−t)^(4−k). Given A each dead slot has normalized lifetime x in [0,1] with density

    f_t(x)=l exp(−l x)/(1−t),    l=−log t.

Its log derivative is (x−E x)/t by normalization. Thus its square-root derivative has L² norm ≤1/(2t). Conditional on histories the outputs may be purified with the same vectors for both parameters and orthogonal history flags. The derivative norm of such an unnormalized purification is at most

    √w [ k/(2t)+(4−k)/(2(1−t))+(4−k)/(2t) ].

This follows by differentiating the scalar weight and product densities. Integrating this bound on compact subintervals gives a distance estimate. One may discard unobserved flags after constructing the coupling.

If v≥1/4 the bound is at most C/√(1−t) for every set, including k=4 where the singular weight derivative is absent. Its integral is controlled by H₀ since reported absence of the designated slot has probability Pr(slot unmasked)(1−t). If v<1/4 and u>1/2 use Δ>1/4 and bounded distance. It remains to consider u≤1/2. There the bound is ≤C t^(k/2−1). All sets with k≥2 together cost at most CΔ. A singleton considered separately costs order √u−√v, which can exceed the flag distance. Revealing that hidden label everywhere would lose the desired guarantee.

## CKT3 · PROVED · Hiding the singleton label where necessary

Fix a reported pattern J. Its probability p(t) is

    sum_{k=0}^4 a_k t^k (1−t)^(4−k),
    a_k=sum_{|A|=k} Pr(F∪A=J).

Write a=a₀, b=a₁. All coefficients are nonnegative and at most the corresponding binomial coefficients. In this block combine vacuum and singletons, keeping larger counts in separate purifying flags. Denote the combined subnormalized density by M(t). The vacuum contribution is a(1−t)^4 times the identity divided by 2^|J|. For each singleton its state derivative in trace norm is bounded by twice the product of the purification norm and derivative norm, by differentiating the rank-one outer product and tracing. Including the mask weights and summing gives

    ||M(u)−M(v)||₁ ≤ C(a+b)Δ.

When a≥bu and a>0, both M have minimum eigenvalue ≥a/256. The square-root matrix argument of SVF2 bounds their purification distance by C(a+b)Δ/√a. When a<bu keep vacuum and singleton labels separate. The vacuum weight costs C√a Δ and the singleton flags together cost C√b(√u−√v) by CKT2. Both cases give the common bound

    C Δ [1 + b/√(a+bu)],

using zero for the fraction at a=b=0. This uses the full-rank false output only on the vacuum branch.

To control the second term, if a+bu<u² then b≤u and b/√(a+bu)≤√(b/u)≤1. Otherwise put g(t)=p(t)/(1−t)^4. This polynomial in t/(1−t) with nonnegative coefficients satisfies g(u)−g(v)≥bΔ. Also p(t)≤a+bu+11u²≤12(a+bu) throughout the interval. Factoring the difference of squares yields

    bΔ ≤ C√(a+bu) |√g(u)−√g(v)|
        ≤ C'√(a+bu) (H₀+Δ).

The last step uses the bounded derivative of (1−t)^(−2) on [0,1/2]. Thus the block costs C_κ H₀. Combining all sixteen blocks and the larger survivor counts proves CKT1. The endpoint u=1 follows by continuity of the no-removal branch, and t=0 can be defined by its all-empty output. The finite checks test polynomial inequalities, not the quantum coupling.

## CKT4 · PROVED · Paid selection without a library factor

Let μ also be unknown. Spend floor(N/5) attempts each on vacuum and idle occupied pilots at the same exposure, observing the mask histogram μ̂ and report histogram p̂. Fit v minimizing H(P_v μ̂,p̂) on [0,1] (an approximate minimizer within 1/√N suffices). Contractivity of the union kernel and the triangle inequality give

    H(P_u μ,P_v μ) ≤ 2H(μ̂,μ)+2H(p̂,P_u μ)+1/√N.

First change the clock with the true mask law using CKT1, then change the mask at fixed fitted clock by common conditional purifications as in FCS3. The purification distance obeys the triangle inequality after minimizing over ancillary unitaries: purifications of an intermediate finite density can be aligned by the Schmidt decomposition. FCS1 now bounds the error in every modeled root score by one common random upper bound Z with E Z²≤C_κ/N, by the histogram second moment bound in MSI4. This requires no simultaneous concentration over a control mesh.

Take the FCS2 mesh with n=max(2,ceil(2C√N)), where C is the deterministic drive constant there. The best root score differs from √B by ≤1/√N. Choose a program within 1/√N of the maximum predicted root score. Its true root score is at least √B−2Z−2/√N. For NB≥64 this exceeds or equals √B/2 except with probability O_κ(1/(NB)). For smaller budgets the bounded diameter suffices up to constants. Use the remaining attempts with [788](../phase-788-adaptive-harmonic-readout/FINAL-MEMO.md) AHR3 on that single program. With HIN2 shift access and independent pilots, the full continuum order

    min(1, (NB)^(−2β/(2β+1)) + 1/(NB h²))

therefore holds with unknown clock and unknown masks, including singular output states. B is the true continuous program optimum. The lower bound is the known-parameter HIN2 converse. Constants do not depend on a positive survival floor or the size of the upstream library. Computational cost remains potentially prohibitive. As in FCS3 this is an existence theorem requiring evaluation of a specified forward model, not an executed optimization over that mesh.

## CKT5 · NO-GO · A missing flag contrast

If every vacant slot is filled on every attempt, vacuum and idle flag histograms are identical for every rate. At zero reset a prepared zero rail has probability (1−u)/2 to read one with no control. Thus flag distance zero cannot dominate output distance. This disproves unrestricted flag-only transfer, not the usefulness of polarized calibration shots.

Next address unknown rail resets. The flags themselves contain no reset parameter. Determine whether controlled reference inputs can price its contribution uniformly near zero without direct access to the environment.
