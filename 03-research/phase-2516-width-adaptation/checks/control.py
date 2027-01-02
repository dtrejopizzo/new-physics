from fractions import Fraction as F
for k in range(2,101):
    e=F(1,k)
    p,l=e**2,e**3
    def moment(n):
        return p*((1-p)*l)**n+(1-p)*(-p*l)**n
    assert moment(1)==0 and moment(2)==p*(1-p)*l*l
    assert moment(3)==p*(1-p)*(1-2*p)*l**3
    assert moment(4)<=p*l**4
    assert e**4*(p*l**4)**2==e**32
    assert e**8*(p*l**3)**2==e**30
    assert moment(2)**3<=e**24
count=0
for u in range(21):
    for v in range(21):
        for t in range(21):
            for sep in (abs(u-v),u+v):
                out=u if sep<=t else v
                assert out<=t+v and out*out<=u*u+v*v*(2*v>t)
                count+=1
print('Moment grids',99,'selection inequalities',count)
