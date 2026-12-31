from fractions import Fraction as F
def atan(q,n):
    return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
lo,hi=F(314,100),F(22,7)
assert lo<16*atan(5,6)-4*atan(239,5)<16*atan(5,5)-4*atan(239,6)<hi
assert 3*lo**2/4>7 and 63*lo>196 and 4/hi**3>F(35,100)**2
assert 1-F(1,175)>F(99,100)**2 and F(1,175)<F(8,100)**2
assert (F(99,100)*F(35,100)-F(8,100))**2/2-F(1,4900)>F(1,32)
assert F(37,25)*hi**2<16
tv2=100000*F(35,4)/4900**2
assert tv2<F(1,25)
risk2=F(4,25)*F(21,25)*F(16,25)
assert risk2>F(29,100)**2
print('TV squared upper',tv2,'risk squared lower',risk2)
for d in [F(1,2),F(1,101)]:
    for x,y in [(1,2),(-3,4),(0,5)]:
        assert ((x+d*y)**2+(x-d*y)**2-2*x*x)/(2*d*d)==y*y
print('polarization exact')
def moment(j):
    return F(2,j+1) if j%2==0 else F(0)
for m in range(1,17):
    G=[[moment(i+j)-moment(i+j+2)-F(1,8*64**m)*moment(i+j) for j in range(m)] for i in range(m)]
    for k in range(m):
        assert G[k][k]>0
        for i in range(k+1,m):
            for j in range(k+1,m):
                G[i][j]-=G[i][k]*G[k][j]/G[k][k]
print('weighted Gram lower bound m=1..16')
