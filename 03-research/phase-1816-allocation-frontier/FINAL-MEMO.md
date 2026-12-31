# CLOSED · Allocation and the maximum possible pooling premium

## Record check
[Design](DESIGN.md), [screen](bibliography/), [1814](../phase-1814-loss-flags/FINAL-MEMO.md), [1815](../phase-1815-pooled-deficit/FINAL-MEMO.md). The latter Gram bound left an 80 percent ceiling at half budget and η=.8. Here we use the projection constraint and solve the independent comparator. The extension to general m at one omission and the uniform ratio are post-design.

Keep the independent positive-band aperture disks of LF1814A, disjoint rails with identical common vacuum transmission 0<η<1, real coherence x/2 at x=0, m≥2. Use directional Fisher information divided by η^m throughout, so N is the full value. Count retained orthogonal modes after fixed passive routing with empty extensions, allowing arbitrary joint decoding. All lower constructions use occupation measurements. Put r=η/(1−η), u=1/(2−η).

## AF1816A · PROVED · One omission, any batch and m

With 2mN−1 retained modes the exact optimum is N−1+u. In PD1815A take a single missed unit vector with projection P. Let s_c be its squared weight in copy c, split into a_c,b_c on the two branches. By PD1815B the squared dual norm divided by h=η^m/2 has local terms

    a_c²+b_c²+2(1+r)a_c b_c ≤ (1+r/2)s_c².

The remaining term is (1+r/2−r²(1−η)^m/4)(1−Σ s_c²). Hence the norm divided in this way is at most 1+r/2. The dual pairing h and Cauchy–Schwarz force normalized loss at least 1/(2+r)=1−u. Equality requires the missed vector concentrated in one copy and balanced between branches, since r>0 and the cross-copy coefficient is strictly smaller.

Read all copies fully except one. There read both balanced outputs in m−1 pairs and only the plus port in the remaining pair. If any fully read pair is empty the derivative vanishes. Otherwise the full pairs survive with probability η^(m−1), and their signs are uniform (tracing the remaining pair removes coherence). Given their product s, the final click probability is η(1+s x)/2 by determinant expansion. Its Fisher information at zero is η/(2−η). Multiplying gives η^m u as required. This construction requires no knowledge of which electron was lost.

## AF1816B · PROVED · Independent planes with collective decoding

For m=2 the five optimal local values at budgets 0 through 4 are

    0, 0, u², u, 1.

One retained mode is blind by gauge invariance and fixed density. For two modes the reduced state splits by charge. Its two-particle probability p fixes the one-particle block as the fixed one-body matrix minus p times identity, and the vacuum probability as one minus the one-body trace plus p. Thus the entire family commutes in the occupation basis diagonalizing that fixed matrix. Counting there attains all its information, so LF1814C applies even with arbitrary decoding. Three modes follow from A. Four follow from LF1814A. For product restrictions the directional symmetric logarithmic derivatives add, since differentiating the tensor product gives the anticommutator with the sum divided by two. Each local derivative operator exists by dividing twice the state derivative entries by the corresponding eigenvalue sums, setting zero over two null eigenvalues (positivity on both sides forces that block derivative to vanish). Centering cancels cross terms. The spectral measurement attains the resulting variance, and effectwise Hilbert–Schmidt Cauchy–Schwarz bounds every POVM by it. This proves additivity even if the decoder is collective.

For total budget k≤4N maximize over integers 0≤a≤floor(k/4) the expression

    a + b u² + min(b,k−4a−2b)(u−u²),
    b=min(N−a,floor((k−4a)/2)).

Here a counts full copies. Among the rest, opening a two-mode copy is preferable to spending two upgrades from two to three since u²≥2(u−u²) only for u≥2/3. **Scope of this formula:** use it for u≥2/3 (η≥1/2), precisely the high-transmission regime. Exchange two upgrades for an unopened copy, or one upgrade and one idle mode, until b is maximal. Then apply all affordable upgrades. At half budget and even N the answer per copy is max(1/2,u²). Indeed the three-mode point lies below the chord between two and four since 2u≤1+u². When u²≤1/2 all points lie below the zero-to-four chord. Otherwise the zero-two-four polygon is concave. The two possible optima are attained by concentrating full readout on half the copies or assigning two modes to each. Odd N incurs at most one copy of rounding loss.

## AF1816C · PROVED · Pooled ceiling and falsification bound

Let d=4N−k and r≥1. Use any rank d missed projection P from PD1815A. In a single copy let A,B be the two diagonal branch blocks of its compression and Z the off-diagonal block. Positivity implies 2||Z||²_F ≤ ||A||²_F+||B||²_F: factor the block matrix as a Gram matrix of two column groups U,V and apply nonnegativity of ||UU*−VV*||²_F. Thus at most half the within-copy squared mass is cross-branch. In PD1815B the diagonal traces cost at most twice their squared block mass by dimension two. Cross-branch mass costs 1+r≥2. Their weighted average is at most (3+r)/2. The cross-copy coefficient is smaller. Since ||P||²_F=d, the dual pairing hd implies

    normalized pooled information ≤ N−d/(3+r).

At half budget this is 1/(3−2η) per copy. For η=.8 the independent 25/36 and pooled ceiling 5/7 give at most a factor 36/35, for every N. A positive gain has not been demonstrated. For even N at half budget the ratio throughout η≥1/2 is at most 2/(2√2−1)<1.094. Below the allocation switch η=2−√2 the ratio bound 2/(3−2η) increases. Above it (2−η)²/(3−2η) decreases by differentiation. This rules out a large relative pooling gain for this directional experiment. It does not bound a change of source, interactions before loss, adaptive routing or a simultaneous multiparameter risk.

## AF1816D · NUMERICAL · Audit
[Replay](checks/local.py) independently maximizes over five choices per copy by dynamic programming for N=1 through 20 and η=.50 through .95 in steps of .05. All [8600 budgets](experiments/local.txt) agree with B and respect A and C. The audit does not optimize a continuous interferometer. Priority OPEN.

Next resolve whether the remaining half-budget gap is real by testing joint saturation of the dual constraints and score measurability. All gates OPEN.
