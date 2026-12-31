from fractions import Fraction as F
count=0
for i in range(1,16):
    for j in range(i+1,17):
        f1,f0=F(i,17),F(j,17)
        for k in range(1,10):
            g1,g0=F(k,12),F(k+1,12)
            a0,a1=(1+g0)/2,(1+g1)/2
            q0,q1=a0/(a0+a1),a1/(a0+a1)
            assert q1<F(1,2) and q0==F(1,2)+(F(1,2)-q1)
            assert q0*a1==q1*a0
            gap=(f1*g1+f0*g0)/(f0+f1)-(g0+g1)/2
            assert gap==(f0-f1)*(g0-g1)/(2*(f0+f1))>0
            assert F(1,2)*F(1,2)+(F(1,2)-q1)*F(1,2)==q0/2
            count+=1
assert 16*10**4==160000 and 4*8<7**2
print(count,'flag transfers, center weights and product witness identities passed')
