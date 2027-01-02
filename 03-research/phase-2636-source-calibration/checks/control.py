from fractions import Fraction as F
def d(a,b): return a*a/2+b*b*F(3,4)
def response(a,b): return (a+b)**2/8/d(a,b)
for j in range(1,21):
    g=F(1,2**j)
    for a,b in [(2,1),(1,-3),(0,1)]:
        def row(t):
            x,y=1+t*a,t*b
            return d(x,y)*(response(x,y)-F(1,5))
        assert (row(g)-2*row(F(0))+row(-g))/(2*g*g)==d(F(a),F(b))*(response(F(a),F(b))-F(1,5))
assert F(1,8)<F(1,7) and F(1,2)-F(2,7)>F(1,8)
assert F(1,8)-F(1,16)-F(1,32)==F(1,32)
print("60 exact synthetic rows; interpolation margin 1/32 before subpowers")
