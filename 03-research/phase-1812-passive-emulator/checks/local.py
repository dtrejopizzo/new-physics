from fractions import Fraction as F
from math import factorial
p=F(314159265358979323846,10**20)
r=F(173205080756887729352,10**20)
def atan(x):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(18))
pi0=16*atan(F(1,5))-4*atan(F(1,239))
assert abs(pi0-p)+20*F(1,5)**37<F(1,10**19)
assert r*r<3<(r+F(1,10**20))**2
def run(l):
    # Basis f+, f-, d+, d- in the local equatorial eigenbasis
    g=p/2
    H=[[p*r,l,g,0],[l,0,0,g],[g,0,0,l],[0,g,l,0]]
    assert max(sum(map(abs,row)) for row in H)<8
    err=F(8**81,factorial(81))+F(1,10**18)
    assert err<F(1,10**17)
    T=F(0)
    for i in range(2):
        v=[F(int(i==j)) for j in range(4)]
        re=[F(0),F(0)]
        im=re.copy()
        for k in range(81):
            for j in range(2):
                (im if k%2 else re)[j]+=(-1)**((k+1)//2)*v[j+2]
            v=[sum(a*b for a,b in zip(row,v))/(k+1) for row in H]
        T+=sum(x*x for x in re+im)
    E=2*err*(2+err)
    def bounds(x,e):
        return int((x-e)*10**14),-(-(x+e)*10**14//1)
    print('drive',l,'trace in 1e-14',bounds(T,E),'distance in 1e-14',bounds(abs(T-1)/3,E/3))
    return T,E
T,E=run(F(1,5))
assert 0<1-T-E<1-T+E<F(161,10**8)
d=(1-T+E)/3
assert 4*100000*d<F(215,1000)
p0=F(1,100)
gap=1-2*p0
den=F(9,10)
# 2 standards of size 25000 and 50000 unknowns
# variance of random difference of standard means <=1/50000
# bounded-increment exponential tail <= exp(-25000*(gap-den)^2)
x=25000*(gap-den)**2
tail=1/sum(x**j/factorial(j) for j in range(50))
risk=(F(1,4*50000)+F(1,4*25000))/den**2+tail
print('four station transcript TV upper ppm',-(-4*100000*d*10**6//1))
print('calibrated parity risk upper ppb',-(-risk*10**9//1))
assert risk<F(19,10**6)
