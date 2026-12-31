from fractions import Fraction as F
from math import isqrt
p0,p1=F('3.14159'),F('3.14160')
w=F('.004')
R=[F(1,12)-1/(2*p*p) for p in (p0,p1)]
D=F(1,192)
def upper(m,k):
    return F(10**12,isqrt(m**k*10**24))
rows=[0]*12
joint=F(0)
for i in range(12):
    for j in range(i):
        m=(i//2-j//2)**2+(i%2-j%2)**2
        lin=(R[1]-D)*w*w*upper(m,3)/2+F(3,8)*w**4*upper(m,5)
        rows[i]+=lin
        rows[j]+=lin
        joint+=F(9,4)*(R[1]-D)**2*w**4*upper(m,5)+F(5,4)*w**6*upper(m,7)
assert max(rows)<F(1,240000)
assert F(9,4)*(R[0]-D)**2*w**4>F(5,4)*w**6
tv=100000*12*joint/2
lower=F('.000112')-F('.32')*tv
miss=(F('.00252')+F('.000702')+F('.000060')/2)**2
m=50000*(1-F('.89')**6)*(1-miss)
risk=2*(1/m+3/m**2+F('1e-10')+(F('.003080')+2*miss)**2)+4*tv
for x in [max(rows),joint,tv,lower,risk]:
    print(x*10**14//1,x*10**14//1+1)
one=tv/100000
p=m/50000-one
bias=F('.003080')+2*miss+2*one/p
active=2*(1/(50000*p)+3/(50000*p)**2+F('1e-10')+bias*bias)
shift=w*w/4-4*F(3,8)*(2*w)**4
assert shift>F('.00000399')
assert lower>F('.000110') and active<F('.000101') and p>F('.5')
for x in [p,bias,active,shift]:
    print(x*10**14//1,x*10**14//1+1)
