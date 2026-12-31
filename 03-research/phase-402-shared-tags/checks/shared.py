from fractions import Fraction as F
# s=diag(3,1)/4, r=[[2,1],[1,2]]/4, K=4
r=[[F(1,2),F(1,4)],[F(1,4),F(1,2)]]
s=[F(3,4),F(1,4)]
def score(t):
    rows=[]
    for i,a in enumerate(s):
        b=a+t/2
        c=t/4
        u,v=r[i]
        x,y=(b*u-c*v)/(b*b-c*c),(b*v-c*u)/(b*b-c*c)
        assert b*x+c*y==u and c*x+b*y==v
        rows.append([x,y])
    return rows
X,Y=score(F(1)),score(F(4))
w=2*sum(X[0][j]*Y[1][j]-Y[0][j]*X[1][j] for j in range(2))
# minimum eigenvalue >=1/20 for both average states
assert w!=0
print('top commutator entry',w,'mean excess lower',w*w/320)
