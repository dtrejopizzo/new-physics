# Four equalized gates over a filled sea
## Record check
[Design](DESIGN.md), [screen](bibliography/), [positive compression](../phase-2905-positive-bath/LAW.md), [matrix risk](../phase-2901-vacancy-risk/LAW.md). Reopen 2905-7. The sharp sea contributes counts even on an otherwise empty positive input.

## FF2906A · CONDITIONAL · Experiment
Keep PB2905A with the change that every negative-frequency mode is occupied, i.e. its hole occupation vanishes, while the positive bath has arbitrary predictable correlations and vacancy at least a. Use success flag S, and only on success count a single gate with bit C, setting C=0 on failure. The efficiency η_t∈[η₀,1], η₀>0, is fixed conditionally before private label and setting, and common across them. No dark counts. Neither its current value nor a successful-state normalization is supplied. The detector measures the full gate occupation, including the sea. For the lower bound restrict measurements to the same four gates and one classical count per trial, with no auxiliary outcomes. No prefilter accessing the positive subspace is assumed.

## FF2906B · PROVED · Equalization
For each of the four unit A spinors f choose a smooth local h with positive projection within r/4 of f, r=a/32, by PB2905B. Fix common H≥2 strictly larger than every initial squared norm ratio ||h||²/||P₊h||². Add t times a normalized smooth gate supported in the same interval, modulated to sufficiently negative frequency. Its positive norm tends to zero by translation of the Fourier tail. For t up to L=4(√H+||h||), ensure L times this norm is at most r/4. The positive projection remains within r/2 of f, while the ratio at L exceeds H by the reverse triangle inequality. Continuity gives ratio H. Normalize to unit total norm. Each resulting gate g has positive component u/√H with ||u||=1, ||u−f||≤r by normalization. These are separate settings, so mutual orthogonality is unnecessary. This step has no uniform bandwidth guarantee.

## FF2906C · PROVED · Sea removal
Write d for success probability and n_u for unnormalized positive occupation after injection. In the successful state the sea is still filled since positive creation anticommutes with negative creation. Cross expectations vanish by CAR and zero negative hole norm. Hence

    E[C | label,gate,past] = η_t [(1−1/H)d + n_u/H].

Choose the four gates uniformly. Output 4H times the signed coordinate vector times C−bS, where b=1 if η₀>1/2 and b=0 otherwise. The common term involving d cancels in each opposite pair including when d depends on target. The remaining mean is η_t times the two differences of positive occupations. The error per occupation relative to f is at most 2r by contraction. As in PB2905D the slope differs from η_t s_t I by at most 8rη_t≤aη_t/4. This cancellation would fail for arbitrary setting-dependent efficiencies.

## FF2906D · PROVED · Cost upper bound
Set D=H[1+(1−η₀)H]. For b=1 the probability of a successful no-click is at most 1−η₀+1/H. The squared vector moment is ≤16D≤32η_t D. For b=0 it is at most 16H²η_t≤32η_t D. Use the paid trine residual estimator of VR2901C. Its centered matrix variance per attempt is at most 32(65/6)Dη_t. The sum of slopes has least singular value ≥a Ση_t/2. Applying VR2901B with predictable weights η_t and the disk comparison in C of that phase gives risk

    ≤ min(4, 23000 D/(Nη₀ a²)).

This proves uniform consistency at every fixed open interval with these gates, even with unknown common efficiency drift.

## FF2906E · PROVED · Same-gate converse
Use a vacuum positive bath and the filled sea with constant η=η₀. Heralding is certain. Compare the opposite first coordinates ±h, h≤1/2. For each available gate the positive occupation is the expectation in the one-body operator consisting of the signal density and the fixed reference projector on orthogonal arms. It lies between 1/8 and 7/8 since the ideal spinor gives [1/4,3/4] and the perturbation is ≤2r. Its change between worlds is at most h by operator norm. Thus Bernoulli parameters differ by ≤ηh/H, both click masses are ≥η/2 and both no-click masses are ≥(1−η+η/H)/8.

Rationalizing both square-root differences bounds affinity loss by

    (ηh/H)² [2/η + 8/(1−η+η/H)]/8 ≤ 4ηh²/D.

Indeed with l=1−η, multiplying the bracket by η(1+lH)/H gives at most 3+16 since lH+η≥(1+lH)/2 for H≥2. Standards have zero loss. At each common classical history the same lower affinity factor holds, so induction bounds total loss by N times the displayed upper bound. Set h²=min(1,D/(Nη))/16. Affinity is at least 3/4, hence nearest-sign testing gives risk at least min(1,D/(Nη))/128 as in VR2901D. At fixed vacancy floor these bounds match in H, N and η₀ up to constants. They do not optimize the choice of H, other measurements or coherent processing.

## FF2906F · NUMERICAL · Diagnostic
[Arithmetic](checks/control.py) checks constants and an idealized axis limit where u=f. At center the click probability is η(1−1/(2H)), slope η/(2H). The [inverse Fisher table](experiments/control.txt) concerns a single aligned coordinate with known efficiency, not an achieved finite-window filter or a joint precision certificate. The proof uses approximate gates only.

## FF2906G · OPEN · Physical challenge
The transition from H to H² at fixed nonzero loss is unavoidable for the specified gate family. Costs of realizing those gates, negative-frequency access, nonzero temperature, common-mode stability and calibration of offsets are not established. Next determine whether positive-temperature tails or untrusted holes can restore a genuine ambiguity, and quantify what a bounded control can attain.
