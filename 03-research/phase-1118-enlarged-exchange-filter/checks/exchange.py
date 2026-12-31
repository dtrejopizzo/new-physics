from fractions import Fraction as F
from itertools import product
def wedge(a,b):
    return [a[i]*b[j]-a[j]*b[i] for i in range(4) for j in range(i+1,4)]
def add(x,y):
    return [a+b for a,b in zip(x,y)]
def mv(A,x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]
n=0
# Tail, coupled register, clean register, head
for h,c in product((F(0),F(1,2),F(-1,2)),repeat=2):
    A=[[1,c,0,h],[c,4,0,0],[0,0,4,0],[h,0,0,4]]
    y=[0,0,1,0]
    for x in ([1,0,0,0],[0,1,0,0],[1,-2,0,0]):
        for head in (0,1):
            total=[0]*6
            for j in (1,2):
                P=[0,int(j==1),int(j==2),head]
                proj=lambda z:[a*b for a,b in zip(P,z)]
                N=lambda z:[a+F(b,3) for a,b in zip(z,proj(z))]
                op=lambda z:N(mv(A,N(z)))
                total=add(total,add(wedge(op(x),proj(y)),wedge(proj(x),op(y))))
            assert total==wedge([x[0]+c*x[1],c*x[0]+8*x[1],0,h*x[0]*(1+F(head,3))],y)
            n+=1
    s=8-c*c
    assert mv([[1,c],[c,8]],[h+h*c*c/s,-h*c/s])==[h,0]
print(n,"exterior first variations and 9 Schur checks passed")
