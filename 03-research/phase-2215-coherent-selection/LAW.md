# Choosing which lost labels to answer
## Record check
[Design](DESIGN.md), [screen](bibliography/), [quota rule](../phase-2214-loss-access/LAW.md), [private rails](../phase-2213-unmonitored-readout/LAW.md). The proof uses finite-dimensional decision duality and a change of measure. Related work on sequence discrimination with abstention has not been excluded. No priority claim.

## CS2215A · CONDITIONAL · Environment
Keep LA2214's four-mode shifts, occupation visibility, role-exchangeable losses, private assignments and dummy loading. A missing output with shifted label x leaves an accessible quantum state ρ_x. The lost labels are iid uniform conditional on occupations. Side states are products conditional on the labels, with no role or input dependence beyond x, and can be read jointly with all surviving outputs. This replaces the classical disclosure flags. The hidden physical loss record may retain the orthogonal original label. For example the isometry on label basis states sends |x> to |x> in a private dump times |ψ_x> in an initially neutral ancilla. It preserves inner products, sends the electron to the dump and allows nonorthogonal accessible states. No access to the dump, label-dependent loss or feedback is assumed. This models coherent side states but not arbitrary coherent interference between the public and lost particle paths.

## CS2215B · PROVED · Optional answers
For a finite ensemble on a finite-dimensional accessible space let A_x be its prior-weighted states, ρ their sum. For z>0 define

    W(z)=max [a+z b] = min tr Y subject to Y≥ρ and Y≥z A_x for every x.

Here a is the probability of abstention and b that of a correct nonblank answer, with one POVM effect per decision. To see duality, set rewards R_0=ρ for abstention (use a distinct symbol from all labels) and R_x=z A_x. The cone of pairs (Σ E_i,t) for positive E_i and t≤Σ tr(E_i R_i) is closed by boundedness of each effect along a converging sequence of sums. Separate (I,W+ε) from it by a linear functional positive there and nonpositive on the cone. Its coefficient on t must be positive since (I,W) belongs to the cone. Normalize this coefficient to one. The other component is −Y with Y≥R_i by testing one positive effect at a time. Weak duality and compactness on bounded trace sublevels give equality and attainment.

For M independent copies, reward z^k if all k reported labels are correct and zero on any mistake. The optimum is exactly W(z)^M: product decisions attain it and Y tensor-powered dominates each product reward by positivity. This holds for collective measurements and random output subsets, even with unrelated fixed ancillas. For a compulsory number k of answers let P(M,k) be the best all-correct probability. Then

    P(M,k) ≤ U(M,k) = inf_{z>0} W(z)^M / z^k.

## CS2215C · PROVED · Finite sandwich and rate
For 0<k<M the minimizer is interior since W≥1 and W≥z times the positive forced-guess success. At a minimizing z there is an optimal single-site POVM with zb/W=k/M. Indeed the left and right derivatives of W are the minimum and maximum b among optimizers: compare active lines and take converging subsequences of nearby optimizers by compactness. The one-sided optimality inequalities bracket k/M between the corresponding tilted fractions. Mix the two optimizers to attain equality.

Use this POVM independently. When the number of reported labels differs from k, replace the output by any legal k answers. The event of exactly k correct reports and M−k abstentions contributes

    choose(M,k) b^k a^(M−k)
    = U(M,k) choose(M,k) (k/M)^k (1−k/M)^(M−k).

The last binomial mass is a mode by the adjacent probability ratio and is at least 1/(M+1). At k=0 or M the bound is exact by abstaining or forced product discrimination (take z to zero or infinity). Thus the log-probability per copy differs from inf_z [log W(z)−(k/M)log z] by at most log(M+1)/M. For k/M tending to an interior fraction the minimizers remain in a common compact interval by the same endpoint bounds, giving convergence. This is an exponent result, not finite product optimality for compulsory k.

## CS2215D · PROVED · A nonorthogonal family
For x=0,1,2,3 let ψ_x have components √p, √q i^x, √q i^(2x), √q i^(3x), with p=1−ε, q=ε/3 and 0<ε<3/4. Then ρ=diag(p,q,q,q). For 1≤z<4 and 3ε z²≤p(4−z)²,

    W(z)=p+3ε z/(4−z).

