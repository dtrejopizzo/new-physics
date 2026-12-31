# CLOSED · Reciprocal phase control and the price of isolation
## Record check
[Screen](bibliography/). Change [1790](../phase-1790-filtered-line/) to a uniform gate with an independent quantized pulse mode per trial. This removes the nonuniform forcing, not by superposing the two error estimates. Numerical ratios selected after analysis. Priority OPEN.

## QD1791A · PROVED · Quantized control
Retain the charged vacuum sectors of the filled loop of 1789 with the charge-preserving grade Hamiltonian of 1790, equal vacuum energies and independent fresh trials. A spatially uniform gate couples only to excess charge Q₁, a projection on this encoding. It commutes with the drift, hence does not drive neutral modes. This requires access over the entire ring.

In the interaction picture let a normalized control mode couple by
    H_I(t)/ℏ = i g(t) Q₁ ⊗ (b a†−conjugate(b) a),
    g=(1−cos(2πt/T))/T,  0≤t≤T.
This assumes a resonantly controlled quadrature, e.g. a stored oscillator with phase-locked coupling. The field generator is a rotated position quadrature with its maximal multiplication domain after oscillator rotation, self-adjoint by the oscillator representation. Use the direct sum of that generator in charge one and zero on the full other sector. The exact controlled Weyl displacement is W(b)=exp(b a†−conjugate(b)a) in charge one. The envelope coefficient including |b| has peak 2|b|/T and slew 2π|b|/T². These are rotating-frame prices, not laboratory carrier bandwidth.

Inject coherent amplitude f_θ conditional on the commanded phase. Normal ordering gives ⟨f|W(b)|f⟩=exp(−|b|²/2+2i Im(b conjugate(f))). Thus 2 Im(b conjugate(f_θ))=θ realizes the phase, with charge coherence factor λ=exp(−B/2), B=|b|². Choose f₀=0 and linear interpolation to a quadrature-orthogonal f_π. More generally the π separation needs
    n=|f_π−f₀|² ≥ π²/(4B)
by Cauchy, attained by this choice. The charged branch displaces the field in return. At a fixed mode frequency ω the chosen π input energy above vacuum is nℏω. This is a coherent-state model, not a universal energy lower bound.

Allow independent inaccessible rail dephasing with factor h=exp(−T/T₂) before the gate. The electronic output after tracing all light is a local phase orbit with visibility V=hλ V_in. Its full target includes hidden electronic correlations but excludes the radiation. By [1787 A](../phase-1787-private-visibility/FINAL-MEMO.md) one channel from the output charge has uniform trace error ≤1−V. This certifies the surviving family, not reversal of the original dephasing.

## QD1791B · PROVED · What a reader with an optical tap can see
Split off power fraction η after the interaction using a vacuum port. Give the reader charge and this tap only. The splitter maps the controlled displacement to two controlled displacements with amplitudes √η b and √(1−η)b, and the incident coherent state to the corresponding product. A reader-side controlled inverse removes the tap displacement exactly, including its phase. This unitary is independent of θ. Consequently the reader pair is equivalent to product symbols
    |√η f_θ〉 and a charge state of visibility V'=V exp(ηB/2)
with phase difference (1−η)π. Treating the tap as a passive copy while retaining the whole phase would double count part of the interaction.

For reader half-distance D,
    D² ≤ 1−exp(−ηn) [1−(V')² sin²((1−η)π/2)].
Indeed the maximum squared overlap of purifications of two qubit densities equals Tr(ρσ)+2√(detρ detσ): purify their square roots as matrices and maximize the trace pairing over the purifying unitary by singular values, then square their sum. Substituting common populations and the two phases gives the bracket. Multiply by the coherent overlap squared and contract pure-state distance under partial trace. This proof allows arbitrary unobserved electronic side information at preparation.

Thus V²≥exp(−ηB)[1−(1−D²)exp(ηn)] whenever the bracket is positive. At η=1 the corrected charge no longer carries the setting. The field alone can distinguish it.

## QD1791C · CONDITIONAL · Soundness and power at one budget
Take B=.001, minimum n, η≤.0001, independent preparations and pulse modes, secret fair challenges, and no other accessible control record. Use the 1787 B collective-reader rule on 100000 calls, compulsory guesses and acceptance through 250 mistakes. For D≤.9938 acceptance has probability below .01. For D>.9938 the inverted bound gives V>.9917 and hence electronic error <.0083. This is a frequentist false-certification bound.

For an honest independent charge-only reader assume a known initial contrast axis, V_in≥.9995, T/T₂≤.001, independent detection efficiency ≥.999 and random guesses on losses. Equatorial readout gives wrong probability (1−efficiency·V)/2. Its expected error count μ≤150. Failure probability at 251 is at most exp(−(251−μ)²/(251+μ))<.0001 by the multiplicative Chernoff bound (optimize the positive exponential moment and use log x≥2(x−1)/(x+1) for x≥1). This power assumption is unnecessary for soundness. Detector calibration and phase reference costs are not demonstrated.

With coefficient limits A,S on peak and slew, a sufficient nonempty slot window requires
    max(2√B/A, √(2π√B/S)) ≤ T ≤ .001 T₂.
For example A T₂≥64 and S T₂²≥200000 permit the upper endpoint. Serial gate time there is 100 T₂ with independent resets, plus loading, oscillator preparation and output. No common quantum memory over that duration is assumed. The mode reset, source isolation and carrier generation are engineering hypotheses.

## QD1791D · NO-GO · More coherent control can defeat an uncorrected test
Demand λ≥.999. Then B≤2(1/.999−1), so n>1200. Already at η=.01 the reader can undo its controlled displacement and project onto the zero-command coherent state, erring with probability exp(−ηn)/2. Even when the initial electronic pair is maximally entangled with a hidden qubit and h=1, the test ignoring leakage passes with probability >.998 by Markov on 251 errors. The reduced charge is constant and the full electronic opposite-phase distance is 2λ, forcing uniform error ≥λ. This violates the intended conclusion of a test that fails to price the tap. It does not contradict C.

## QD1791E · NUMERICAL · Decision
[Replay](experiments/local.txt) uses rational bounds on π and exponentials for both tails, exposure and leakage. OPEN — bound the physical transfer from the source to the tap, account for phase-lock and reset leakage, and test nonuniform coupling to neutral modes. No platform feasibility or priority verdict.
