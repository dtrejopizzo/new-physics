from fractions import Fraction as F
from math import factorial
n=0
for d in range(1,33):
    for w in range(d+1):
        for v in range(w,d+1):
            for u in range(v,d+1):
                t=d-u-v-w
                if t<u: continue
                sigma=2*F(t+u,d)-1
                assert sigma==max(abs(2*F(t+i,d)-1) for i in (u,v,w))
                c=(1-sigma)/4
                assert F(v,d)>=c and F(t,d)>=c
                n+=1
lower=sum(F(50**j,factorial(j)) for j in range(100))
assert F(10000004,2)/lower<F(1,10**12)
assert F(2072,100)**2>429 and F(3588,100)**2>1287
risk=(F(2072+3588+150,100))**2*16/95000+F(4,10**6)
assert risk<F(58,100)
print(n,'Pauli grids; finite risk below',1+int(risk*10**6),'millionths')
