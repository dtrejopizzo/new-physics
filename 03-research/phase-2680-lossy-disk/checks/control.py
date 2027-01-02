from fractions import Fraction as F
b=F(1,10)
n,m=90900,9100
def risk(dlo,dhi):
    g=dlo**2*F(999599,10**6)*F(98,100)*F(19999,20000)
    # exact common upper bound for the reference RMS
    r=F(234,10000)
    assert r*r>=F(4,m)+(dhi**2/100)**2
    return (F(4,n)+b*b*(r+dhi**2/50)**2)/g**2
def passive(dhi,ml,mh,dlo):
    def bound(t):
        a=F(1,12)-t/6
        q=ml**2-dhi**2*a
        u=(1-mh)**2-dhi**2*a
        v=ml*(1-mh)+dlo**2*a
        assert min(q,u,v)>0
        return dhi**4/36*(1/q+1/u+2/v)
    return 4/(2400+(n+m)*max(bound(-b),bound(b)))
worst=0
for i in range(400,500):
    for j in range(20):
        el,eh=F(i,500),F(i+1,500)
        pl,ph=F(j,500),F(j+1,500)
        dl,dh=el*(1-2*ph),eh*(1-2*pl)
        ml,mh=el/2+pl*(1-el),eh/2+ph*(1-eh)
        U=risk(dl,dh)
        L=passive(dh,ml,mh,dl)
        worst=max(worst,U/L)
print('worst cell ratio',worst)
d=F(92,125)
s=F(51,125)
print('matched 80/4',risk(d,d),passive(d,s,s,d))
assert worst<F(96,100)
assert risk(d,d)<F(198,10**6) and passive(d,s,s,d)>F(223,10**6)
assert risk(d,d)/passive(d,s,s,d)<F(89,100)
t=F(1,4)
assert t**4/(1-(1-t)**4)<t**2/6
print('2000 cells below 0.96; 80/4 ratio below 0.89; quarter-transmission parity fails')
g=d**2*F(999599,10**6)*F(98,100)*F(19999,20000)
assert F(29,1000)**2>=F(4,m)+F(2,100)**2
global_upper=(F(4,n)+b*b*F(39,1000)**2)/g**2
assert global_upper/passive(d,s,s,d)<F(95,100)
print('unknown detector joint minimax ratio below 0.95',global_upper/passive(d,s,s,d))
