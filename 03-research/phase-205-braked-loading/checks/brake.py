from fractions import Fraction as F
def expbounds(x):
    t=s=F(1)
    for i in range(1,50):
        t*=x/i
        s+=t
    assert x<50
    return s,s+t*x/(50-x)
a,A,B=F('2.6'),F('7.6'),F('2.85')
b,H,J=F('2.95'),F('8.4'),F('3.15')
assert J/expbounds(a)[0]<F('0.24')
delay=F('0.013')
assert A*(expbounds(a*delay)[0]-1)>F('0.24')
length=F('0.48')-delay
lo,hi=expbounds(a*length)
r=1/hi
P=A*(1-1/lo)
Q=H*(1-1/expbounds(b*F('0.52'))[1])
assert expbounds(a*F('0.48'))[0]>1+Q/B
slope=b*max(H,Q+J)
action=A*A*(length-(1-r)*(3-r)/(2*a))+P**3/(3*slope)
V=b*(H+J)*Q/(4*F('3.14')**2)
temp=F('6.26')
M=38
p=1/expbounds(action)[0]+1/expbounds(M/temp)[0]+V/(20*temp**2)+V/(2*M*M)
print('peak upper per ns',-(-Q**2//1),'slew upper',-(-slope//1),'action lower thousandths',action*1000//1)
print('defect upper ppm',-(-p*10**6//1))
assert p<F('0.013')
bad=2*((1+F('0.013'))**40/2)**250
assert bad<F(1,10**15)
assert (F('0.00634')+F('0.00000004'))**2<F('0.000041')
assert 1/expbounds(F('10.125'))[0]<F('0.00634')**2
