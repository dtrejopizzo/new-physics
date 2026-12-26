"""Rational comparisons for UG6. Fixed LR3 data and LR4, LF4, US1 bounds."""
from fractions import Fraction as F

# No inputs. Printed complex components, with one modulus error per element.
r = F(".001")
m = F(".004")
alpha = F(".000029")
err = F(".000001")
budget = F(".0005")
data = [
    ("T", ".6187995591", ".0000129158", ".0000051798", ".0000151"),
    ("X", ".5636257258", "-.0000063426", ".0000882839", ".000090"),
]
# sqrt(1-m^2) >= 1-m^2, so a rational comparison suffices.
z = []
delta = F(".5635")
for label, qs, xs, ys, bound in data:
    q, x, y, cap = map(F, (qs, xs, ys, bound))
    margin = cap * (1 - m*m) - m*alpha - err
    assert margin > 0 and (x*x + y*y) < margin*margin
    assert x*x + y*y > (err + m*alpha)**2
    # |<f,Qg>| <= cap + m*alpha follows from g=m f + sqrt(1-|m|²) h.
    assert q - err - 2*m*(cap + m*alpha) - alpha > delta
    print(label, "orthogonalized modulus in (0," + bound + "), contrast > .5635")
    z.append(cap)
gamma = F(".000092")
assert z[0]**2 + z[1]**2 + 2*r*z[0]*z[1] < gamma**2 * (1-r*r)
print("projected norm gamma < .000092")
for eps, general, fixed in [(F(0), 131, 14000), (budget, 21, 2170)]:
    a = alpha + eps
    assert 2*(F(1, 4) - a - eps)*(1-r) > general**2 * (a + eps)
    # The nominal minimum rejection is > delta. Its contrast can lose 2 eps.
    assert 1 - delta + eps <= F(".437")
    assert delta - 2*eps > fixed * F(".437") * (gamma + eps)
    print("slack", eps, "monitor-only K >", general, "fixed-receiver neighborhood K >", fixed)
