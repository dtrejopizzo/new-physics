from fractions import Fraction as F
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def mul(t,x):return tuple(t*a for a in x)
def mat(B,x):return tuple(dot(row,x) for row in B)
def sq(x):return dot(x,x)
def test(B,b,c,e):
    # local graph tangent = B times normal, norm bounded by two
    a,d=mat(B,b),mat(B,c)
    beta=dot(b,c)/sq(b)
    w,m=sub(c,mul(beta,b)),sub(d,mul(beta,a))
    assert m==mat(B,w) and sq(m)<=4*sq(w)
    def correction(t,z):
        v=dot(b,z)/sq(b)
        return sub(sub(t,mul(v,a)),mul(dot(w,sub(z,mul(v,b)))/(sq(w)+e*e),m))
    assert sq(correction(a,b))==0 and sq(correction(d,c))<=e*e
count=0
for i in range(1,9):
    e=F(1,2**i)
    for j in range(13):
        for u in range(-4,5):
            b=(F(1),F(1,2))
            w=mul(F(1,2**j) if j else F(0),(-b[1],b[0]))
            c=sub(mul(F(u,4),b),w)
            test(((F(1),F(-1,2)),(F(u,4),F(1,2))),b,c,e)
            count+=1
print('pivot and transverse identities',count)
