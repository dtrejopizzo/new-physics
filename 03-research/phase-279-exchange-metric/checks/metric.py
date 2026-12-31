from fractions import Fraction as F
def certify(a,b,c,x,y,g,t):
    D=1/c[1]
    edges=[(a[1]*x,a[1]*y),(b[1]*(x-D),b[1]*y),(F(1),F(0))]
    assert all(u*u+v*v<=1 for u,v in edges)
    for flip in (False,True):
        for j in range(-100,100):
            l,r=F(j,100),F(j+1,100)
            den=1+min(l*l,r*r)
            bounds=[]
            for u,v in edges:
                if flip:u,v=v,u
                bounds.append(min(1,max((u+v*l)**2,(u+v*r)**2)/den))
            i,k,h=sorted(bounds)
            assert (1-i)*(1-k)>=i*k*h
    A=(c[0]*D)**2*(1-g*g)
    B=t*(1+g)/2*((a[0]+b[0])*y)**2
    bound=(A/(1-c[0]*g)+(A+B)/(1+c[1]*g+t/2))/(2+t)
    print('lower weighted trace in millionths',bound*10**6//1)
    return bound
def pair(l,h):return F(l),F(h)
g,t=F('.47'),F('.6')
assert certify(pair('.793','.803'),pair('.727','.737'),pair('.935','.945'),F('.39'),F('1.18'),g,t)>1
assert certify(pair('.7982536','.798254'),pair('.7316516','.731652'),pair('.939889','.939890'),F('.3916'),F('1.1899'),g,t)>F('1.03')
a,A=pair('.7982536','.798254')
b,B=pair('.7316516','.731652')
c,C=pair('.939889','.939890')
d,D=pair('1.063','1.065')
x,X=pair('.39','.394')
y,Y=pair('1.188','1.192')
assert d<1/C<=1/c<D
assert x<(d*d+1/A**2-1/b**2)/(2*D)
assert (D*D+1/a**2-1/B**2)/(2*d)<X
assert y*y<1/A**2-X*X and 1/a**2-x*x<Y*Y
for flip in (False,True):
    for j in range(-100,100):
        l,r=F(j,100),F(j+1,100)
        def bound(us,vs):
            return min(1,max((u+v*z if not flip else v+u*z)**2 for u in us for v in vs for z in (l,r))/(1+min(l*l,r*r)))
        i,k,h=sorted([bound([a*x,A*X],[a*y,A*Y]),bound([B*(x-D),b*(X-d)],[b*y,B*Y]),bound([1],[0])])
        assert (1-i)*(1-k)>=i*k*h
z,Z=2*y*y/3,2*Y*Y/3
assert (D-2*x)*Y*Y/(3*z)<x and 2*X<d
assert Z/(Z+d*d/2)<(b*y)**2
T=1-g*g
assert (T/(1-c*g)+(T+t*(1+g)/2*((a+b)*y)**2)/(1+C*g+t/2))/(2+t)>F('1.03')
print('exact edge metric: all active, trace > 1.03')