Take Y diagonal with entries p and three copies of ε z/(4−z). This dominates ρ. It dominates z|ψ_x><ψ_x|/4 because the squared norm after applying Y^(−1/2) times z/4 is one. For equality take the four Fourier basis projectors conjugated by the filter diag(t,1,1,1), t=z√(3ε/p)/(4−z), and abstain on the remaining effect. Then a=p(1−t²), b=(t√p+√(3ε))²/4. Above the transition t=1 use the unfiltered Fourier measurement. It has forced success g=(√p+√(3ε))²/4. The dual diagonal entries z(√p+3√q)(√p,√q,√q,√q)/4 dominate ρ above transition and saturate the same rank-one test, giving W=zg. Below z=1 abstention is optimal. These constructions include independent measurements even though the converse allows collective ones.

## CS2215E · NO-GO · Selection bias
At ε=.01, g<.35. A different filter diag(√(q/p),1,1,1) turns the four states on success into orthogonal Fourier vectors with probability 4q=1/75. Among 100 lost labels select the first successful one, guessing arbitrarily if none. Its success exceeds 1−(74/75)^100>.70. Therefore the forced-label probability cannot be applied after the reader chooses which answer to submit. Nor does a one-site marginal determine the collective rate without independence: a classical common branch revealing every label at once with fixed positive probability gives a constant lower bound for any k, despite imperfect single-site discrimination.

## CS2215F · PROVED · Transfer to selective reporting
Fix one bank/control union of 2n positions, two specified r-subsets of the h random ranks, r=h−t as in LA2214. Condition on the physical loss pattern, outside assignments, assignments of all lost positions, surviving shifted labels and unrelated public records before measurement. There are M lost positions in the union. Other systems independent of their labels may be absorbed into the reader POVM. For each output transcript and subsequent private rank draw let i,j be the numbers of live selected reports in the two r-subsets. For success, k=2r−i−j lost labels have prescribed guesses because the requested offsets are two for the bank and zero for controls. For each fixed transcript and assignment, average the output effect against the corresponding product of A_x on guessed sites and ρ elsewhere. Its contribution is bounded by z^(−k) times the same effect evaluated on Y tensor-powered M times.

Crucially the dominating operator is common to every choice of subset and every answer. In this dominating measure the live split is uniform by LA2214C: fixing the live selected union and all other assignments leaves equal raw nonblank counts and equal ordered selection probabilities. At most one of choose(i+j,i) live splits works. For normalized dominating state Y/tr Y, sum the probabilities of all transcripts and private draws using the worst coefficient, without conditioning a quantum state on a favorable disclosure. Since M≤2n−i−j, W≥1 and z/W≥1 for z≥1, each coefficient is bounded by

    W^(2n−2r) / [(z/W)^(2r−i−j) choose(i+j,i)].

The denominator minimum over the rectangle is min{(z/W)^r, choose(2r,r)} by the successive-ratio argument of UR2213D. Multiplication by choose(h,t)² gives a sufficient v* for LA2214E. This last union bound need not be tight. When labels are entirely hidden W(4)=1 and the private counting bound returns.

## CS2215G · CONDITIONAL · Endpoint transport
Use LA2214B,E without a trusted occupation monitor. Require v*≤10⁻⁹ for the arbitrary reader, and use the honest operating point of independent .90 survival, at most .01 conditional misidentification and honest blanks on loss for power. The environment is ignored for honest power. No selected outcomes or decoded feedback are disclosed before all reports. The quantum side states depend on shifted labels alone, so the retention masks remain independent of the corrected parity selection. The same error and exposure charges apply. The bounds do not certify a physical value of ε or independence of the environment.

## CS2215H · NUMERICAL · Finite checks
[Exact calculation](checks/control.py), [output](experiments/control.txt). For ε=.01 take z=3.2, n=66, h=51, t=4. The wrong upper bound is below 806 per trillion and the constant-bank failure bound below .001611. At 100000 signal pairs, 66000000 attempted pointers and 1320 simultaneous rail modes the endpoint lower power .992214 exceeds the matched visible upper .991808. The program scans rational tilts 2.4 through 3.8 in tenths in the filtered branch. It tries the first tolerance meeting the honest failure criterion for each quota since the risk bound increases with tolerance. No continuous optimum over hardware is asserted. At ε=.01,z=3 the tilt gives k/M=1/3. For 99 sites and 33 required answers the certified product contribution is at least .084804 times the collective upper bound. ε is a squared component weight, not a classical probability of disclosure.
