"""Exact enclosures for the third analyzer, with no external packages."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from pathlib import Path
from runpy import run_path


def check(ok):
    if not ok:
        raise ArithmeticError("third analyzer")


path = Path(__file__).with_name("recovery.py")
check(sha256(path.read_bytes()).hexdigest() ==
      "78dd2450c105ac2236354951bd90a6c6090fcb704f60547afa74002bf731ada9")
with redirect_stdout(StringIO()):
    base = run_path(str(path))
mul = base["mul"]
m = mul(base["P"], base["Q"])
mm = mul(m, m)
a = sum(m[i][i] for i in range(4))
b = sum(mm[i][i] for i in range(4))
# Approximate projectors are spectral functions with values in [-e,1+e].
e = F(".000001")
err = e*(2+e)
check(abs(a-F(".62043"))+4*err < F(".00002"))
check(abs(b-F(".25560"))+4*err*(2+err) < F(".00003"))
al, ah, bl, bh = map(F, [".62041", ".62045", ".25557", ".25563"])
lo, hi = F(".355"), F(".356")
check(lo**2 < 2*bl-ah**2 and 2*bh-al**2 < hi**2)
check(F(".132") < (al-hi)/2 < (ah-lo)/2 < F(".133"))
check(F(".487") < (al+lo)/2 < (ah+hi)/2 < F(".489"))
check(2*lo > F(".70") and 2*(1-F(".489")) > 1)
check(16*F(".132")*(1-F(".132")) > 1)
print("principal cosines squared in (.132,.133), (.487,.489), spectral gap > .70")
# Fixed flagged filter and signed word test.
check(5*F(".447")**2 < 1)
loss = F(".19")*(1+F(".447"))/2
check(4-loss < F("3.863"))
check(F("1.415")**2 > 2)
bias = 8*2*F("1.415")*F("1.25")*F(".0001")
cut, margin = F("3.924"), F(".056")
check(4-loss+bias+margin < cut < 8*F(".998")-4-bias-margin)
n = 200000
exponent = 2*n*margin**2/100
term = total = F(1)
for i in range(1, 60):
    term *= exponent/i
    total += term
check(1/total < F(".000004"))
print("filter < 3.863, control 3.984, cut 3.924, one-sided error < .000004 at", 8*n)
print("PASS")
