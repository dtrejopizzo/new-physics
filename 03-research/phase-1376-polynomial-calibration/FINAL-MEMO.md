# CLOSED · Fixed polynomial probes remove the schedule logarithm

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Keep [CT1375](../phase-1375-calibration-transversality/FINAL-MEMO.md), including zero mean commutator, constant signal means and uniform separation κ>0. Write θ for the identifiable nuisance coordinates on a compact convex region with relative interior in those coordinates. Both bounded signal generators X,Y are known. The null is unknown. Keep all data on and ideal within-batch control. Extensive nuisance information means a lower bound proportional to total launches in every unit nuisance direction.

## PC1376A · PROVED · Reduction to a polynomial extension problem

Let λ_i be the fixed affine derivatives of the one-copy state. Take the finite-dimensional real space of functionals spanned by them and by all D_X,D_Y of CT1375. Expectations of a finite list of bounded self-adjoints give linear coordinates separating this space by evaluation duality. Use linear combinations and offsets so the state expectation vector is (θ,0) in tangent and normal coordinates (x,z). In these coordinates each orbit column is (a_j(θ),b_j(θ)), affine in θ. Here j indexes the two generators. By separation the rank of the normal columns equals the full orbit rank. Moreover for every combination (a,b) of the columns,

‖a‖ ≤ C ‖b‖.

Indeed subtract the nuisance functional with coordinates (a,0) from that combination and use κ and norm equivalence.

For a polynomial G(x,z)=g(x)+h(x)·z require

∇g(θ)·a_j(θ)+h(θ)·b_j(θ)=0   for both j.

Every degree-k such polynomial is the expectation of a fixed bounded self-adjoint probe on k copies. Expand into real monomials, put factors on distinct sites, pad with identities and sum. Differentiating the common rotated product state gives exactly the displayed expression as mean commutator against the summed generator. This uses independent inputs, not simultaneous measurement of noncommuting factors on one copy.

It suffices to obtain finitely many g whose combined map is bi-Lipschitz with uniformly injective derivative. We show k≤5 suffices if orbit rank is constant or if the nuisance has dimension one.

## PC1376B · PROVED · Constant rank p

If p=0 use the original coordinates. Otherwise choose p columns and p normal rows. Let A be their full tangent matrix and B their selected square normal matrix, q=det B. Use all such choices with nonzero minors somewhere. For each take outputs

g=q² and g_i=x_i q².

Their gradients equal q times polynomial vectors w of degree ≤p. Set h on the selected rows to −adj(Bᵀ) Aᵀ w and zero elsewhere. Then Bᵀh=−q Aᵀ w on those rows, in the sense of using only the selected components of h. This gives the required derivative on selected columns. Wherever q≠0 these span all orbit directions. By polynomial continuity the identities extend across q=0, since a nonzero polynomial has dense nonzero set on the region. The degree of h is at most 2p, giving total degree at most 2p+1.

Sum over minors to get outputs Q=Σq² and x_i Q. The positive minimum of Q on the compact region gives a smooth ratio inverse with bounded derivative on the relevant bounded output box with first coordinate bounded away from zero. Hence these probes have the required conditioning. No selection based on the actual state occurs.

## PC1376C · PROVED · One nuisance parameter with arbitrary rank changes

Take p the maximum orbit rank, assume p>0 and fix p columns independent somewhere. Write t=x. For every selection of p normal rows form q as above and the polynomial vector h₀ with selected entries −adj(Bᵀ)Aᵀ (the tangent matrix has one row). Then (q,h₀) annihilates both orbit columns wherever q≠0 and hence everywhere for each nontrivial minor.

At each t with rank p among the fixed columns choose a minor of maximal absolute value. Cramer's rule bounds each component of h₀ by C′|q|. Indeed the combination of columns giving one selected unit normal component and zeros in the other selected rows has every unselected normal entry bounded by one in modulus by maximality. Its tangent entry is bounded by part A and equals the corresponding component of −h₀/q.

