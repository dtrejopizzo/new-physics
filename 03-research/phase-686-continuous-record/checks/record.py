from fractions import Fraction as F
u=F(49,50)
c=F(43,125)*u**3
axes=[(0,25),(0,-25),(24,0),(-24,0),(15,20),(-15,20),(15,-20),(-15,-20)]
D=10**14
def back(v,l,r,x,z):
    # Common positive scale D*25*2500.
    out=[[0]*4 for _ in range(len(v)+1)]
    for j,(e,p,h,k) in enumerate(v):
        for i,s in ((j,l),(j+1,r)):
            a=out[i]
            a[0]+=62500*((D-s)*e+s*p)+2401*s*(x*h+z*k)
            a[1]+=62500*(s*e+(D-s)*p)
            a[2]+=2450*(s*x*e+25*(D-s)*h)
            a[3]+=2450*(s*z*e+25*(D-s)*k)
    return out
def exclude(l,r,t):
    a=c.numerator*t.denominator
    b=c.denominator*t.numerator*D**2
    todo=[[(a*l*l-b,-b,0,0),(2*(a*l*r-b),-2*b,0,0),(a*r*r-b,-b,0,0)]]
    nodes=depth=0
    while todo:
        v=todo.pop()
        nodes+=1
        depth=max(depth,len(v)-3)
        if all(e<=0 and p<=0 and (2500*p)**2>=2401**2*(h*h+k*k) for e,p,h,k in v):continue
        assert len(v)<40 and all(e+p<=0 for e,p,h,k in v)
        todo.extend(back(v,l,r,x,z) for x,z in axes)
    print(l,r,t,nodes,depth)
assert c*F('.878')**2<F(1,4)
exclude(878*D//1000,91916935176597,F(1,4))
exclude(92*D//100,92*D//100,F('.250695'))
delta=F(695,10**6)
assert F(1,4)/F('.344')*F(1,5)/4>F('.036')
assert (1+delta**2/F('.036'))**50000<F('1.4')**2
print('100000 emissions: power < .0014 at size 1e-6')
