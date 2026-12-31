# Two informative flags and a fixed-allocation gain

## Record check

[Design](DESIGN.md), [GX–HA](FIVE-RISK.md), [DW](TWO-OUTPUTS.md), [CD](FULL-TRIPLES.md), [BO](RATE-TRANSFER.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md), [screen](bibliography/). The second site now has a balanced flag, in contrast with GU's complete loss of one branch orbital. DW gives the coincidence identity. CD gives the more permissive affine ceiling. Here the criterion is local simultaneous information per pair at fixed collection rank. The comparison with a flexible budget was added after finding the extremum. Priority OPEN.

Use two disk sources per pair, efficiency η=4/5, common parameter θ=(x,y) at zero. Measure the retained flag (b+e)/√2 on each source, discarding (b−e)/√2. Keep a fixed plane of the remaining a,c orbitals (partners), chosen before flag outcomes. Allow arbitrary subsequent decoding. Write I=tr F/2 in physical Fisher units per pair, without dividing by η². F is the SLD matrix unless a classical measurement is specified.

As in GX, conditional on each flag the local partner state is vacuum with probability 1−η and otherwise a qubit with transverse Bloch vector vθ, in axes fixed by the rail phases. Independently v=1 with probability u=η/2=2/5, or −2/3 otherwise. Thus E v=0 and E v²=2/3. The center is independent of these flags. Averaging the quadratic information in the conditional derivative therefore adds the two site contributions with factor 2/3, even for coinciding score directions. The flags are diagonal before measurement, so this computation also covers a decoder keeping them quantum mechanically.

## AP1827HB · PROVED · Two retained partners

In fact allow any number of such independent flagged sources with two retained partners in total. The maximum I is 8/15, attained by keeping both partner modes from a single site.

Let the two-row collection have site blocks U_i with eigenvalues a_i,b_i of U_i U_i*. Put z=1−Σ a_i b_i. At the center the double probability, single matrix and vacuum probability by DW are

    P=u²z,     m I₂=(u−P)I₂,     w=1−2u+P.

For one site omit v temporarily. In singular bases the derivative of the one-body matrix on its longitudinal Bloch axis is u diag(a,−b), and on either transverse axis it is an off-diagonal of modulus u√(ab). The double probability derivative is u times the trace of this matrix, by DW. Subtract that derivative times identity for singles and use normalization for vacuum. Each transverse information is 2u²ab/m. The longitudinal information exceeds it by

    u²(a−b)² C,    C=1/z+(1−u)²/w+[(1−u)²+u²]/m.

The three derivative matrices are orthogonal in the SLD metric. Thus the largest sum over two orthogonal axes uses a longitudinal and a transverse axis. For z=0 the following estimate is interpreted directly by the single-site design. Otherwise, a+b−2ab≥|a−b| and the sum of the left sides is 2z. Also each |a−b|≤z, because the traceless parts of U_i U_i* sum to zero so each eigenvalue difference is at most the sum of the others. Therefore Σ(a−b)²≤2z². This bounds I by

    (2/3)u² [2(1−z)/m+z² C].

The bracket falls short of 2/u by z(4/25−11z/125)/(mw) at u=2/5, by multiplication. At z=0 all eigenvalue pairs are (0,0) or (1,1), with exactly one full site. This proves the optimum.

## AP1827HC · PROVED · Sharp three-partner optimum for two sources

Any three-plane omits a single line. Align one local basis vector on each site with the local component of this line. Up to output basis and phases, keep the orthogonal shared combination s with squared site weights a and 1−a, and the other local rails c,r. The principal direction on each Bloch sphere is the occupation difference between that site's shared input rail and its private rail. Define j=u², h=u−j, C=u−(2−a)j and R=u−(1+a)j. For a unit first-site Bloch tangent before flag scaling the longitudinal and either transverse information are

    L(a)=2j+C+[j+(u−2j)a]²/h+[j(1−a)]²/R
          +[(u−2j)(1−a)]²/(1−3u+2j),
    T(a)=4a[h²/(h+C)+j/(1+a)].

Indeed the center probabilities on pairs sc,sr,cr are j(1−a),ja,j. On singles s,c,r they are h,C,R and vacuum has the remaining weight 1−3u+2j. The longitudinal derivatives in the same order are

    −j(1−a), ja, −j,    j+(u−2j)a, −C, j(1−a),    (u−2j)(1−a).

