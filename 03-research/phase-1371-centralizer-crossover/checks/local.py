from fractions import Fraction as F
def action(v):
    x,y,z,w=v
    return (y,x,0,0),(0,z,y,0)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
for v,rank in [((0,0,0,1),0),((1,0,0,0),1),((1,2,0,0),2)]:
    x,y=action(v)
    n=dot(v,v)
    def gram(a,b):
        return F(n*dot(a,b)-dot(v,a)*dot(v,b),n*n)
    a,b,c=gram(x,x),gram(x,y),gram(y,y)
    det=a*c-b*b
    assert (2 if det else int(a+c>0))==rank
    print('real ray',v,'rank',rank,'determinant',det)
# For v=(1,0,i,0), C=i(|0><2|-|2><0|).
def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c
i=(0,1)
aa=mul(i,i)
bb=mul((0,-1),(0,-1))
assert aa==bb==(-1,0)
print('complex ray mean slope',-F(aa[0]+bb[0],2))
