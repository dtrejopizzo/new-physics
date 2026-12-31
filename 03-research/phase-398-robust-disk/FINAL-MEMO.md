# CLOSED · Reconstruct the disk without resolving the loss partition

## Record check

[397-1](../phase-397-loss-partition/FINAL-MEMO.md) reopens for a different estimand. [Search](bibliography/). Priority OPEN. Keep [MISS2](../phase-395-shared-misses/FINAL-MEMO.md), the JEV2 carrier family, CMP3 comparator, STRP4 and CIND2 charges. The [program](checks/robust.py) adapts the MISS2 rational enclosure. The slope and certified box were selected during analysis. An initial common gain bound at slope .95 gave .000656864663 for caps (.0008,.0001) but .000657500591 at (.001,.0002). A slope .45 with that enclosure failed even at the smaller box. Below we use .5 and separate the two gains. No slope optimality claim.

## RDK1 · PROVED · A joint bound with asymmetric bit errors

Let the common unknown miss and false positive rates be δ∈[0,d] and φ∈[0,f] with f≤d for the **caps** only. Errors are independent conditional on occupations across the four field ports and both pilot ports per respective copy. Put γ=1−δ−φ. The detector acts after the interaction. Keep both raw normalized reports and multiply both by

    W = U + H (1−pilot average/(.9e)),   U=.995, H=.5, e=.955.

Project onto the radius R=.35 disk. No nuisance estimate or test is used beyond this pilot statistic. The 4000 pilot bits have probability p=.9η(1−δ)+φ(1−.9η). On a transmission cell put t=η/e in [a,h]. Thus p≥p₀=.9ea(1−d)>.5. The variance of W is at most v=H²p₀(1−p₀)/(4000(.9e)²), and E W²≤A=v+W₊² where W₊=U+H(1−a(1−d)). W is positive and below two on every pilot string.

Because the second score weights sum to zero, the mean gains are t E W for the pointer and γt E W for the field. Define g(x)=x[U+H(1−x)], increasing up to h by the derivative check. With φ=0 the first gain is g(t)+Hδt² and the second is g(t(1−δ)). Switching on φ reduces the first by at most J=Hhf[1/(.9e)−a] and the second by at most J+fhW₊. Consequently both gains lie in explicit intervals

    [g(a)−J, g(h)+Hdh²],    [g(a(1−d))−J−fhW₊, g(h)].

Write B for the average of the two largest squared deviations from one, one maximum per interval. Randomizing the axis order makes the expected squared conditional bias at most R²(B+h²v), since either coordinate receives each gain with probability one half and both pilot variance multipliers are at most h².

For a true occupation string let S be the sum of occupied squared second-score weights per copy and Q the sum over all ports. Conditional bit variance is bounded by dS+f(Q−S). By MISS2, E S≤1.26 and Q≤2.52. Since d≥f the expected price per copy is at most 1.26(d+f), even if δ<φ. The independent centered errors have no cross term. The remaining centered field variance contracts by γ², so it can be bounded by the original variance before averaging orders.

## RDK2 · PROVED · Uniform reconstruction despite an unresolved nuisance

In the MISS2 formula replace the squared gain deviation by B and the flip price by 1.26(d+f). Keep the variance and moment bounds v,A above. To enclose each JEV3 variance polynomial after bounding its linear coefficient from above and quadratic cost from below, take the tangent at the lower transmission endpoint and add the positive part of its slope times cell width. This follows by concavity. Add the same register transfer, diffusion and wire and burst error allowances as MISS2. The transfer uses |W|≤2, and the centered diffusion variance is multiplied by A. No field counts enter the memory correction.

The [receipt](experiments/robust.txt) covers 90 closed transmission cells and the entire disk, with caps in ten-thousandths and upward risk in trillionths. At (d,f)=(.002,.0005) the worst squared risk is at most .000656404582, strictly below the CMP3 lower bound .000657 even granting its comparator perfect count readout. At (.0008,.0001) the upper bound is .000653297834. The larger rows (.0025,.0005) and (.003,.0005) are inconclusive. These are bounds on distinct strategy classes, not a measured improvement.

The smaller box contains both LPT3 configurations, since the actual miss rate there is (1−φ)x. In the common **ideal** carry submodel, even a procedure pooling 100000 active copies of the specified type cannot guarantee 95 percent correct partition testing, yet the fixed disk estimator already has the stated risk with 1414 active inputs and 2000 known pilot slots under the same release caps. This is a separation of tasks with specified losses. It does not transfer the calibration lower bound to arbitrary faulty control channels. The disk risk certificate separately tolerates the CIND2 faults. It gives neither full state tomography beyond the disk nor a macroscopic advantage.

## OPEN

Does a universal comparison of the relevant score directions predict which nuisance parameters may remain unresolved? Test a general decision bound with a nuisance direction invisible to some records and an independently identifiable target, including a counterexample when the nuisance rotates that target.
