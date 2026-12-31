from fractions import Fraction as F
# Complex arithmetic over Q(i) for the instantaneous inverse drive
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def star(a): return a[0],-a[1]
def scale(t,a): return t*a[0],t*a[1]
def norm(a): return mul(a,star(a))[0]
def div(a,b): return scale(1/norm(b),mul(a,star(b)))
count=0
for i in range(1,21):
    for j in range(-10,11):
        for k in range(1,11):
            gamma=F(k,5)
            x=F(4,5),F(i,100)
            y=F(j,50),F(k,100)
            dy=F(k-i,30),F(j,40)
            u=div(add(dy,scale(gamma,y)),x)
            dx=scale(-1,mul(star(u),y))
            assert add(mul(u,x),scale(-gamma,y))==dy
            assert mul(star(x),dx)==scale(-1,mul(star(add(dy,scale(gamma,y))),y))
            assert mul(star(x),dx)[0]+mul(star(y),dy)[0]==-gamma*norm(y)
            assert norm(div((-gamma,F(j)),(gamma,F(j))))==1
            count+=1
print(count,'exact inverse-drive, flux and idle-phase identities')
