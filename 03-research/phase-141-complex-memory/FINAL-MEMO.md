# CLOSED · Calibrating an arbitrary stationary phase

## Record check

[Conditional probes](../phase-140-internal-memory-probe/FINAL-MEMO.md), [finite comparison](../phase-138-finite-memory-gap/FINAL-MEMO.md), [search](bibliography/), [arithmetic](checks/). Route 140-1 reopens with a modulus promise only. Priority OPEN.

## ACM1 · PROVED · Alignment and calibration

Use the independent transferable storage model of IMP1 with fixed γ of modulus r≥a=0.95. In 8000 probe pairs require 7200 eligible charges, otherwise report zero. Failure probability is at most exp(−2·8000·0.06²)<2^(−57). Conditional on availability, use m=1500 eligible qubits per quadrature. For the coherence convention of IMP1 measure X and −Y respectively after storage and multiply by the input sign. The resulting complex mean estimate has expectation γ. Apply a logical phase correction by minus its argument to subsequent storage outputs (choose zero for a zero estimate). This assumes arbitrary accurate local phase rotations.

In coordinates aligned with γ the estimate is (r+U,V). The parallel and perpendicular errors are each weighted sums of independent centered signs with sum of squared weights 1/m. Hoeffding gives Pr(U<−0.2)≤exp(−30)<p=2^(−30). Also E V²≤1/m and E V⁴≤3/m²+4/m³ by expanding independent terms: paired contributions are bounded by three times the squared variance sum, and each centered sign has fourth moment ≤4 times its variance with maximum squared weight ≤1/m².

Let g be the real part after correction. On U≥−0.2,

    0≤r−g=r(1−1/√(1+V²/(r+U)²))≤r V²/(2·0.75²)≤V².

Everywhere |r−g|≤2. Thus E(1−g²)≤1−a²+2/m+p by using the bound one on the exceptional event. Further E(a−g)₊²≤3/m²+4/m³+4p. A preliminary coefficient 2/3 for the V² bound was discarded before certification because the displayed denominator only justifies the looser coefficient one used here.

Use the remaining 4200 eligible probes for corrected X and clip their mean to [a,1] to obtain G. For any sample mean b in [−1,1], the squared error after clipping is ≤(b−g)²+(a−g)₊² by separating g below and above a. Thus

    E(G−g)² ≤ (1−a²+2/m+p)/4200 + 3/m²+4/m³+4p = v.

## ACM2 · CONDITIONAL · All costs in 100000 source slots

On the 42000 remaining pairs conjugate the entire corrected storage channel by X at random as in IMP2. Conditional on alignment this yields the real multiplier g even on a bad alignment event. Use equal data axis counts. The six-scaled data vector has conditional mean gD²h and total variance ≤24/42000. Its centered error is orthogonal in expectation to the calibration error conditional on alignment by independent probe and data noise. The combined root error is ≤√(24/42000+v)<0.0245.

For the FMG2 charge estimate B the eight initial occupations contain exactly four filled and four empty modes. Their total conditional flip probability sum is 4(1−λ)≤0.04 regardless of the common noise occupation. Thus each factorial moment of order j is bounded by 0.04^j by expanding the power of the sum. Using c=0.04 in FMG2 and 21000 groups gives root squared-factor error below 0.0017. Divide the data vector by GB² and project onto the unit disk. The total squared risk is below

    (0.0262/(0.95·0.99⁴))² + 2^(−57) < 0.00083.

FMG1 exceeds 0.00087 even granting all pairs to the classical receiver. This proves a finite gap in the model without any externally prepared pilot states. The threshold on modulus is an input assumption. Phase conventions of the logical gates, stationarity and transferability are trusted. Hardware feasibility and time costs remain open. Next challenge the advantage with storage noise varying across trials and with controllers that discriminate probes from data.
