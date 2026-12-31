from fractions import Fraction as F
for t in (F(1,10),F(1),F(9,4)):
    w=1/t
    for sign in (-1,1):
        # -2 output positions, in X,P,Q,K order
        row=(1,sign*2/w,1,-sign*2/w)
        assert row==(1,sign*2*t,1,-sign*2*t)
        assert row[2]**2*t+row[3]**2/(4*t)==2*t
    assert (2*w*t/2,w*t/2)==(1,F(1,2))
    print(t,2*t)
