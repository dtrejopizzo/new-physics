from fractions import Fraction as F
for m in (2,4,8,16,32):
    def signed(h):
        return sum(F(1 if 2*k>m else -1,1+F(2)**(h-k)) for k in range(1,m+1))
    s=sum(signed(i) for i in range(1,m+1))
    assert abs(s-F(m*m,4))<=2*m
    for d in range(1,33):
        assert max(abs(signed(1-d)),abs(signed(m+d)))<=F(2)**(1-d)
    print(m,"normalized witness",s/(m*m))
