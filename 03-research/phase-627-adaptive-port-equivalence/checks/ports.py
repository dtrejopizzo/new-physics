from fractions import Fraction as F
l=F(7,93312)
eta=F(19,20)
d=eta*(1-l)
assert l*(1-d)<F(2,1000)**2
assert d-F(4,1000)>F(945,1000)
x=F(7,40)
assert (x-x**3/6)**2>F(3,100)
lo=F(3,100)
hi=F(9,64)
single=d*(1-hi)/(1-d*hi)/(1+l/(d*lo))
x=F(1,5)
bad=8/(8000*d*d*(x-x**3/6)**2)
full=F(8,100)*F(767,1000)+F(92,100)*(1-bad)*single
assert full>F(89,100)
print('adaptive fraction > 89/100, matched two-port > 945/1000')
for u,v in [(F(1,2),F(1,10)),(F(9,10),F(1,2))]:
    a=u*(1-v)
    b=v*(1-u)
    assert a==9*b
    root=3*b
    H=a+b-2*root
    for k in range(1,100):
        p=F(k,100)
        assert H*p*(1-p)-(p-v)*(u-p)==(1-H)*p*p+(H-v-u)*p+v*u
    p=(v+u-H)/(2*(1-H))
    assert H*p*(1-p)==(p-v)*(u-p)
    print('endpoints',v,u,'optimum',H,'click',p)
