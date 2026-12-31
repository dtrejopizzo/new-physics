from fractions import Fraction as F
v=F(999,1000)
for m in (10000,15000,20000):
    mse=2*(F(1,m)+F(2,10000)**2)
    cost=12*mse/v
    ideal=F(372845,10**6)-F(106,10000)+cost
    assert ideal<F(25,64)
    total=ideal+F(106,10000)
    print('pilots science upper ppm',4*m,100000-4*m,-int(-total*10**6//1))
    if m>=15000: assert total<F(3,8)
N=100000
for p in (F(1,10**7),F(1,10**6),F(1,10**5),F(1,100)):
    obstruction=max(0,1-2*N*p)**2
    uniform=min(F(1),1/(12*N*p))*F(1,4)
    print('p, normalized regret lower',p,max(obstruction,uniform))
assert (1-2*N*F(1,10**6))**2==F(16,25)
