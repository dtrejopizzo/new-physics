from fractions import Fraction as F
from itertools import product
B=(-1,1)
def fisher(rows):
    assert sum(p for p,d in rows)==1 and sum(d for p,d in rows)==0
    return sum(d*d/p for p,d in rows)
count=0
for t,p in product([F(0),F(1,8),F(-1,5),F(2,5)],[F(1,2),F(3,4),F(1)]):
    bell=prod=F(0)
    for a,b in product((0,1),repeat=2):
        w=(1-p if a else p)*(1-p if b else p)
        x,y=F(1-a),F(1-b)
        h=F((a==b)*(1-2*a))
        bell+=w*fisher([((1+h*i*j*t*t)/4,h*i*j*t/2) for i,j in product(B,repeat=2)])
        prod+=w*fisher([((1+i*x*t)*(1+j*y*t)/4,(i*x+j*y+2*i*j*x*y*t)/4) for i,j in product(B,repeat=2)])
    assert prod==2*p/(1-t*t)>bell
    assert bell==(p*p+(1-p)**2)*4*t*t/(1-t**4)
    for v in [F(1,2),F(3,4),F(1)]:
        assert (v*v/(1-v*v*t*t)>prod/2)==(v*v>p/(1-(1-p)*t*t))
    count+=1
print(count,'two-hit cases;',count*3,'storage comparisons')
