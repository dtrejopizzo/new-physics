# Stopping an imperfect parity meter
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2552](../phase-2552-charge-eraser/LAW.md), [2551](../phase-2551-coherent-decoder/LAW.md), [2532](../phase-2532-parity-compiler/LAW.md). A ten-call cap already bounded combined risk by .021243. The twelve-call choice improves isolated reliability. Thresholds selected by arithmetic screening.

## RM2553A · CONDITIONAL · Instrument
Use NR2552 except for meter reports. After ideal projective coupling the report is erased with probability .030, reversed with .005 and correct with .965 independently per fresh meter electron. The unreported physical sign is decohered. No data electron is lost in this step. Keep independent symmetric density pulse errors ≤.0012 radians as a separate channel perturbation. For final bank readout rotate to bonding and antibonding modes and probe bonding occupation using one density phase per attempt. On the selected sector this is exactly the B measurement. Keep .998 destructive splitter efficiency and .97 final survival. Store coherently through all retries.

## RM2553B · PROVED · Stopped instrument
Add each reported sign to a running sum, counting erasure as zero. Stop at absolute margin three or after twelve calls. On timeout use a fixed sign and charge failure. With ideal coupling the first call projects onto the true eigenspace. Repetition preserves this projection even if the first report is erased. On either eigenspace orient the margin by the true sign. From live mass one at zero propagate by increments +1,0,−1 with probabilities .965,.030,.005. Remove mass at ±3. Let b be negative exit mass plus remaining live mass at the cap and c the sum of live masses before calls. These are a failure bound and expected calls independent of the eigenvalue. Thus the reported instrument differs from the exact projective instrument by at most b in trace distance including references, by coupling the same first projection and discarding the retry transcript. This requires that elapsed time and sign history do not otherwise affect the device.

## RM2553C · PROVED · Isolated cost converse
For a single unknown fair sign observed through this classical report channel, any sequential decision with average error ≤b and finite expected duration T has
    .96 E[T] ≥ 3−6/(1+193³)−(193²+5)b.
Indeed, conditional on the stopped transcript with absolute margin k, the posterior error of the best sign is p_k=1/(1+193^k), since each nonerasure has likelihood ratio 193 or its reciprocal and stopping introduces no extra likelihood. Thus E[p_k]≤b. The conditional expected true-oriented sum is k(1−2p_k). For k≥3 this is at least 3−6p₃. For k=0,1,2 the deficit from three divided by p_k is (3−k)(1+193^k)+2k≤193²+5. Average and use the mean increment .96 at each reached call, justified by integrable duration. This comparison excludes side information from other syndromes and covers only ideal coupling followed by report errors.

## RM2553D · NUMERICAL · Shared ledger
The [recursion](checks/control.py) gives b≤144 parts per billion and c≤3.125 versus a lower bound 3.119412 for the same computed b. For independent symmetric pulse errors put h=.0012²/4. Per attempted group use
    q=.998^7 min(Qs,Qν)·255/256,
    e=.004⁴+29b+122 c h.
The gain floor uses the actual seven-counter survival lower bound. The 29 preselection bits require at most 122 phase couplings per single pass. To justify charging c instead of twelve, telescope from noisy to ideal in chronological order, keeping the prefix ideal in its pulse areas but with report errors. Each substituted pulse costs ≤h times the ideal-prefix probability of reaching it by trace contraction and PC2532E. Each requested bit therefore costs its single-pass pulse count times c h. Then remove report faults via B. This is an error bound, not an expected runtime guarantee for a faulty device.

After conditioning use directional allowance
    .005+4e/(q−e)+4b+4(16+c)h
including the last occupation meter. With alignment radius .20, Bell threshold .545 and final radii .11 radians, the [output](experiments/control.txt) gives familywise false rejection ≤.021003 and combined alternative failure ≤.020116 by SB2550D with CD2551C perturbations. Retain all post-setting failures. In 100000 bundles the hard ceiling is 69600000 preselection meter electrons and 292800000 density pulses, plus up to 264000 final meter electrons and 616000 postselection density pulses for 22000 retained events. Other resources remain as in NR2552. These counts do not establish physical timing feasibility.

## RM2553E · NO-GO · Correlated sign faults
Draw one fault type per bit and reuse it for every call. With probability .005 all signs are reversed; with probability .03 all erase. Each potential call has the same unconditional marginals as A. For a fair hidden bit the constant nonempty reports still carry irreducible average error .005 and the empty history adds .015. Even infinite repetition cannot meet B's bound. The claim does not cover such persistent faults or destructive probe loss.

## RM2553F · NUMERICAL · Replay
[Control](checks/control.py) uses exact rational stopped masses and positive degree-80 exponential sums. It checks concentration, the isolated converse and the selected schedule. No experimental data. Priority open.
