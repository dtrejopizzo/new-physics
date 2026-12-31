from fractions import Fraction as Q
def wedge(x,y):
    return [a*y[j]-x[j]*y[i] for i,a in enumerate(x) for j,b in enumerate(y) if i<j]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def plus(x,y):
    return [a+b for a,b in zip(x,y)]
def scale(t,x):
    return [t*a for a in x]
for d in (4,11,32,97):
    f=[[Q(a,10*d) for a in row] for row in
       [[5,0,1,1],[0,6,1,-1],[1,1,4,0],[1,-1,0,4]]]
    def F(x):
        return [dot(row,x) for row in f]
    b,h=[plus(u,F(u)) for u in ([1,0,0,0],[0,1,0,0])]
    x=[-b[2]/b[0],-h[2]/h[1],1,0]
    y=[1,-h[3]/h[1],0,1]
    def upd(u,i,v):
        return scale(dot(u,v)/(4-u[i]),u)
    def L(v):
        return plus(F(v),upd(b,0,v))
    def Z(v):
        return plus(L(v),upd(h,1,v))
    assert wedge(Z(x),Z(y))==wedge(F(x),L(y))
    assert wedge(F(x),F(y))!=wedge(F(x),L(y))
    assert wedge(x,y)==scale(-1,wedge(y,x))
    print(d,'exact column and exchange control OK')
