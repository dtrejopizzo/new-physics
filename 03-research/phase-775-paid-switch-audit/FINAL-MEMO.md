# CLOSED · Paying for detector calibration

## Record check

[774](../phase-774-symmetrized-analyzers/FINAL-MEMO.md) assumes bounded efficiency and perfect switching. We change its electronics model and retain its choice independence, state classes, axes and shared rotation assumptions. [Search limits](bibliography/README.md), [check](checks/switch.py), [receipt](experiments/switch.txt). Constants selected analytically during design exploration. No data or priority claim.

## PSW1 · PROVED · Activity calibration

On each arm independently command a fair physical interchange of the two occupations. Apply a fixed memoryless stochastic map from the permuted bits to two click bits, independently across arms and shots. Undo the commanded permutation on the record. The map sees only the permuted input, with no access to role, setting or command. This includes an independent residual swap after the requested switch.

For corrected difference a, averaging the two permutations gives zero mean on vacuum and doubles. On singles it gives g times the ideal difference, where g is half the difference of the raw mean responses to 10 and 01. The second moment on either single is h, the average of their raw second moments, so |g|≤h. Vacuum and double activities may differ.

Keep every T=(−1)^(xy)ab for independent fair private settings x,y. Under the local tables of SYA1 with setting-independent total occupation, E(T−T²/2)≤0. Indeed on joint singles the absolute ideal mean is at most half by the CHSH sign sum, the mean scales by g_A g_B and the second moment equals h_A h_B. Else the mean vanishes. Under the conditional Gaussian hull of SYA1, |E T|≤c h_A h_B with c=1/√8+4ζ. The twirled ideal mean is s(4F−P)/3 with P joint single probability and F Bell weight. Since 0≤F≤min(P,1/2), |4F−P|≤3/2. Use |s|≤1/√2 and the SYA1 rotation perturbation. These estimates hold given the past.

Inject one trusted single per arm immediately before the switches for 20000 pilot trials. Require at most 4200 nonzero local differences among 40000. If h_A h_B>.11² their arithmetic mean exceeds .11. The probability of passing is below .005647. When both h≤.10 failure is below .004190. Indeed with q=.105 and p=.11 or .10 respectively, use r=q(1−p)/(p(1−q)). Markov on r raised to the activity count and arithmetic-geometric mean bound either tail by (1−p+pr)^40000/r^4200, using r below or above one respectively.

On 80000 further trials require both products of the following factors to reach 20, with ζ=.0005.

    G=(1+.135 T)/(1+.135 c .11²)
    L=1+.20(T−T²/2)

For the local null L has conditional mean at most one. For Gaussian inputs either the pilot already limits rejection or G has conditional mean at most one. Iteration and Markov give size ≤.05 on the union of these two full-run nulls. Pilots bound activity for this decision. They do not estimate signed gain.

## PSW2 · CONDITIONAL · Joint power

Assume the SYA2 Bell endpoint every trial with overlap error l≤.01 and axis chord α≤.05. Require each g≥.099 and single and vacuum activities ≤.10. For instance independent false clicks d=.0002 combined by OR with true efficiencies .14 and .059 and a residual swap probability f=.001 give p=d+(1−d).0995, g=(1−2f)(p−d), h=p+d−2pd and vacuum activity 2d(1−d).

Use the worst stated l and α. By SYA2 joint selection has probability at least H=(1−l)^4 and conditional ideal mean at least (1−2α²)(1−16l²/(3H))/√2−4ζ. Thus E T≥m equal to this last bound times H .099². Each arm has at most one particle so E T²≤.01.

Write either factor as (1+k(T−jT²))/D. Let u,v be inverse square roots of its numerator at +1,−1 respectively. Since u<v and u+v≥2 by convexity, the conditional inverse square root moment is bounded by

    w=√D [1+.01((u+v)/2−1)+m(u−v)/2].

The check rounds m down and both roots u,v up with nonnegative coefficients. Markov bounds each miss by √20 w^80000 ≤ √20/(1+80(1−w))^1000 by Bernoulli applied to the reciprocal. Summing both and the pilot miss gives joint power above .935243. The budget excludes independent validation of geometry, stationarity and isolation. It contains no reconstruction trials.

## PSW3 · NO-GO · Command leakage

Let the electronics on doubles read the command and force a corrected positive single. Keep ordinary single responses from PSW2. A filled four-mode determinant gives mean T=1/2 exceeding the Gaussian bound despite identical pilots. This breaks the Gaussian factor guarantee alone. Pilots cannot certify isolation.

Next test whether the same records identify a continuous phase with calibrated nuisance, or prove a remaining ambiguity.
