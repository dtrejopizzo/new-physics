# CLOSED · What an independent reference tests

## Record check

[1073 MST1–3](../phase-1073-modular-stability/FINAL-MEMO.md) define the normalized mixed covariance δ and the rare-transition challenge. [401](../phase-401-tagged-recovery/) uses resolvents for tagged recovery. Here the observable is an operator norm across all score pairs at fixed prior, rather than an entropy integral for a specified ensemble. [Search](bibliography/) incomplete. All claims DERIVED.

## QMR1 · PROVED · Exact reference reduction

For any unital von Neumann inclusion N ⊂ M with faithful normal state w, write A and D for the ambient and restricted modular operators on their own GNS spaces. V embeds the second into the first by inclusion. Put R=s(s+A)⁻¹ and T=s(s+D)⁻¹ for s>0. The squared defect of 1073 on adjoining an accessible independent faithful finite matrix reference with density eigenvalues p_i is

    max over i,j of d(p_j/p_i)², where
    d(s)² = 4 || T^(1/2) (V* R V − T) T^(1/2) ||.

Thus the supremum over all such references equals the supremum over one tunable qubit. At fixed ratio a qubit also includes the diagonal test d(1). Reciprocal ratios have equal defect. Unlimited joint observable access within the amplified inclusion is assumed. The probe ensemble realizing the normalized scores by density need only have product mean. This is not information gain by appending an independent state to each member of a fixed ensemble.

Proof. The restricted Tomita graph is isometric under V on each component into the ambient graph by closure of the map xΩ ↦ x*Ω for x in N. Thus ||A^(1/2)Vξ||=||D^(1/2)ξ|| on the restricted form domain. No equality of maximal domains is required. Consequently

    U=(s+A)^(1/2) V (s+D)^(-1/2)

is an everywhere defined isometry. U* R U=T and U* R² U=T^(1/2) V* R V T^(1/2) by bounded form pairing. In particular the sandwiched gap is positive, hence so is the gap by dense range.

Use 1073's W identification on both algebras. In the complexified real spaces the inclusion is W_M V W_N inverse (first on the Tomita domain). For a product reference use Hilbert–Schmidt matrix units in its eigenbasis. The modular operator on component ij is A p_i/p_j, respectively D p_i/p_j, directly from the Tomita map sending ij to ji with factor √(p_i/p_j) and system Tomita action. Hence the complexified inclusion there is exactly U and the polarizer is 2R−1. The mixed norm is the maximum of the off-block norms 2||(1−UU*)RU|| by MST1. Squaring gives the formula. Modular conjugation exchanges ij and ji and negates the polarizer, proving reciprocity. Every positive ratio is realized with two probabilities. The argument includes type III and has no trace assumption on M.

## QMR2 · PROVED · Scale resolved modular time

For each integer j let s=2^j and E_j be the restricted spectral projection of D on [s,2s). For any restricted GNS vector ξ and finite integer set F,

    ||(A^(it)V − V D^(it))ξ||
      ≤ C(t) Σ_{j in F} d(2^j) ||E_j ξ|| + 2 ||(1−Σ_{j in F} E_j)ξ||.

The same bound controls real leakage of a restricted self-adjoint vector, since restricted modular evolution stays in the accessible real space. Bands need not individually be self-adjoint vectors. A single uniform defect ε therefore costs at most C(t) ε √|F| on unit inputs supported on F. A square summable profile gives C(t) times its sequence norm on the full space, since D has zero kernel. These results allow moving bands arbitrarily far into the tails.

Proof. Put H=RU−UT, of norm d(s)/2 by QMR1. Since R^(1/2) U=V T^(1/2),

    (RV−VT) E_j = R^(1/2) H T^(-1/2) E_j,

of norm at most √3 d(s)/2 as T lies in [1/3,1/2] there. To pass to time take a smooth real cutoff χ supported inside (0,1), equal to one on [1/3,1/2], and f(r)=χ(r) exp(it log((1−r)/r)). Extend both periodically by zero near the endpoints. For either function g put L(g)=Σ_n 2π|n| |ĝ(n)|, finite by three integrations by parts. Duhamel integration on each Fourier term gives

    ||(g(R)V−Vg(T)) E_j|| ≤ L(g) ||(RV−VT) E_j||,

since E_j reduces T. Apply this to f and χ, using s^(it)f(R)=A^(it)χ(R) and χ(T)E_j=E_j. Thus C(t)=√3 (L(f)+L(χ))/2 suffices. Sum and use unitarity on omitted bands. No rate uniform in the number of occupied scales follows from this proof.

## QMR3 · PROVED · The mixed test integrated over scales

For ξ with finite absolute logarithmic moments under D and under A on Vξ,

    ⟨log D⟩_ξ − ⟨log A⟩_{Vξ}
      = ∫ ||(1−UU*) R U T^(-1/2) ξ||² ds/s.

The product on the right denotes its bounded extension at each s. Indeed its squared norm form on the dense domain equals the positive gap V*RV−T by QMR1, bounded by identity. The extension is strongly measurable by restricted spectral truncation. Integrate the gap first on compact scale intervals and subtract the same scalar reference s/(s+1) in each expectation. The scalar subtracted integral over the positive axis equals minus log of the spectral value, with fixed sign for that value, so absolute log integrability justifies passage to the limit. This is a vector modular energy difference. It does not identify a general relative entropy drop for arbitrary input states.

## Limits and next decision

The norm profile loses the directions of the positive gaps. Neither a dimension-free time bound from sup d alone nor an operational calibration cost has been proved. Next test whether coherent addition across separated scales defeats a uniform bound, requiring an actual inclusion for any negative conclusion. [1072](../phase-1072-charge-cut-teleportation/) remains open on general charge reuse.
