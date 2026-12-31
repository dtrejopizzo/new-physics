from fractions import Fraction as F
P=F(22,7)
assert (1-P*P/96)**2/2>F(2,5)
# Conditional pair inequality for x(u)=(u,u^2) on the quarter grid
from itertools import product
for u,v in product([F(i,4) for i in range(5)],repeat=2):
    for a,b,c,d in product([F(0),F(1,2)],repeat=4):
        # G=H=2, alpha=6, L=8
        delta=8*(u-v)+a+2*u*b-c-2*v*d
        lhs=(u-v)*(a-c)+(u*u-v*v)*(b-d)
        assert lhs<=delta**2/24
print('chart pair inequalities',25*81)
for M in [16,64,256]:
    B=F(3,160*M*M)
    # D=2 bands
    g=4*P
    h=8*P**2
    U=(g*(P/2+F(1,2))+h/F(2))/(2*(M-2)**2)
    print(M,'lower and upper billionths',int(B*10**9),-(-U*10**9//1))
