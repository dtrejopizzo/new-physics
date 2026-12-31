from fractions import Fraction as Q
p=Q(1,4)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def add(*vs):
    return [sum(t) for t in zip(*vs)]
def mul(t,v):
    return [t*x for x in v]
def wedge(x,y):
    return [x[i]*y[j]-x[j]*y[i] for i in range(5) for j in range(i)]
for d in (3,7,19,101):
    f=[[Q(a,20*d) for a in row] for row in
       [[6,1,2,1,0],[1,7,0,1,1],[2,0,8,0,1],[1,1,0,6,1],[0,1,1,1,7]]]
    def F(x):
        return [dot(row,x) for row in f]
    h,b,c=[add(e,F(e)) for e in [[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0]]]
    x=[1,2,3,4,5]
    y=[0,0,0,1,-1]
    # Solve h.y=0 and (b+2c).y=0 in coordinates 0 and 1.
    r=add(b,mul(2,c))
    det=h[0]*r[1]-h[1]*r[0]
    u,v=-dot(h,y),-dot(r,y)
    y[:2]=[(u*r[1]-v*h[1])/det,(v*h[0]-u*r[0])/det]
    assert dot(h,y)==dot(r,y)==0 and dot(c,y)
    def T(z):
        return add(*(mul(dot(a,z),a) for a in (b,c)))
    def H(z):
        return mul(dot(h,z),h)
    th=1-p*h[0]
    tb=1-p*(b[1]+c[2])/2
    mix=add(mul(dot(r,x)*h[1],h),mul(dot(h,x)*h[1],r))
    lhs=[]
    for i,a in enumerate((b,c),1):
        t=1-p*a[i]
        q=p*h[i]
        k=t*th-q*q
        def Z(z):
            return add(F(z),mul(p*(t*dot(h,z)+q*dot(a,z))/k,h),
                       mul(p*(q*dot(h,z)+th*dot(a,z))/k,a))
        lhs.append(mul(k/2,wedge(Z(x),Z(y))))
    rhs=add(mul(th*tb-p*p*(h[1]**2+h[2]**2)/2,wedge(F(x),F(y))),
            mul(p*th/2,wedge(F(x),T(y))),
            wedge(add(mul(p*tb,H(x)),mul(p*th/2,T(x)),mul(p*p/2,mix)),F(y)),
            mul(p*p/2,wedge(H(x),T(y))))
    assert add(*lhs)==rhs
    print(d,'all ten exterior entries agree')
