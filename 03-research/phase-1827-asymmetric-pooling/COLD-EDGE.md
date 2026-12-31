# Occupation-conditioned dispersion at a cold edge

## Record check

[Design](DESIGN.md), [JP](ADJACENT-GAIN.md), [223](../phase-223-mirror-peak/FINAL-MEMO.md), [JS](PAIR-OPTIMUM.md), [KB](FILTER-GAIN.md), [KE–KH](CONTACT.md), [screen](bibliography/). Reopen contact at zero temperature. Phase 223 already prices the absolute peak cross amplitude. Here the required quantity is its joint constraint with the early occupation because rare triggers cost less. The grid and extension to thermal mixtures were chosen after analysis. Priority OPEN.

## AP1827KI · PROVED · A joint bound for all later rows

Use adjacent unit windows and the KE scalar port on the first side. Let η=.8 and f be the early row divided by √η, of norm one. The later normalized row g can be arbitrary on the opposite half-line. For one sharp sea let p be the early attenuated occupation, z the squared cross covariance after identical attenuation. Use the log distance t=−log x from the cut and write h(t)=exp(−t/2) f(exp(−t)), supported on t≥0. Orient the Mellin frequency so that the early half-line compression in JP has symbol (1+Y)/2 with Y=tanh(πs). Under the probability law |ĥ(s)|² ds (unitary angular transform),

    E Y = μ = 2p/η−1,
    z ≤ η² E(1−Y²)/4 = p(η−p) − η² Var(Y)/4.

Indeed Cauchy against g bounds z by η² times the squared norm of the opposite half of the Fermi projection applied to f. The multiplier there has squared modulus (1−Y²)/4. This also follows from the projection identity for the off-diagonal block. The bound grants the entire later half-line and arbitrary carrier phase.

The same statements hold for a thermal multiplier at any positive temperature. Draw a sharp threshold from the probability density given by minus the derivative of the occupation function. Modulate f and g to move that threshold to zero and take the mixture of the resulting Mellin laws. The early occupation averages linearly, and convexity bounds the squared mean cross amplitude by the mean squared amplitude. Thus the variance penalty includes variation between thresholds.

The first port gives |h(t)|≤D exp(−5t/2)/√η by KE. Cauchy on [0,R] followed by direct tail integration bounds the frequency density by

    ρ(R) = [√R + 2D exp(−5R/2)/(5√η)]²/(2π).

This holds for every modulation and hence the mixture. At the common KD settings D=2030000 and R=7 give ρ<1.15. For 0<r<1−|μ| the inverse image of |Y−μ|≤r has length

    atanh(2r/(1−μ²+r²))/π.

Multiplying by ρ bounds the enclosed probability. Integrating its complementary lower bound against 2r dr bounds the variance from below. In particular the slack in z is strictly positive at every interior occupation for fixed finite response. It is uniform on compact interior occupation intervals. This proof uses only early response, so choosing later rows after learning the early occupation sector cannot restore the missing spectral concentration.

## AP1827KJ · PROVED · Uniform filtered Bell ceiling at contact

Keep the JK signals and two independent identical normal lines with a common early row and common late row per line. Allow each informative first slope L and parity its own diagonal success filter diag(f₀,f₁), 0≤fᵢ≤1, arbitrary phases corrected, and its own later row. On rejection read locally. On acceptance use the JV corrected Bell rule erasing the label, missing the first signal on mismatch and using JR on delivery. Grant perfect local phase references and no restriction on later response. These operations include KB. The claim excludes retaining Bell labels, general first joint effects and choice of later row based on the Bell label.

Let W be matched accepted mass and H initiated mass. After filtering the off-diagonal entry has modulus z f₀f₁ in either parity block. Corrected transverse transfer has visibility t=2z f₀f₁/W by the Bell twirl, taking zero delivery term for W=0. With A=G_L(1)/L² the JS chord bounds net excess divided by L² by 2zAf₀f₁−H. In the odd block H=p(1−p)(f₀²+f₁²), giving at most

    [2zA−2p(1−p)]₊.

In the even block H=(1−p)²f₀²+p²f₁². Completing the square in f₀ and maximizing over f₁ gives at most

    [(zA/(1−p))²−p²]₊.

These bounds also cover mixtures of such policies. The two parities add, with branch weights and L² restored. The common occupation can be optimized before the first flag. Even if the early row differs by signal slope, the bound below uses a common occupation and is claimed only for the fixed early design.

[Exact certificate](checks/cold_edge.py). Partition [0,.8] into 800 closed cells [P,Q]. Use the larger endpoint |μ| in KI. At radii i/100 through 1 use the right endpoint probability bound for the whole radial subinterval, replacing atanh t by t+t³/3+t⁵/[5(1−t²)] from its positive series. Stop at the first invalid radius or probability bound ≥1. This yields a variance lower bound V. Substitute z≤Q(η−P)−η²V/4 and use lower initiation costs and upper G_L(1) from JK's slope and mass intervals. The [receipt](experiments/cold_edge.txt) gives relative excess below 0.9263 percent of 2B. No continuum discretization of admissible rows is used.

## AP1827KK · CONDITIONAL · Matched decoder comparison

At zero guard, KH's stored-pair construction exceeds 1.5644 percent under its damping, pump and ideal local readout assumptions. Thus at the same signal and envelope budgets its relative advantage over any KJ normal strategy exceeds 0.638 percentage points, including at zero spectator temperature. The comparison grants the normal side unlimited late bandwidth. The paired side uses extra nonlocal preparation and storage. This is a source comparison within a decoder class, not a universal classical simulation or a macroscopic gain.

OPEN. The cold normal upper bound is positive and does not establish attainability. Determine whether JZ's general one-way seed can bypass the filtered Bell ceiling, allowing local transverse scores even on initiated failures. A sharp cold result must control the full instrument, not only the correlation entry.
