from fractions import Fraction as F
N=50000
mismatch=F('.02')
spatial=F('.000060')*42
miss=(spatial+mismatch)**2
L=1-F('.89')**6
m=N*L*(1-miss)
bias=F('.003080')+2*miss
risk=2*(1/m+3/m**2+F('1e-10')+bias*bias)
effective=F('.12')+F('.02')+40*12*F('.00001')
floor=4/(2*N*effective*(1+1/(1-2*F('.2')**2))+2*F(22,7)**2/F('.2')**2)
for x in [miss,L,m/N,bias,risk,floor]:
    print(x*10**9//1,x*10**9//1+1)
assert (1-m/N)**40<F('1e-10')
assert risk<F('.000116') and floor>F('.000129')
