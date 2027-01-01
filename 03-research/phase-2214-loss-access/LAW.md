# Wrong labels and selective disclosure on lost pointers
## Record check
[Design](DESIGN.md), [screen](bibliography/), [private labels](../phase-2213-unmonitored-readout/LAW.md), [risk proof](../phase-2202-sequential-budget/LAW.md). Internal derivation. Priority open.

## LA2214A · CONDITIONAL · Disclosure model
Use UR2213A–B's single-pointer four-mode instrument with private independent shifts, four n-lane potential blocks and n controls per window. Inputs are dephased and shifted before loss. The physical reader may learn the complete shifted label of each lost electron independently with probability λ before choosing its raw reports. The leakage flag reveals no unshifted bit or private setting. No other environment is accessible. One realization is independent routing of each lost particle into an accessible port with probability λ and otherwise into an isolated dump, tracing out the dump with orthogonal loss sectors. This is a flagged classical mixture after tracing, not coherent access to both ports. The reader can know all occupation flags. Keep the earlier role-exchangeable loss model, skip padding and no feedback. Allow arbitrary survival rates for size.

## LA2214B · PROVED · Quota rule
Once all reports are committed, select h raw nonblanks uniformly without replacement per group, in fresh random order. A short group is unusable. A short control group erases its window. Require at least r=h−t correct selected controls, otherwise erase the window. Declare a bank sign only if at least r selected labels decode to that sign, counting invalid nonblanks against agreement. With 2t<h the declaration is unique. Skipped banks have no effect on other banks. Do not use the run exposure gate of 2213. Random order prevents positional selection from identifying the role inside a selected subset.

## LA2214C · PROVED · Selective guesses
Fix a constant-target bank and its control union. Consider one specified r-subset of the h selected ranks on each side. A wrong bank passing controls requires one such pair with all r bank offsets equal to two modulo four and all r control offsets zero. Let s be the number of disclosed losses anywhere in the 2n-position union, including unused reports. Freeze the union, vacancy and disclosure patterns, accessible shifted labels, raw transcript, and all assignments except those of the fully occupied pointers in these two subsets. Let i and j be the respective live counts. Freeze the physical union of the i+j live selected positions but not their rank-to-position mapping. Conditional on this information the live block subset is uniform: the likelihood of a permutation exchanging live reports is unchanged, as are the numbers of raw nonblanks in each group and hence the ordered sampling denominators. Here live means an occupied public output, not a disclosed loss. At most one split meets the two offset conditions. Among selected dead reports at least max(0,2r−i−j−s) independent private guesses remain. Therefore the event costs at most

    1 / [choose(i+j,i) 4^max(0,2r−i−j−s)].

The same bound applies if the reader deliberately reports only disclosed losses. Conditioning on the transcript does not condition on inaccessible shifts because no decoded information was released. The live split argument counts offsets relative to shifted labels, so the reader need not know the target sign.

## LA2214D · PROVED · Exact split minimum and sufficient tail law
For s≥r the minimum denominator is one. Otherwise it is

    D(r,s)=min{4^(r−s), choose(2r−s,r)}.

Indeed for fixed a=i+j the binomial coefficient is smallest at an endpoint of the allowed i interval by symmetry and unimodality. For a≤r it can be one and the minimum occurs at a=r. For r≤a≤2r−s the minimum at a given a is choose(a,r)4^(2r−s−a). The successive ratio (a+1)/(4(a+1−r)) decreases, so the minimum is at one of the two endpoints. Above that interval choose(a,r) increases. This proves the formula including ties.

Union over the squared number of rank subsets. A sufficient per-bank bound is

    v* = choose(h,t)² E[1/D(r,S)],   S∼Bin(2n,λ).

Couple potential disclosures at all positions independently before suppressing those on live electrons. Since 1/D increases in s this dominates actual disclosures. More generally the same proof needs only a dominating tail for total disclosures in the union and conditionally uniform remaining shifts and live splits. The split minimum is exact. The union and domination bounds need not be tight.

## LA2214E · PROVED · Honest confusion and size
Choose v*≤v=10⁻⁹. Four potential visible banks per pair give the same null charge 4Nv as in UR2213E. The masks remain independent of late and X selection and corrected signs: skipped inputs are physically padded, shifted labels including leaked labels are uniform independently of truth, and all nonblank selections precede decoding. Apply SQ2202G with α=.05−4Nv−δ. This controls size against a reader using hidden allocations only through its allowed observations.

For power suppose only live pointers answer, independent survival is at least .90, and conditional on the survival pattern and trajectory each live rail report independently misidentifies its label with probability at most .01. The honest reader ignores leakage. On a constant bank a sufficient success event is that both groups reach quota and neither selected group has more than t mistakes. Thus

    u = 2 [ Pr(Bin(n,.90)<h) + Pr(Bin(h,.99)<r) ]

bounds non-success by coupling and union. Include .01 pre-read erasure for X as before. Independent pairs give SQ2202G's decisive-pair bound with this u, U=u+.01 and v for both wrong rates. The control group is shared across banks, so only union bounds are used within a pair. The arbitrary-reader bound is for size alone.

## LA2214F · NO-GO · Marginal access is insufficient
Let data always arrive and controls always be lost. Independently across pairs, disclose all lost labels of both windows together with probability .02, otherwise none. Each lost electron has marginal disclosure .02. In a disclosed pair the reader identifies controls by vacancy, copies their shifted labels, reverses all early data by adding two and reports late data correctly. In other pairs it abstains. A retained disclosed pair triggers under a constant ideal null, irrespective of rank selection. Already three pairs give probability 1−(1−.95·.02)³>.05. The run uses no global exposure gate. This is a size failure under marginal-only leakage, not an attack on the independent planning point.

## LA2214G · PROVED · Search scope
For fixed n,h, the union certificate increases with t below half the quota because choose(h,t) increases and D decreases when r decreases. Thus the replay can stop at the first failed risk check. A shortfall above .01 already exceeds the design ceiling u<.002. Search n from 15 to 120, h from n down to 15, and positive t strictly below floor(h/2). The replay reports the first passing tuple per λ under these sufficient criteria. It independently enumerates all possible i,j at the chosen r for s through r. No hardware optimality is asserted.

## LA2214H · NUMERICAL · Priced points
[Exact replay](checks/control.py), [output](experiments/control.txt). At λ=.02 choose n=47, h=35, t=3. The per-bank wrong upper is below 594 per trillion. Non-success is below .001878. With 100000 pairs the power lower bound .992184 exceeds visible upper .991808. The scheme uses 47000000 attempts and 940 simultaneous rail modes, with no occupation monitor. At zero access the chosen design uses 44000000 attempts and at .05 it uses 65000000. Their power bounds refer to different designs. Private switching, environment isolation, label confusion and survival are model inputs, not device measurements. This does not resolve the macroscopic frontier.
