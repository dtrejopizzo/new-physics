from fractions import Fraction as F
# Exact log brackets by x <= -log(1-x) <= x/(1-x).
for s in (F(1,2),F(9,10),1-F(1,10**16)):
    eps=1-s
    # alpha^2=eps so scaled action tends to 1.
    for nu in (10,100,1000):
        b=eps/nu**2
        assert s+b<1
        assert 1<=nu**2*b/(eps-b)<=F(100,99)
        # terminal defect determinant for extra writer power b only
        assert (s+b-s*s)*s-s*s*eps==b*s
        # Graph defect: source-only leakage in the orthogonal earlier slot
        assert b/(1+eps)<=b/eps
    print('transfer',s,'scaled action at 1000 between 1 and',F(10**6,10**6-1))
