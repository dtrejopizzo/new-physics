# An internal phase reference and its calibration ceiling

## Record check

[Design](DESIGN.md), [HM–HQ](PHASE-MEMORY.md), [HF–HI](SWITCHED-COUNTS.md), [HC](DUAL-FLAGS.md), [680](../phase-680-waiting-basis/FINAL-MEMO.md), [1169](../phase-1169-radial-nuisance-law/FINAL-MEMO.md), [screen](bibliography/). Earlier waiting-channel and radial results concern different records. Here the null one-body matrix is scalar but its charge sectors carry a calibration signal. The equal-bit inversion, test radius, visibility interval and extremal basis were chosen after design. Priority OPEN.

Use the same HF pair, flag bits and recorded signed permutations, HM storage law and HI budget. The assumptions are stationary independent shots, common η in [.7999,.8001], extra survival S in [.989,.991] on partners, and visibility L in [.994,1]. The added passive transformations are ideal and the noise acts between them. No switching errors are included.

## AP1827HR · PROVED · Identifiability on the closed disk

Write s for the shared orbital and c,r for the private ones. Before the wait, choose one private orbital uniformly, independently of flags. With that orbital w, store in (s±i w)/√2 and the untouched orbital. Undo the transformation before HF's switch. Discard the random choice from the analysis. This preserves the symmetry of the two mixed flag cases. No extra signal copy or mode is required.

All incoming partner sector matrices are real in the HF convention. On the complete dephasing branch, pinching in the imaginary basis followed by inversion replaces the s,w populations by their average and kills every off-diagonal. This follows since the two rotated diagonal entries are equal, and holds on pairs too by identifying a pair with its complementary hole. Consequently the averaged complete-dephasing branch on singles sends the s population to (2s+c+r)/4 in population notation and each private population to three quarters itself plus one quarter of the shared population. On pairs apply the same rule to cr, sr, sc respectively. Mix with the unchanged state with weight L. In particular charge counts are unchanged, and HM's flag and conditional total-count formulas identify η, S and the signal θ. The other three parameters below are f=η/2, u=ηS/2, j=u².

For equal flags with coefficient v equal to 1 or −f/(1−f), let q_v be the probability that both switched ports click given exactly two partners and that flag leaf, averaging the recorded rotations before conditioning on two partners. Then

    q_v = (5−L)/16 − (1+7L)v² ||θ||²/32.

Indeed, in rotated coordinates x,y the unpinched pair populations sc,sr are each j(1−v²x²)/2 and cr is j(1−vx)². The cross term between sc and sr is −jv²y²/2. Both switched ports occupied projects onto s wedged with the symmetric private combination. Without pinching its population is j(1−v²||θ||²)/2. With complete pinching it is three quarters the sc population plus one quarter the cr population, averaging to j(5/8−v²||θ||²/16). The total pair probability averages to 2j. Division proves the formula.

Put b=[f/(1−f)]². Then L=5−16(q_negative−b q_positive)/(1−b). All required conditioning events have positive probability and b<1. Thus the visibility is identifiable even at θ=0. Sample conditional frequencies and flag means give consistent estimates by the law of large numbers with arbitrary bounded fallback on empty cells or zero denominators. This inversion alone gives no useful finite precision guarantee.

## AP1827HS · PROVED · Finite risk and calibration cost on the same trials

Use n=50000 pairs and the nominal rotated score estimator of HN, with table at η=.8, S=.99 and L=.997 in the new basis. It does not plug in a noisy visibility estimate. The three-parameter polynomial argument of HN applies unchanged because the modified pinching is linear and independent of the parameters. The [exact replay](checks/internal_phase.py) implements the population map and compares the intercept and radial term across the whole parameter box by interpolation and absolute coefficient sums. It gives n times worst-case squared disk risk below 3.83, less than the independent pair-local lower bound 10125/2546 of HH. The visibility inversion can run on that same record. This guarantee still requires the stated prior calibration intervals.

At θ=0, η=.8, S=.99 the recorded one-pair Fisher information for L at one is 126664857/12814375000. Since the law is affine in L, the chi-square divergence at .994 relative to one is exactly .006² times this coefficient. For n products the second moments multiply. Total variation is at most half the square root of the resulting divergence, below .07 using (1+x)^n≤1/(1−nx) for nx<1. Thus even a best equal-prior test succeeds with probability below .535. Estimating L over these endpoints costs at least .003² times .93 in worst-case mean squared error: integrate the average of the two squared errors against the pointwise smaller density. The constant midpoint estimate costs .003². Identification here removes a degeneracy while leaving nearly the entire finite uncertainty.

