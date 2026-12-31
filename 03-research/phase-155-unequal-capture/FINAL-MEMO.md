# CLOSED · Arithmetic and geometric attenuation

## Record check

[Source tags](../phase-153-source-tags/FINAL-MEMO.md), [finite experiment](../phase-154-destructive-certificate/FINAL-MEMO.md), [GS leads](bibliography/). Route 154-1 reopens by replacing identical rail channels. Priority OPEN.

## UCRL1 · PROVED · Exact signed factors

Keep the DSC1 timing. Before each fresh pair fix two sets of four independent thermal capture channels, with transmissions λ_j in [0,1] and arbitrary independent noise occupations. On each packet privately permute the incoming rails uniformly and undo after capture. The common rail phases are upstream of this routing, or implemented in logical coordinates. No extra differential phases are allowed. Use independent permutations for the two packets, isolated from the storage controller, in addition to the CWT1 storage wrapper. The data and tags traverse the same physical channels.

For one packet define

    G = √(λ₁λ₂λ₃λ₄),       A = Σ_{i<j} λ_i λ_j / 6.

Every complement coherence scales by G since every rail contributes one odd matrix unit with factor √λ_j. Permutation signs cancel on decoding. The averaged diagonal map commutes with permutations even if the background occupations differ. Thus a uniform weight-two input produces a uniform mixture within each output charge. The two-copy sign mean remains G_A G_B C h_l/6 for coordinate l, by the same second-copy contraction as CWT1.

For a fixed pilot partition (12)(34) the signed input operator is J₁₂ J₃₄/4 as in STG1. Its diagonal output changes sign on swapping either pair. Hence it vanishes on strings fixed by either swap and on the four remaining strings is proportional to the same sign pattern. To compute the multiplier, test against J₁₂ J₃₄. For fixed routing the conditional mean output occupation on a site is b_j+λ_j n_j. Averaging the first difference against its fair source sign gives (λ₁+λ₂)/2 and cancels both offsets. Independence gives the product with (λ₃+λ₄)/2. Averaging permutations gives A, since each of the six pair products occurs equally often among the four cross terms. Thus the joint signed pilot mean is A_A A_B C by CWT2. As in STG2 the unsigned pilot ensemble for a fixed partition is invariant under swaps within either pair after the averaged capture. It is diagonal and therefore unchanged by both within-pair mixers. Averaging partitions gives the data marginal exactly.

## UCRL2 · PROVED · Sharp eight-rail envelope

For one packet G≤A by the arithmetic-geometric mean inequality on the six products. Group those products into three complementary pairs x,y with xy=G². Since (1−x)(1−y)≥0 each pair sums to at most 1+G². Hence A≤(1+G²)/2. For the two packets put g=G_A G_B and a=A_A A_B. Multiplication gives

    g ≤ a ≤ (1+g²)/2,     0 ≤ a−g ≤ (1−g)²/2,

where the last upper envelope uses (1−G_A²)(1−G_B²)≥0. Both endpoints are attained at fixed g: equal transmissions on all eight rails give the lower one and seven perfect rails plus one at g² give the upper one. With perfect storage and one blocked rail the pilot mean is still 1/2 although the signal vanishes. Permutations restore concealment while leaving a generally nonzero bias.

## UCRL3 · PROVED · Observable implications

Writing η=g C and ξ=a C, one has |ξ−η|≤(1−g)²/2 and η≥2ξ−1. For C≥0 the latter follows from 2a≤1+g²≤1+g, and for C<0 from ξ≤η≤0. Also ξ≤1/2 for measure-and-prepare storage. Thus the DSC1 classical test remains valid, but an effective pilot threshold cannot be transferred unchanged to η. Next test whether destructive records can determine the bias under arbitrary drift.
