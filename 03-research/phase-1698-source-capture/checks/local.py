from fractions import Fraction as F
def audit(p):
    w=[8-6*p,2*p,8+2*p,2*p]
    b=[2*p,2*p,6*p,2*p]
    dw=[-6,2,2,2]
    db=[2,2,6,2]
    assert sum(w)==16 and sum(b)==12*p
    for x in (-1,F(-1,2),0,F(1,2),1):
        probs=[(u+s*x*v)/32 for u,v in zip(w,b) for s in (-1,1)]
        assert min(probs)>=0 and sum(probs)==1
    h=cross=F(0)
    for u,v,d,e in zip(w,b,dw,db):
        for s in (-1,1):
            h+=(s*v)**2/(32*u)
            cross+=s*v*d/(32*u)
    assert cross==0
    assert h==p/4+p*p/(4*(8-6*p))+9*p*p/(4*(8+2*p))
    assert (h<3*p/5)==(p<1)
    return h
for j in range(1,101):
    audit(F(j,100))
p=F(15,16)
print('H, oracle, loss',audit(p),3*p/5,3*p/5-audit(p))
print('disk MSE upper',16/(50001*p))
