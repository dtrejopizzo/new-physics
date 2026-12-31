# CLOSED · An adaptive gap uniform in empty ports
## Record check
[Screen](bibliography/). Reopen [1629 B](../phase-1629-storage-information/FINAL-MEMO.md). Use the vacancy expansion and antichain idea of [1066](../phase-1066-finite-reservoir-stability/FINAL-MEMO.md). The distinction here is that no rail is hidden. The neighboring cell and complementary balance requirements jointly constrain exposure. The averaged error sum below was selected during proof. Priority OPEN.

## AS1630A · PROVED · Terminal errors
Condition on full survival in the four-slot vacuum experiment of 1629. Permit arbitrary finite passive rotations, destructive individual occupation tests, classical feedback inside the stored train, arbitrary vacuum ports and a bank on R extra input modes with fixed independent charge-definite state. Extra occupied replacements must be charged to the bank. No intertrain quantum memory. Complete each branch by counting all remaining modes. Refinement increases information. Fix the classical seed and write D=16+R. A bank mixed across charge sectors can be conditioned on charge. A pure Slater bank with R electrons only needs R occupied inputs after rotation.

Use G=15−128 I₁ and D_y,E_y of 1629 A–B on the refined input effects. Their bounds require no decomposability. Fix two neighboring disk strings, denoting the four words by A₀,A₁,B₀,B₁. Separate their differing right-hand rail pair as a two-mode system. A₀,A₁ have occupations 0 and 1 respectively in the sense of one electron in orbital 0 or orbital 1. B₀,B₁ have these choices reversed. The residual word is fixed within each letter. Use definite ordering phases.

For a terminal effect F, with the bank traced against its input, put
    e(F)=Σ_{j=0,1}|F(A_j,A_j)−F(B_j,B_j)| + |F(A₀,A₁)|.
Use E_F for the sum of e over terminals below a prefix F, including itself at a leaf. These sums dominate e of the prefix by triangle inequality. From 1629 B,
    E_root ≤ 2(√D₀+√D₁)+√(2E₀)+√(2E₁) ≤ 12√G.
Here the two indexed E terms refer to wrong-cell probabilities of the respective strings. The bound follows by splitting terminal overlap on the first string's decoded cell. Write p_F for the uniform average of the four diagonal probabilities, defining the path law.

## AS1630B · PROVED · A quantitative exposure inequality
Along a branch pull tested modes back to orthonormal rows of the full input, since each destructive measurement removes its row and subsequent rotations act on the remaining complement. Supply any fresh modes in advance. Write every row projected onto the D nonvacuum input ports as √t v with ||v||=1, skipping zero projections. This t is a row weight, distinct from the physical capture power. Along each path Σt≤D. Let w be the product of t over clicks so far. Then p_F≤w: omit vacancies and use the squared norm of the product of projected annihilators. For each earlier row set h=1 for a click and h=t for a vacancy, and let α be the norm of v on the two distinguished modes. Before the next test put
    U=Σ h α²,    A=Σ h α,    A²≤2D U
on positive paths since at most D electrons can click.

Write f=F/w and g=F₊/(wt) for the normalized prefix and its next click child, before averaging the bank. Here t,α refer to the next row. Expand every earlier vacancy as identity minus occupation. Each term is a normally ordered product of all clicked rows and a subset of vacant rows because original rows are orthogonal. Vacuum compression replaces each included row by v and supplies coefficient t for each included vacancy after normalization. Absolute coefficients sum to ≤exp(D)≤3^D. Terms containing prescribed rows have total absolute weight ≤3^D times their h product. The child g has one additional fixed normalized row. In particular the compressed factors must remain normally ordered.

Set the distinguished components of all earlier rows to zero in f. Its matrix elements now act as identity on the distinguished pair, with diagonal values p_A,p_B on the two residual words. In the original matrix elements exactly zero or one creation and one annihilation on the pair can occur, by normal ordering and the one occupied orbital on each side of the matrix element. Expanding by those two positions costs at most 3^D(U+4A²) for the change of each matrix element, by bounding every remaining field norm by one. In g the terms with no distinguished fields again have equal diagonals within each letter and zero A off-diagonal. The terms with both distinguished fields on the next row are precisely its two-by-two rank-one occupation matrix times the earlier residual values p_A,p_B. Terms with both fields earlier cost at most the same bound as for f. Mixed terms cost at most 2·3^D α A.

