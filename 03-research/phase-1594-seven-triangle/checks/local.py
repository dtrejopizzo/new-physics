from fractions import Fraction as Q
for i,j,k in [(0,1,2),(0,2,1),(1,2,0)]:
 for h in range(3):
    assert int(h in (i,k))-int(h in (j,k))==int(h==i)-int(h==j)
for x in range(-10,11):
 for y in range(-10,11):
    U=(x,y)
    V=(-y,x)
    assert tuple(x*a-y*b for a,b in zip(U,V))==(x*x+y*y,0)
for sign in (-1,1):
 # integer matrix sqrt(2) times rotation
 a,b,c,d=1,-sign,sign,1
 assert a*a-b*b==c*c-d*d==a*d+b*c==0
 assert Q(a*a,2)+1==Q(3,2)
 assert a*c-b*d==2*sign and 2*a*b==-2*sign
print('pilot coordinates',9,'inverse tests',441,'endpoint rotations',2)
