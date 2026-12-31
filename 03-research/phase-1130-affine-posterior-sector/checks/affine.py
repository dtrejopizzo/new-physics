from fractions import Fraction as F
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def add(a,b,t=1):
    return [[x+t*y for x,y in zip(r,s)] for r,s in zip(a,b)]
def tr(a):
    return a[0][0]+a[1][1]
w=[[3,0],[0,2]]
a=[[1,F(1,2)],[F(1,2),1]]
x=[[2*a[i][j]/F(w[i][i]+w[j][j]) for j in range(2)] for i in range(2)]
assert mul(w,a)!=mul(a,w)
assert add(mul(w,x),mul(x,w))==add(a,a)
for r in (F(0),F(1,3),F(1)):
    e=[[r,0],[0,r]]
    y=add(e,x,-1)
    loss=tr(mul(w,mul(y,y)))
    assert loss==tr(mul(w,mul(x,x)))-2*r*tr(a)+r*r*tr(w)
    print(r,loss)