These follow by retaining one occupied shared input with its splitter probability, or exactly one port before loss for two occupied inputs. Equivalently contract the pair exterior columns as in GX. Zero cells at endpoints have zero diagonal derivative. Transverse derivatives link s to c in singles with modulus h√a and sr to cr in pairs with modulus j√a. The first follows by subtracting the pair contraction from the one-body slope u√a. An off-diagonal slope d between populations p,q contributes 4|d|²/(p+q). Thus the three principal axes are mutually orthogonal in the information metric. Use 1−a for the second site.

The [polynomial certificate](checks/dual_flags.py) proves L≥T and shows that the maximum of L(a)+T(a)+L(1−a)+T(1−a) is uniquely at 1/2. Specifically D(a)=(3−2a)(2+a)(1+a)>0. The degree at most five polynomial D(L−T) divided by 1−a and the degree at most eight cleared maximum gap (multiply by D(a)D(1−a)) divided by (a−1/2)² have strictly positive Bernstein coefficients. The degree bounds follow directly from the displayed denominators. The replay interpolates at degree plus one rational points by forward differences, checks zero division remainders and converts monomials to Bernstein coefficients. No floating optimization enters. [Exact output](experiments/dual_flags.txt).

Each site's disk plane can contain its longitudinal axis. Take the first shared input orbital (a₁+c₁)/√2 and the second (a₂+i c₂)/√2, with the orthogonal local orbitals as private rails. Combine the two shared inputs equally. The two longitudinal directions are then x and y respectively. At equal weights

    L=7/10,     T=188/375,     F=(901/1125) I₂.

This attains the maximum I over all fixed three-partner planes with these two flags. The optimizer preserves both sources separately. For independently variable disk vectors, multiply the conditional one-body matrix by one flag coefficient and average. The constant and other site vanish, leaving that site's compressed Bloch perturbation times u E v². Both local maps have full column rank here, so these two moments recover both input vectors by left inversion. Occupations after repeated passive rotations determine the one-body matrix by polarization. Common η is identifiable from the flag means. This is an identifiability statement and does not promise a finite-sample risk for four parameters.

## AP1827HD · PROVED · Fixed five-mode budget, one shared classical record

With exactly two sources and at most five modes **per pair**, fixed independent local passive planes have I≤34/45. The best partition is 3+2, giving 8/15+2/9 by [1819](../phase-1819-shared-disk/FINAL-MEMO.md). The 4+1 partition gives 16/25. Randomized fixed allocations and collective decoding across repeated pairs cannot increase this trace bound by additivity and data processing. GZ is included. This benchmark does not permit adaptive changes to the collection planes conditioned on early measurements.

Use [BO](RATE-TRANSFER.md) with 50000 repeated two-source banks. Its reflected score proof applies at fixed rank five. In physical units per pair its minimum classical Fisher eigenvalue is at least

    901/1125 − 4/√50000 − ε > 34/45

for ε=1/1000. Indeed the Gaussian pointer position error variance s and reflected total second-score disturbance ≤50000·16/s are balanced at s=4√50000. A recorded random quarter turn isotropizes the trace. This is existence of an ideal collective readout with 100000 source copies, not passive per-pair counting. It compares simultaneous local information at zero and hence locally unbiased score-estimator covariance. It does not compare global disk minimax risks.

A common unknown efficiency can be included locally at the nominal point. Independently randomize a recorded simultaneous sign reversal of the parameter by a branch phase π before encoding, keeping the decoder fixed. At zero the two conditional record laws agree for every efficiency, with opposite disk derivatives and equal efficiency derivatives, so the nuisance cross information vanishes. The flag counts can be included because the two SLDs are block diagonal in them and the pointer coupling preserves them. They have positive efficiency information. This establishes local nuisance orthogonality only, not uniform calibration performance.

### AP1827HE · NO-GO · Flexible resource comparison

At the same **average** budget an independent allocation can retain three modes on five of every six sources and zero on the sixth. Its SLD I per pair is 8/9, strictly above 901/1125. Even at 50000 pairs, use 83332 active single-source triples, leaving the rest unused. Applying BO to these triples gives at least (83332/50000)(8/15−1/√83332−1/1000) > 901/1125 for the minimum classical Fisher eigenvalue per pair. Thus the fixed-pair gain cannot establish an advantage over flexible resource allocation. The design stays below the rank price 5k/18 in bank units. No hardware or priority claim follows.

OPEN. Does mixing flag and partner rails before collection allow the saved fraction of a triple to be used more efficiently than independent time sharing?
