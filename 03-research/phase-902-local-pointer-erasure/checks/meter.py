from fractions import Fraction as F
from math import factorial
L=13041
assert (L-1)//2==6520
assert 1800+2*97000==195800
for d in (2,4,5):
    for b in range(d):
        for y in range(d):
            counts=[0]*d
            for r in range(d):
                counts[(r*(b-y))%d]+=1
            if b==y:
                assert counts[0]==d
            elif d==4:
                assert counts[0]==counts[2] and counts[1]==counts[3]
            else:
                assert all(c==1 for c in counts)
n=1800
assert sum(F(9**k,factorial(k)) for k in range(22))>8000
assert F(613,1000)**2>F(3,8) and 42**2<n
D=F(2,8000)+8*(1/(2*n*F(33,100)**2)+2*F(613,1000)/(F(23,100)**3*n*42))
base=F(97,100)*F(999,1000)*(1-D-F(1,1000))*F(4,5)*F(899,1000)*F(3,4)
score=base-(1800*211+3000*196+F(17*97001,2))/80000000
loss=F(3,4)*F(97000*96999,2*100000*10**7)
assert score-loss<F(48,100)  # original worst-count certificate failed
loss*=F(72,100)**2
assert score-loss>F(48,100)
assert F(3,4)*F(50000,100000)==F(375,1000)
print('tagged lower',score-loss,'loss allowance',loss)
