# Checks

Proof audit by hand. Read the curvature proof first. Check the scalar integral and tracial and commuting controls separately.

E–G use analytic controls. For a completely erased sign the full norm and root curvature both equal one. For a measured Pauli X the forced decoder determinant is −1/36. Check also that the rotation expands without moving P through T.

Run python3 -I -S -B hybrid.py from this folder for the rational brackets in EC1828I. The input densities are specified in the proof.

J–M analytical checks. Verify the modular reflection by replacing λ with its reciprocal, the tracial case w(1)=1 and the rare atom entropy sandwich in L. No numerical extrapolation.

Run python3 -I -S -B envelope.py for EC1828P. It certifies an affine minorant by interval subdivision and an attainable two-mode upper bound.

Run python3 -I -S -B fixed.py for EC1828S. It certifies the fixed-generator comparison, conditional on the analytic proof.

Run python3 -I -S -B separable.py to check the rational bounds for U–W.

[Analytic rotation control](../RECOVERY-AUDIT.md) uses a rational geometric tail for log 2 and the beta integral. No numerical optimizer.

After AC run python3 -I -S -B checks/rotations.py from this phase. Exact rational unit tests, no random input.

AD is analytic. Expand the two-dimensional determinant, test its endpoints and check the binary projection normalization in [the proof](../CLASSICAL-LABEL.md).

AE–AF are analytic. Check the tracial Pauli limit, transverse example and equality on disjoint sectors in [full access](../FULL-ACCESS.md).

After AG–AH run python3 -I -S -B checks/factor.py from this phase. Rational simplex report identities and transverse decomposition only. Global positivity uses the analytic argument.

AI: python3 -I -S -B checks/polygon.py from this phase tests rational circle identities and the ideal four-point commutator. The Poisson bound and global optimization are analytic.

AJ–AL are analytic. Check the square completion, posterior dilation and second/fourth moment comparison in [weighted gap](../WEIGHTED-GAP.md). No new numerical certificate.

AM–AN: run python3 -I -S -B checks/energy.py from this phase. Rational feasibility margin and sample parameter identities only. The asymptotic proof is analytic.

AO–AP: python3 -I -S -B checks/deficit.py from the phase. Rational synthetic D values test the linear system and bare energies only. The physical pencil and asymptotic rate are proved analytically.

AQ–AR: run python3 -I -S -B checks/fractional.py from this phase. Rational tests for posterior and loss identities, not a search over contact frequencies.
