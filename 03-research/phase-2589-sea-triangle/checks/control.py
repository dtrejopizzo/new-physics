from fractions import Fraction as F
I=(1,0,0,1)
X=(0,1,1,0)
Z=(1,0,0,-1)
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def word(bits):
    return mul(Z if 0 in bits else I,X if 2 in bits else I)
for p in [F(1,2),F(3,5),F(3,4),F(99,100)]:
    values=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        for t in (0,1):
            extra={3-i-j} if t else set()
            a,b,c,d=word({j}|extra)
            A,B,C,D=mul((a,c,b,d),word({i}|extra))
            values.append((1-p+p*A)*(p+(1-p)*D)-p*(1-p)*B*C)
    assert values==[2*p-1,1-2*p,2*p*(1-p),2*p*(1-p),0,0]
    print(p,*values)
