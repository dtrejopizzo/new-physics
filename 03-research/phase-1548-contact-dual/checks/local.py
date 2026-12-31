from fractions import Fraction as F
# Ramp profile w=x^k, unit length and slew
for k in range(1,101):
    B=F(k*k,2*k-1)-F(k*k,2*k)
    W=F(1,2*k)
    assert B>=W and (B==W)==(k==1)
# central support length 2*l+p with plateau height D*l
for j in range(1,51):
    l=F(j,100)
    p=1-2*l
    D=F(7,3)
    H=D*l
    assert H*p+2*D*(l*l/2)==H*(1-l)
print("100 ramp powers, equality only at 1; 50 contact budgets including triangle")
