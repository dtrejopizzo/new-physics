from fractions import Fraction as F
for i in range(21):
    a=F(i,20)
    c,v=(1-a*a)/(1+a*a),2*a/(1+a*a)
    u=v*v
    x,y=(v,c,0),(0,c,v)
    for j in range(21):
        l=F(j,20)
        def E(m,n):
            return (x[m]*x[n]+y[m]*y[n]+l*(x[m]*y[n]+y[m]*x[n]))/4
        assert E(0,2)==l*u/4 and E(0,0)==E(2,2)==u/4
        assert E(1,1)==c*c*(1+l)/2
        assert sum(E(k,k) for k in range(3))<=1
        assert (l<=F(1,2) and 1-l>=F(1,2)) or l<=2*l*l
for i in range(101):
    a=F(i,560)
    assert (F(1,12)-a/3>=F(1,14))==(i<=20)
    assert (F(1,12)-a/3<=F(1,16))==(i>=35)
print("441 effect and floor cases, 101 exponent checks passed")
