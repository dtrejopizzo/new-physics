from fractions import Fraction as F
d=F(1,25000)
k=(1-d)**2
t=F(1,4)
lo=t*t*((1-4*d)/6)**2/(F(1,6)+2*d)
q=t*t/6
hi=q*q*(1/q+2/(t/2-q)+1/(1-t+q))
down=t*t*k*k/(2-t)**2
assert t**4<lo<=hi<down
print('paired upstream < passive optimum < paired downstream at 1/4')
print('placement factor',1/(t*t*(2-t)**2))
count=0
for i in range(1,41):
    for j in range(i,41):
        t,h=F(i,40),F(j,40)
        a=t*t*k/4
        m=h/2
        p=[(1-m)**2,m*(1-m),m*(1-m),m*m]
        signs=[1,-1,-1,1]
        assert sum(p)==1 and min(p)>=a
        info=sum(a*a/x for x in p)
        assert info==t**4*k*k/(h*h*(2-h)**2)
        parity=16*a*a/(1-(1-h)**4)
        assert info/parity==(1+(1-h)**2)/(1-(1-h)**2)
        assert p[0]+p[3]==(1+(1-h)**2)/2
        w=[m*m,-m*(1-m),-m*(1-m),(1-m)**2]
        assert sum(x*y for x,y in zip(p,w))==0
        assert sum(x*y for x,y in zip(signs,w))==1
        assert sum(x*y*y for x,y in zip(p,w))==a*a/info
        count+=1
print(count,'exact transmission pairs OK')
