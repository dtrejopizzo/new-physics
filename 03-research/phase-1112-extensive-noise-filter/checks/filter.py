from fractions import Fraction as F
for a in [1,2,10,100]:
    for b in [1,3,9,100]:
        alpha=min(a,b)
        z=F(alpha,2*a),F(alpha,a+b),F(alpha,2*b)
        x,y,t=z
        assert x*t>=y*y and (1-x)*(1-t)>=y*y
        assert 2*a*x==(a+b)*y==2*b*t==alpha
for k in range(3,12):
    e=F(1,4**k)
    for lo in (0,e):
        for hi in (F(1,2),F(1)):
            for target in (2*e,3*e):
                s=(target-lo)/(hi-lo)
                assert 0<=s<=F(1,2)
                assert (1-s)*lo+s*hi==target
print("16 Lyapunov contractions and 72 sea equalization checks passed")
