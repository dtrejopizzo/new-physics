# CLOSED · Removing one fixed port offset

## Record check

[RDI1–3](../phase-134-relative-disk/FINAL-MEMO.md), [GS comparison](bibliography/), [arithmetic](checks/). Route 134-2 reopens by routing either source into either port. Priority OPEN.

## PCA1 · NO-GO · Reversal alone

Write h=conj(z(t))z(u), D=λ², and v for the fixed unit complex port factor. The six-scaled complex means for opposite cross comparisons are D² v h and D² v conj(h). Changing u to −u and v to −v leaves both intact. By RDI1 each paired twirled state is unchanged, including under adaptive routing restricted to cross comparisons. For unit products this gives minimax risk one. Assume fresh common rail twirls per pair or invariant measurements separately on each pair.

## PCA2 · PROVED · Dark sources

Under RDI2 with selectable ports and common unknown v use 16668 cross pairs and 33332 self pairs, half in each quadrature within each group. Split each self quadrature equally between sources. For six-scaled complex means X,Y respectively,

    E X=D² v h,    E Y=D² v m,    m=(||t||²+||u||²)/2 ≥ |h|.

Put p=Y/|Y| with p=1 at zero. By triangle inequality D²m |p−v|≤2|Y−E Y|. Multiplying X by conj(p) recovers D² h in population for m>0, and h vanishes at m=0.

With R*=1/6+0.04² each complex mean has mean squared fluctuation ≤144R* divided by its pair count by RDI2. Conditioning on Y makes the centered X contribution orthogonal in expectation to the phase error. Consequently

    E |conj(p)X−D²h|² ≤144R*(1/16668+4/33332)<0.067².

Use all total charges to compute B as in RDI2. Routing does not change their law. Divide the corrected mean by B² and project to the unit disk. Root mean squared error is at most (0.067+0.007)/0.99⁴ by the L² triangle inequality, giving squared risk below 0.006 in 100000 preparations. The two-copy continuum implementation is unchanged. Known differential quarter turns and source-independent routing are assumed. Next allow v to reset between short blocks.