At an arbitrary exceptional t₀ approach by points of full selected rank and pass to a subsequence with a single maximizing minor. Each component of its h₀ vanishes to at least the multiplicity of q at t₀, since a smaller order would make the ratio diverge along that subsequence. For every nontrivial minor divide the whole pair (q,h₀) by its common polynomial gcd, obtaining (u,v). Polynomial annihilation persists. By the preceding argument at least one resulting u is nonzero at each t₀, including endpoints. Therefore

g(t)=∫₀ᵗ Σ u(s)² ds,    h(t)=Σ u(t)v(t)

works, with derivative uniformly positive. Each u and v has degree ≤p, so G has degree ≤2p+1. This argument uses one-variable divisibility and does not establish the same conclusion for several parameters at a singular stratum.

## PC1376D · PROVED · Efficient information at the known-state order

Use the construction of [RC1374](../phase-1374-reusable-calibration/FINAL-MEMO.md) with a site now consisting of k copies. Here are the changes needed because the grouped family is polynomial rather than affine.

* The target scores on a site are the sums of the original scores. Product differentiation proves the score identities. Their normalized variances scale by k and their mean commutator is zero. The orbit response of a site is between r and kr by restriction to one factor and the product derivative bound. The grouped states have commutant densities (I+K)^⊗k, lying in a fixed finite-dimensional span, uniformly dominated above and below. The base state centralizes both sums. Thus the known-setting and robust receiver estimates of BO1372 and PO1373 apply in that ambient space. Only actual fitted product points are needed.
* Read each polynomial probe weakly on its own group of b sites with pointer variance b. The normalized readings estimate g to every fixed moment order O(b^(−1/2)) in root mean power by the bounded independent spectral laws. Minimize distance to the output vector over a finite b^(−1/2)-net of the parameter region. Bi-Lipschitz inversion gives the same root moment rate for the parameter and hence the product state. Use the opposite pool's fit for each group. The mean rotation from forgetting the local weak reading is quadratic in its kick because the polynomial identities hold exactly. Bound the group mismatch by O(1) and apply the raw report bound on the rotated product input as in RC1374B–C.
* The derivative of the retained normalized probe means is the uniformly injective Jacobian of g. Their covariance is O(1/b), so nuisance Fisher information is extensive by the score covariance inequality. Differentiating the constant signal means gives orthogonality to the true nuisance vectors. The residual projection proof of RC1374D therefore bounds the efficient loss by the same order. The bounded nuisance representatives exist by differentiating the grouped commutant density, whose inverse and derivatives are uniformly bounded.

For m probes use two pools with b=4 floor(N/(8mk)) sites per probe, dropping fewer than 8mk copies. The entire design fits depth N. The fixed grouping changes the loss law only by constants. With BO1372B's known-state lower bound, the optimal larger efficient fractional loss with extensive nuisance information is

Θ(min(N^(−1/2),1/(Nr²))),

omitting the reciprocal at r=0. Small N are immaterial to the asymptotic statement. The logarithm of CT1375D is avoidable in these classes. Five bounds the number of copies per calibration observable, not the total coherent depth of the signal measurement.

## PC1376E · PROVED · Two copies replace an adaptive single-copy list

In the [two-block example](../phase-1375-calibration-transversality/FINAL-MEMO.md) of CT1375E write A=Y⊕0 and B=Z⊕0. The single fixed probe A⊗A+B⊗B has mean (t²+r²)/4, with r=1/4 and t in [1/4,1/2]. Its derivative t/2 is at least 1/8. Simultaneous rotation by the first signal preserves this squared radius and the second acts on the other block. Thus two copies suffice even though no fixed single-copy list works under the same mean-commutator condition. The [check](checks/local.py) tests [explicit polynomial identities](experiments/local.txt), including a two-variable singular minor. These checks are illustrative, not a substitute for the general proof.

## OPEN

At a multivariate rank drop, does κ>0 alone imply the same optimal efficient order? Distinguish failure of a polynomial extension from a lower bound on all instruments. Physical storage and readout pricing, global risk and priority remain open.