## AP1827HT · PROVED · Sharp null sensitivity across passive storage bases

At the same null and nominal transmissions, allow an arbitrary passive three-partner basis before HM pinching and arbitrary decoding afterward. Preserve the original balanced flags and shared-plane collection. Condition on the diagonal flags. At zero their probabilities do not depend on L and their partner states coincide. The two nontrivial sectors of HC have the form

    ρ = c I + (h−c) P,     P rank one,

with (h,c)=(u−j,u−3j/2) for singles and (j,j/2) for pairs. The distinguished vectors are the shared orbital and its complementary pair. Work with unnormalized sectors. The vacuum is constant. For one sector write Z=P−ΔP in the chosen pinching basis. With p_i the squared coordinates of the distinguished vector,

    D = tr Z² = tr PZ = 1−Σ p_i² ≤ 2/3,
    tr PZ² ≥ D².

The latter is nonnegative variance. Thus the chi-square coefficient for arbitrary output measurements is at most

    (h−c)² tr(ρ⁻¹ Z²)
      ≤ (h−c)² [D/c − (1/c−1/h)D²]
      ≤ (h−c)² [4/(9h)+2/(9c)].

For the measurement inequality apply Hilbert-Schmidt Cauchy-Schwarz to each effect E using √E √ρ and √E Z ρ^(−1/2), divide by tr Eρ and sum. The quadratic increases up to 2/3 since h<4c. Uniform p_i gives ΔP=I/3 and saturation throughout by counting in the original basis after undoing the rotation. One three-mode Fourier matrix attains this simultaneously in both sectors since its complementary two-row minors have equal moduli by the unitary cofactor identity. This is a calibration optimum at zero, not an optimum for signal reconstruction.

The sum of these sharp coefficients is 26231832/478953125. The quantum second moment tr(σρ⁻¹σ) for alternative σ is one plus the squared visibility displacement times the coefficient bound, and is multiplicative on products. The same measurement inequality therefore permits arbitrary final collective POVMs on fixed product designs. Classical adaptive single-pair bases also obey the bound by conditioning the likelihood ratio second moment at each step. Even here total variation for the two endpoints is below .17 at 50000 pairs, so success is below .585. The .16 target failed with the rational second-moment estimate. The result does not allow coherent encoders across trials or new reference states.

## AP1827HU · PROVED · Identifiability does not remove the minimax penalty

Fix η=.8, S=.99 and the HR record with the basis choice averaged. At θ=(1/2,0), L=.997, define a,b as the two parameter diagonal Fisher entries, d as the visibility entry and c as the radial-visibility entry. The [replay](experiments/internal_phase.txt) proves

    1/a + 1/b < 3.51,      1/(a−c²/d) + 1/b > 6.29.

The reflection symmetry of the signed permutations kills all other cross terms. The first number is the inverse information trace for known visibility. For the arithmetic, the code evaluates derivatives of the quadratic likelihood by unit central differences and the L derivative by subtraction at one and zero. For mixed flags the physical second coordinate equals √2 times the polynomial coordinate. At orientations with that coordinate nonzero, evaluate at both signs via the even part of the rational score products. Specifically, for polynomial coordinate z with z²=w, a probability h+gz and derivative u+vz have even squared-score contribution [(u²+wv²)h−2wuvg]/(h²−wg²). For the radial-visibility cross term the sign flips with the second coordinate, so use the odd part with the chain factor. Every denominator is checked positive. The axes are exchanged with probability one half.

For any estimator sequence restrict to L=.997−(c/d)(θ₁−1/2), with both coordinates in a square of half-width n^(−1/4) around the test point. This is inside the admitted parameter set eventually. Along that submodel the two diagonal information entries converge uniformly to a−c²/d and b by continuity. The product quartic prior of GY has coordinate information 10√n=o(n). Integration by parts as in HP yields liminf n times minimax squared disk risk above 6.29, even with η,S known. The independent self-normalized comparison in HQ stays below 4.14 in the limit. Thus this added internal reference breaks exact null blindness but does not restore an asymptotic advantage for the specified readout. The finite 50000-pair result concerns a bounded uncertainty interval and is consistent with the limit.

OPEN. Can a different readout reduce the radial-visibility cross term while retaining sensitivity to both coordinates? Test a score orthogonal to visibility before spending more trials on null calibration.
