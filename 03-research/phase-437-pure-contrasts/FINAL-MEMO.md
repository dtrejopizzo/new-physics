# CLOSED · Two pure alternatives per public setting

## Record check

[436-1](../phase-436-complement-probe/FINAL-MEMO.md) reopens with no mixed reference. [Search](bibliography/). Priority OPEN. The exact criterion concerns ideal population records. The linear score, nine-setting redundancy and gate scan were chosen after analysis. All starts are fresh independent isolated pairs.

## PCT1 · PROVED · Two contrasts recover a difference

Use FER1's seven outputs and a public list of pairs of pure reference projectors (P_j,Q_j). Toss an independent fair private coin in setting j, using P_j on + and Q_j on −. The detector gain law may depend on j and on the physical output edge but not on this coin or on the incident state beyond the edge. Distinct-port pair gains lie in [.64,1]. The unknown signal mean ρ is the same across settings. No signal transformation is needed. Let f=tr(ρP_j), h=tr(ρQ_j), S=f+h and D=f−h. Put a=G cos(2π/7)>0, b=−G cos(6π/7)>0 and A=2/a, B=2/b.

Within registered cyclic distance one, average minus the coin sign. Within distance three, average the coin sign itself. In the full-line ideal experiment the population means are

    u=D/(A−S),     v=D/(B+S).

Indeed the two chances at a fixed edge are proportional to 1−gf and 1−gh, with g=a or −b. Common gain factors cancel, also after pooling within a distance. Both denominators are positive. Thus

    D=(A+B)uv/(u+v) if D≠0, and D=0 if u=v=0.

The formula is applied to population values. It is continuous on the attainable same-sign cones but can be unstable on opposite-sign noisy inputs. This motivates the linear finite estimator below.

## PCT2 · PROVED · Necessary and sufficient design criterion

In the ideal receiver with the full FPL3 nuisance class of random per-port gains allowed to depend on the public setting, uniform identification is equivalent to real spanning of the traceless Hermitian space by P_j−Q_j. Sufficiency follows from PCT1. For necessity let H be a nonzero traceless Hermitian matrix orthogonal to every difference, normalized to operator norm one. Compare I/3 with I/3+H/4000. At every setting both private choices have equal overlap under each hypothesis, with the change at most 1/4000. The [FPL3](../phase-431-factorized-loss/FINAL-MEMO.md) sign law then matches the two full binary distributions using just one alternative gain law for both private choices. Specifically the overlap f' entering that construction is identical for P_j and Q_j. Its moment bounds and positivity proof are unchanged. Thus even logging the coin and the entire seven-bit response does not recover the missing direction. This necessity uses a gain class permitting correlations. It does not apply to fixed independent efficiencies as in FPL1.

At least eight public pairs are necessary. Eight suffice: use two independent computational population differences and on each unordered band pair (i,j) the two orthogonal pairs of equal superpositions with relative phases (0,π) and (−π/2,π/2). Their signed differences recover twice the real and imaginary upper entries respectively. All references are pure. A source only capable of changing phase on one fixed population profile cannot span the diagonal directions. Also no binary pure mixture can have average I/3 by rank. Identification here exploits two different output contrasts instead of a state-independent average overlap.

## PCT3 · PROVED · Regularization without data-dependent division

Use nine public pairs by including all three population differences. Keep independent uniform coin assignments and iid attempts within and across settings. Require pure commanded references with actual trace distance error ≤.01 and signal error ≤.001 on the specified slots. Keep FER3 phase increment error ≤.1, delay skew ≤.0001T, and label error ≤.001. No extra clicks. Pair gains must be independent of all optical errors conditional on the public setting and occupied pair. The effective full-line overlaps after visibility reduction but before residual skew are f',h' in [0,1], with errors in [−.021,.011] since visibility reduction is one-sided. These values are common to both distance classes by FER1. Therefore

    S'=f'+h' ≤ H=1.022,   |D'|≤min(S',1),   |D'−D|≤.032.

Here nominal orthogonality gives S≤1. Choose s=2H/3 and set

    x=(A−s)²/(A+B),   y=(B+s)²/(A+B).
    D_est = x u_sample + y v_sample.

Inserting the full-line means gives exactly D'[1+(S'−s)²/((A−S')(B+S'))]. Thus no unstable division is performed. The excess absolute bias is at most

    r = H³ / [9 min(AB,(A−H)(B+H))].

The denominator product is concave in S'. The maximum of t(t−s)² on [0,H] is H³/9, attained at H or s/3 by differentiation. This is the algebraic reason for the offset choice.

## PCT4 · PROVED · Gating and count budget

Write e=5π·.0001+.001 and l for the FER3 missed-pair bound. The two probabilities of registration are at least

    z₁=(2/7)·.64(1−aH/2)−e−l,     z₃=(2/7)·.64−e−l.

The conditional score shifts must be charged jointly. For each distance k subtract its ideal conditional mean from the signed coin statistic and multiply by its indicator and coefficient x or y divided by its actual registration probability. Sum the two terms. Its ideal expectation vanishes and its actual expectation equals the linear combination's shift. At most one indicator is active, so the absolute value is at most K(1+m), where K=max(x/z₁,y/z₃) and m=max(1/(A−H),1/B) bounds both ideal mean magnitudes. TV error e contributes twice this bound times e, and dropping events costs the bound times l. Use

    bias ≤ .032+r+K(1+m)(2e+l).

In each of nine blocks of 5555 trials take the first 560 distance-one and first 800 distance-three records. Conditional on the sequence of distance classes the selected marks are independent with their respective conditional laws, so on sufficient counts variance is ≤V=x²/560+y²/800. For any shortage report I/3. Otherwise reconstruct the diagonal as 1/3 plus one third the sum of the two oriented population differences per coordinate. The complete three-vertex incidence operator has squared norm three on traceless vectors because its Laplacian is 3I minus the all-ones matrix. The diagonal therefore contributes ≤1/3 times the sum of three squared difference errors. Each of six other coordinates contributes half its squared difference error in Hilbert–Schmidt norm. Project onto densities. This yields total expected squared risk at most

    4(V+bias²)+36 exp(−12).

The last term covers 18 count shortages by XSC3 and squared diameter two. The [check](checks/) uses BIP3's rational cosine enclosures, bounds x,y upward and verifies count exponents. The [receipt](experiments/pure.txt) at R=384 gives ≤.115699 at 99990 total electrons, including 49995 pure reference attempts. The gate duration is 783.75T. At R=256 the certificate .128181 is inconclusive against .125. No shorter-gate impossibility follows. This pure implementation removes mixture preparation but the certified gate is longer than CMP3's. Physical tag isolation, channel stability and a common phase reference remain unverified.

## OPEN

Can the mixed reference's shorter gate be matched with pure commands by estimating the overlap sum jointly or by changing the delay network? Test sensitivity to gain dependence on the private bit separately.
