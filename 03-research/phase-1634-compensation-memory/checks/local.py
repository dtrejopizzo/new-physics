from fractions import Fraction as F
N=100000
delta=F(1,1250)
eta=F(999,1000)
a=1-delta
b=F(1,64)**8+F(1,2**64)
assert b<F(4,10**15)
for t in (F(11,100),F(9,10),F(95,100),F(98,100)):
    x=t*delta/a
    d=eta-t/a
    nu=x*b
    assert 0<nu<d
    beta=((t+nu)*(1-nu)+(1-t-nu)*nu)**8
    cost=4*N*nu/d
    print(t,"mean electrons x1e15 ceil",-(-cost*10**15//1),"risk x1e9 ceil",-(-1920*beta*10**9//(25000*t**16)))
print("memory",4*(N//2-5),4*N)
# Partial fractions with 2*pi as unit. D=(z)(z^2+1)(z^2+4).
for z in (F(1,7),F(2),F(5,3)):
    assert 3/z-4*z/(z*z+1)+z/(z*z+4)==12/(z*(z*z+1)*(z*z+4))
# Hankel sign witness on rational atomic proxy, sign changes at 1/3 and 2/3.
for j in range(1,9):
    q=F(j,10)
    w=(3*q-1)*(3*q-2)
    assert w*(q-F(1,3))*(q-F(2,3))>0
print("transform and sign witness OK")
