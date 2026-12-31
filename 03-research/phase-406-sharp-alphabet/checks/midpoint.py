from fractions import Fraction as F
for m in [1,2,3,8,16,32]:
    h=F(1,m)
    centers=[(j+F(1,2))*h for j in range(m)]
    knots=[F(0)]+centers+[F(1)]
    mass=[F(0)]*m
    error=F(0)
    for i,(a,b) in enumerate(zip(knots,knots[1:])):
        j,k=max(0,i-1),min(m-1,i)
        mass[j]+=(b-a)/2
        mass[k]+=(b-a)/2
        l,r=centers[j]-a,centers[k]-b
        assert l*r>=0
        error+=(b-a)*(abs(l)+abs(r))/4
    assert mass==[h]*m and error==h*h/8
    for t in centers:
        gap=(1-t)**2/2-h*sum(max(c-t,0) for c in centers)
        assert gap==error
    print(m,'exact scalar half distance',error)