In the linear combination g(A₀,A₀)−g(B₀,B₀)−g(A₁,A₁)+g(B₁,B₁) the pure next-row contribution is (p_A+p_B)(|x|²−|z|²), with x,z its two distinguished coefficients. In g(A₀,A₁) it has modulus |p_A x z|. Put p=p_F/w. Replacing p_A,p_B by p costs at most 3^D(U+4A²)+E_F/w per coefficient since the averages of the two letter diagonals differ by at most E_F/w. Using α²≤||x|²−|z|²|+2|xz| yields, with C=1000(D+1)3^D,
    p α² ≤ C(U+α√U+ E_F/w + E_{F₊}/(wt)).
In particular there is no unmultiplied √U error. This matters for arbitrarily long sequences of weak tests.

## AS1630C · PROVED · Summation independent of depth
Let W=Σ_{j=0}^D D^j, τ=1/(2W). Discard paths the first time p_F<τw. The discarded probability is at most 1/2. Indeed first violations form an antichain. At each fixed number of clicks an antichain contains at most one prefix per chain of subsequent vacancies. The weights of possible next clicks along a chain sum to ≤D times its initial weight by orthogonality. This proves the antichain bound W, ignoring zero-probability paths.

On retained paths absorb the mixed term by Young's inequality to obtain
    α² ≤ B(U+E_F/w+E_{F₊}/(wt)),    B=32 C²/τ².
Iterating U_next=U+hα² gives U_final at most B exp(2DB) times the sum of h times both error fractions along the path. The expected value of that sum restricted to retained paths is ≤4D E_root. For the parent fraction use p_F≤w and the conditional expected h≤t+Pr(click|F). More directly the contribution at F is at most (t p_F+p₊) E_F/w ≤2t E_F since p₊≤wt. Summing uses Σt≤D on each descendant path. For the child fraction the same numerator ≤2wt gives ≤2E_{F₊} per node. Each terminal error is counted at most D times via its clicked ancestors. This handles counterfactual clicks without a lower bound on individual test strengths.

Full counting ensures U_final≥Σ t α²=2 by completeness of the pulled-back rows on the two distinguished modes. At least half the probability was retained. Hence
    1 ≤ 48D B exp(2DB) √G,
    G ≥ g_D = [48D B exp(2DB)]^(−2)>0.
The bound holds for each seed and every finite depth, and therefore for their supremum in information. An almost surely terminating protocol is covered by truncating and completing all unfinished branches at finite depth: the retained terminal Fisher contributions increase to those of the original protocol by nonnegativity. This reasoning assumes a fixed finite occupied supply throughout, not free recycling of clicked electrons.

## AS1630D · PROVED · Statistical scope
With n four-slot trains and known common capture power t in vacuum, chronological learning between stored trains gives weighted information ≤nt⁸(15−g_D)/128 by 1629 C. Thus any globally unbiased estimate has worst risk at least 225·128/[nt⁸(15−g_D)], strictly above the 1627 raw stored upper 1920/(nt⁸). This compares equal memory with arbitrary adaptive depth under the stated supply. A Slater mixture with mean supplied charge ≤H can instead be conditioned on the seed and charge. At least half its mass has charge ≤ceil(2H), giving gap ≥g_(16+ceil(2H))/2 for a bank independent of the signal. No claim for unbounded supply at no cost.

The bound is far too small to transfer through the 1629 thermal error at the stated carrier, even for R=0. In particular it does not prove a useful finite-temperature advantage, an unrestricted biased minimax separation or a macroscopic gain. Next seek a bound that uses cumulative exposure without the exponential amplification or a competing adaptive design. All gates OPEN.

## AS1630E · NUMERICAL
[Exact controls](experiments/local.txt) verify compressed prefix entries and their quadratic interpolation in a four-port example against terminal determinant sums. The growth coefficient already has 215 bits at D=16. No floating-point value is assigned to the resulting gap.
