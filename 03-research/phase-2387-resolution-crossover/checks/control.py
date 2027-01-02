from fractions import Fraction as F
assert 4*(F(1,2500)+F(1,10000))*F(22,7)**2<F(1,20)
for k in range(1,11):
    v=F(1,2**k)
    for d,j in [(v*v,2),(v,5),(F(1,8),8)]:
        cost=v**-2*max(1,(d/v**2)**3)
        if d==F(1,8) and j==8:
            if v*v<=d: assert cost==d**3*v**-8
        else: assert cost==v**-j
    for j in range(2,102):
        y=F(j,1)+v
        assert y/2<=2*(y//2)<=y
print("arc conversion and square scaling checks passed")
