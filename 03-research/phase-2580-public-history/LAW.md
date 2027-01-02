# Public path flips on the hidden-frequency input
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SB2579](../phase-2579-shared-bath/LAW.md), [HE2574](../phase-2574-hidden-exchange/LAW.md). Reopen the public-mask obstruction on the emitted ensemble rather than a test plus state. The source phases and frequencies are still hidden as specified in HE2574 and FM2577.

## PH2580A · CONDITIONAL · Interface
Keep SB2579 except that both rail-flip bits are disclosed after processing. The receiver obtains the emitted particles, not the final bath or a purification. For the positive result assume at every slot

    W_h = exp(i α_h) V_{parity(h)},

where α_h are fixed real phases, possibly different across slots but independent of the history, and V_0,V_1 are arbitrary bath unitaries. Equivalently the relative unitary of each complementary pair is scalar on the bath. No commutativity, reset or bound on the distance between V_0 and V_1 is required. This is a restriction on a common environment, not a generic shared coupling.

## PH2580B · PROVED · Source-restricted equivalence
Condition on frequencies, flags and masks, averaging the private source phases λ,ξ. By HE2574B each surviving density element joins identical rail words or 10 and 01 in each slot. The two histories therefore have identical parity strings even after fixed flips. Along the two histories the bath operations are identical up to scalar phases, so tracing the bath removes them exactly. On 10 versus 01 only the difference

    Δ_k = α_(10 xor m_k) − α_(01 xor m_k)

remains. Applying diag(1,exp(iΔ_k)) to A at slot k produces precisely this difference and leaves every diagonal intact. No cross-slot factorization of the bath was invoked. This fixed local simulation holds after averaging the frequency process, so the FM2577B comparator bound survives disclosure. A controlled phase on 11 alone, although entangling on general inputs, is covered here. Public masks do not reveal λ.

## PH2580C · PROVED · Dropping the masks entirely
When Δ_k with m_k=00 is constant across both schedules, omit path masks altogether. The constant shifts θ equally on standards and signals, hence cancels on differencing the two angles. This requires no lower bound on G. Delay routing and quadrature choices remain independent as in CB2578. The conditional-vector proof can be applied to the simulated output state since all terminal probabilities agree, including joint probabilities across slots. The conditional contrast factor from the bath is now one. For example V_0=X,V_1=Z on a persistent qubit are noncommuting, with arbitrary constant scalar phases. The bath may store a parity-dependent state without carrying which odd history occurred. If instead phases vary across slots, keep the independent public masks and SB2579's lower bound on G for the joint estimator ignoring the log.

## PH2580D · NUMERICAL · Same banks
With no mask, constant Δ, 128 bands, 50000 pairs, a=.8, copy probability at most .01, s=.98², B|τ|≤.003, BH=200000, binary flags and δ=.2, [controls](experiments/control.txt) give a joint risk below .00201 versus local risk above .00398 by CB2578C and FM2577B. The gain concerns β and still prices matched standards. This instance has a more restrictive interaction than SB2579.

## PH2580E · NO-GO · A parity memory that breaks transpose positivity
Use two independent uniform frequency draws, no informative flags, zero delay, no public flips (or the positive-probability all-zero public branch), and use the full ungated pre-detection state tested by the transpose proof. Start a bath bit at zero. At slot one XOR the parity of the two rails into it. At slot two multiply the bath-one component by exp(iδ x₂), where x₂ is the A rail bit and cos δ=19/20. Then G₁=I and G₂=diag(1,19/20), both above the SB2579 threshold 16/17. Trace the bath. The surviving source histories agree on first parity, so their scalar phase difference is δ times that parity times the second A-bit difference.

Transpose both B inputs. Compress to the four products of matched vectors L_0,L_1 of HE2574C. Remove the signal phases by diagonal conjugation. For row bits x=(x₁,x₂) and column bits y, the pre-transpose histories have A,B bits (x,y) and (y,x). Their first parity is x₁ xor y₁. Thus the compressed entries, multiplied by (4d)², are

    a^(Hamming distance(x,y)) exp(iδ (x₁ xor y₁)(x₂−y₂)).

The common factor follows slotwise from HE2574C since the extra phase is label independent. The matrix is I tensor (I+aX) + aX tensor (I+aXδ), with Xδ having lower-left entry exp(iδ) and upper-right its conjugate. On the first X-negative subspace its least eigenvalue is

    1−a−a sqrt(1+a²−2a cos δ) < 0  at a=.8.

This is an actual negative partial transpose on the emitted banks. The input was a mixture of products across banks. No local simulation or PPT-state score proof of the previous form extends uniformly under the G bound alone. The example embeds by leaving all later slots untouched. With public random masks the distinguishable classical branch suffices for negativity. This does not show a reversal of phase risk or certify nonlocality from the measured port data.

## PH2580F · NUMERICAL · Replay
[Control](checks/control.py) checks all binary history entries symbolically by exponent and the rational determinant and risk bounds. No experimental or priority determination.
