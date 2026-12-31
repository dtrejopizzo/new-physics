from fractions import Fraction as F
for k in range(1,101):
    t=F(1,k)
    v=(1+t*t)/(4*t)
    N=v-F(1,2)
    r=N/(N+1)
    lo=t/2
    hi=v/(N+1)
    assert (1+t*t)/2-2*t*v==0
    assert lo*(2*v-lo)==F(1,4)
    assert hi==2*v-(1+r)**2*(N+1)/2
    assert hi==2*v*(1-hi)**2+hi**2
    assert (lo==hi)==(k==1) and lo<=hi
    if k in (1,2,3,10,100): print('variance, lower, upper',v,lo,hi)
# Number-state preparation determinants
for n in range(1,51):
    v=F(2*n+1,2)
    assert v*v-F(1,4)==n*(n+1)
    assert v-F(1,4)/v>0
print('100 rational endpoint identities, 50 number-state determinants')
