from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(100))
T=F('.0135')
slots=1+2*T+F('.00347')+F('.0034')
g=100000//(4*slots)
N=100000//(1+T)
print(g,N)
D=F('.005')
risk=F(0)
peaks=[]
for n,t,a in [(3*g,F('.03'),F('.38')),(g,F('.1'),F('.22'))]:
    d=t*F('.98')
    H=4/d
    v=F('.2002')/(n*d*d)
    p=F('.2182')/(n*d*d)
    peaks.append(p)
    K=(3-2*a)/(1-a)**2
    risk+=v*(1+2*H/n+K*(3*p+H**2/n**2))+4*tail(a*a/(2*(p+H*a/(3*n))))
risk+=8*peaks[0]*peaks[1]+D**2+4*D*sum(peaks)
upper=risk+4*F(49,10**9)
lower=1/(1+N*F('.00225'))-4*F(50,10**9)
print(1+upper*10**9//1,lower*10**9//1)
assert g==24180 and 4*g==96720 and N==98667
assert 4*g*slots<=100000<4*(g+1)*slots
assert N*(1+T)<=100000<(N+1)*(1+T)
assert 100000**2*F(9,73)**36/219<F(1,10**24)
assert 317**2>100000
assert 6*24*317*F(1,10**12)+6*100000*24*10*F(1,10**18)<F(47,10**9)
assert upper<F('.004415')<F('.985')*F('.004484')<lower
assert upper<F(1,226)-4*F(50,10**9)
print('matched clock and injected electrons: active upper < .004415; passive lower > .004484')
