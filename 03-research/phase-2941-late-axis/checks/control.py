from fractions import Fraction as F
from math import factorial
def el(x):
 return sum(F(x)**j/factorial(j) for j in range(100))
R,s,g,a=map(F,['.12','.225','.99','.8'])
N=72500
eps=8*N/el(25)+F(1,10**8)
lo=4/(N*s/(2*(1-R**2))+24/R**2)-4*R**2*eps
def inv(n):
 x=(n+1)*s
 return 1/x+3/x**2
ref=2*inv(5000)
target=2*inv(31250)
bad=2/el((5000*s-900)**2/(2*5000*s))+2/el(31250*s)+1/el(900*(g-a)**2/2)
hi=target*(1/g**2+3*ref/a**4)+R**2*ref/a**2+4*R**2*(bad+eps)
print('immediate lower ppm',int(lo*10**6),'stored upper ppm',int(hi*10**6)+1)
assert hi<lo
extra=8*N*(1/el(20)-1/el(25))*4*R**2
assert hi+extra>lo-extra
assert hi<F(".000335") and lo>F(".000401")
assert F('.708')**2>F(1,2) and (2*F('.98')**2-1)**2<(1+F('.707'))/2
size=16/el(900*(F('.98')*F('.9')-F('.708'))**2/2)+eps
miss=1/el(900*(g-F('.90'))**2/2)+2/el((5000*s-900)**2/(2*5000*s))+eps
print('trusted herald test size and miss upper ppm',int(size*10**6)+1,int(miss*10**6)+1)
assert size<F('.001') and miss<F('.03')
