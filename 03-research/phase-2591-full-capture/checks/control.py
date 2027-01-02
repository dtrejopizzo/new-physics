from fractions import Fraction as F
from itertools import product
words=list(product((0,1),repeat=6))
for e in (F(1,10),F(1,2),F(1)):
    w=e*e/2
    counts=[0]*6
    for s in words:
        mass=e**sum(s)*(1-e)**(6-sum(s))
        for z in words:
            q=[s[i]*s[i+1]*(z[i]^z[i+1]) for i in (0,2,4)]
            bits=[all(q),q[0]*q[1]*s[4],q[0]*q[2],q[0]*q[1]*(1-s[4])*(1-2*z[4]),q[0]*q[1]*(s[4]-q[2]),q[0]*q[2]*(1-q[1])]
            for i,t in enumerate(bits):
                counts[i]+=mass*t/64
    assert counts==[w**3,w*w*e,w*w,0,w*w*(e-w),w*w*(1-w)]
    print('eta',e,'triple, hidden, visible',*counts[:3])
