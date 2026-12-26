"""Central coupling. Directed integer arithmetic adapted from phase 019 rotor.py.
No inputs beyond the indicated logical and calibration intervals.
"""
from math import isqrt


D = 10**72
STEP = D//10**11


def check(ok):
    if not ok:
        raise ArithmeticError("interval check failed")


class I:
    def __init__(self, x, y=None):
        self.lo, self.hi = (D*x, D*x) if y is None else (x, y)
        check(type(self.lo) is int and type(self.hi) is int and self.lo <= self.hi)

    def __add__(self, x):
        x = interval(x)
        return I(self.lo+x.lo, self.hi+x.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, x):
        return self+(-x)

    def __rsub__(self, x):
        return (-self)+x

    def __mul__(self, x):
        x = interval(x)
        ab = [a*b for a in (self.lo, self.hi) for b in (x.lo, x.hi)]
        return I(min(ab)//D, -(-max(ab)//D))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = interval(x)
        check(x.lo > 0)
        return self*I(D**2//x.hi, -(-D**2//x.lo))

    def sqrt(self):
        check(self.lo >= 0)
        return I(isqrt(D*self.lo), isqrt(D*self.hi)+1)

    def __repr__(self):
        def dec(n):
            j, k = divmod(abs(n), 10**11)
            return ("-" if n < 0 else "")+str(j)+"."+str(k).zfill(11)
        return "["+dec(self.lo//STEP)+", "+dec(-(-self.hi//STEP))+"]"


def interval(x):
    return x if isinstance(x, I) else I(x)


def from_jt4(n):
    return I(n*(D//10**16), (n+1)*(D//10**16))



GRAM=(9700940527700345,-457423444130659,1494421591941238)
CENTRAL=(9482880979825124,589092347300554,1848839308339187,-2672441661696326)
a,c,b,d=map(from_jt4,CENTRAL)
g,h,k=map(from_jt4,GRAM)
eta=I(4)/5
v=I(133)/1000
det=a*d-b*c
t=eta*(g+k)/2
m=(2*h*v/(g+k),v*(g-k)/(g+k))
# q, x and z coefficients for the congruence of a real 2 by 2 matrix.
rows=(((a*a+c*c+b*b+d*d)/2, a*b+c*d, (a*a+c*c-b*b-d*d)/2),
      (v*(a*c+b*d),v*(a*d+b*c),v*(a*c-b*d)),
      (v*(a*a-c*c+b*b-d*d)/2,v*(a*b-c*d),v*(a*a-c*c-b*b+d*d)/2))
q0,h0,k0=[r[0] for r in rows]
W=t-eta*q0
tail=[(t*i-eta*j)/W for i,j in zip(m,(h0,k0))]
null=[-t*i/(1-t) for i in m]


def dot(x, y):
    check(len(x) == len(y))
    return sum(a*b for a, b in zip(x, y))


def norm(x):
    return dot(x, x).sqrt()


def atanh(x):
    check(x.lo > 0 and x.hi < D)
    if 2*x.hi > D:
        return 2*atanh(x/(1+(1-x*x).sqrt()))
    s = I(0)
    power = x
    ratio = x*x
    for k in range(600):
        s += power/(2*k+1)
        power *= ratio
        if power.hi < D//10**34:
            return s+I(0, power.hi)/(2*k+3)/(1-ratio)
    raise ArithmeticError("series too short")


def atan_recip(n):
    check(n**161 > D)
    return sum(I((-1)**i)/((2*i+1)*n**(2*i+1)) for i in range(80))+I(-1, 1)


pi = 16*atan_recip(5)-4*atan_recip(239)


def integral(x, even):
    # even=True for Cin, False for Si. Bound the alternating omitted term.
    n = 2 if even else 1
    term = x*x/2 if even else x
    total = I(0)
    while n < 1000:
        add = term/n
        error = max(abs(add.lo), abs(add.hi))
        if n*D > max(abs(x.lo), abs(x.hi)) and error < D//10**52:
            return total+I(-error, error)
        total += add
        term = -term*x*x/((n+1)*(n+2))
        n += 2
    raise ArithmeticError("series too short")


def overlap(index, rail):
    def primitive(x):
        high = pi*(2+rail)*x/2
        low = pi*(2-rail)*x/2
        if index % 2:
            return integral(high, True)-integral(low, True)
        return integral(high, False)+integral(low, False)
    sign = (-1)**((index*rail)//2)
    return sign*(primitive(index+1)-primitive(index-1))/(2*pi)


def packet(left, right):
    # Affine functions of a Haar input vector in x,z,y coordinates.
    a, c = left
    b, d = right
    check((a*d-b*c).hi < 0)
    q = (a*a+b*b+c*c+d*d)/2
    r = (a*b+c*d, (a*a+c*c-b*b-d*d)/2, I(0))
    u = (a*c+b*d, (a*a+b*b-c*c-d*d)/2, I(0))
    rows = ((a*d+b*c, a*c-b*d, I(0)),
            (a*b-c*d, (a*a-b*b-c*c+d*d)/2, I(0)),
            (I(0), I(0), a*d-b*c))
    return q, r, u, rows


def block(q, r, u, rows, s):
    alpha = q+v*dot(s, u[:2])
    axis = [r[i]+v*(s[0]*rows[0][i]+s[1]*rows[1][i]) for i in range(3)]
    beta = norm(axis)
    l = [dot(row, axis)/beta for row in rows]
    i0 = atanh(beta/alpha)/beta
    i1 = (1-alpha*i0)/beta
    i2 = -alpha*i1/beta

    def entry(i, j):
        total = i0*u[i]*u[j]+i1*(u[i]*l[j]+u[j]*l[i])+i2*l[i]*l[j]
        total += (i0-i2)*(dot(rows[i], rows[j])-l[i]*l[j])/2
        return total*eta*v*v

    return [entry(i, j) for i, j in pairs]


pairs = ((0, 0), (1, 1), (0, 1), (2, 2))


# Retain five further Haar pairs exactly as RC1. Pool the rest.
def blocks():
    global W,tail,others
    rr=[(overlap(j,1),overlap(j,3)) for j in range(7)]
    others=[packet(rr[k],rr[k+1]) for k in range(1,6)]
    tail=[W*x for x in tail]
    for part in others:
        W=W-eta*part[0]
        tail=[x-eta*v*r for x,r in zip(tail,part[2])]
    tail=[x/W for x in tail]
    check(W.lo>0 and norm(tail).hi<v.lo)
    print("tail weight and vector",W,*tail)


def control():
    # Central half-plane event. Use the same Machin interval as RC1.
    base=eta*q0/2
    diff=eta*(q0/72+(rows[0][1]+rows[0][2])/16)/(2*pi)
    print("joint event old modified difference",base,base+diff,diff)
    check(1000*diff.lo>5*D)


def profile(u,z):
    x=u*z
    B=u*u*(1-z*z)
    G=4*z*z-1
    P=-G/4-x*(2*z*z-1)/2
    V=(2*x-1)*G/4
    R=1-(1-u*u)*((1-x*x)*B*P*P+2*V+B*V*V)
    return x,B,P,V,R


def cover():
    # Only real intervals on this grid. No sampling extension.
    todo=[(0,D,-D,D)]
    count=0
    lowest,highest,delta=D,0,0
    while todo:
        i,j,l,r=todo.pop()
        count+=1
        check(count<100000)
        u,z=I(i,j),I(l,r)
        x,B,P,V,R=profile(u,z)
        shift=x*B*P*(1-u*u).sqrt()
        size=max(-shift.lo,shift.hi)
        if 9*R.lo>4*D and R.hi<4*D and 10*size<D:
            lowest=min(lowest,R.lo)
            highest=max(highest,R.hi)
            delta=max(delta,size)
        elif j-i>r-l:
            mid=(i+j)//2
            todo.extend(((i,mid,l,r),(mid,j,l,r)))
        else:
            mid=(l+r)//2
            todo.extend(((i,j,l,mid),(i,j,mid,r)))
    print("cover visits and R, shift",count,I(lowest,highest),I(-delta,delta))
    check(200*q0.hi<101*D and 1000*(det*det).lo>69*D and det.hi<0)
    print("trace and determinant squared",2*q0,det*det)


def roots(n):
    # cos(j pi/n) for j=0,...,n by bisection of the angle.
    if n==2:
        return [I(1),I(0),I(-1)]
    a=roots(n//2)
    s=[((1+x)/2).sqrt() for x in a[:-1]]
    return s+[I(0)]+[-i for i in s[::-1]]


def fejer(n):
    # Normalized averaging on [-1,1]. Positive weights, n even.
    z=roots(2*n)
    turn=z+z[-2:0:-1]
    points=[]
    for j in range(1,2*n,2):
        q=(1-sum(2*turn[(2*k*j)%(4*n)]/(4*k*k-1) for k in range(1,n//2)))/n
        check(q.lo>0)
        points.append((z[j],q))
    mass=sum(y for x,y in points)
    check(mass.lo<=D<=mass.hi)
    return points


def pole():
    # Integral normalized by the undistorted central-pair TV.
    n=128
    table=roots(n)
    points=fejer(256)
    total=I(0)
    for j in range(1,n//2+1):
        u=table[n//2-j]
        q=(4 if 2*j<n else 2)*u*u/n
        for z,f in points:
            total+=q*f*profile(u,z)[4].sqrt()
    # Degree-16 binomial product on [4/9,4]. Error below 5/10^5
    # per average, both the integral and the quadrature.
    ratio=total+I(-D//10000,D//10000)
    tv=I(1064525828232124*(D//10**16),1064526712054905*(D//10**16))*v
    check(14*D<1000*tv.lo<1000*tv.hi<15*D)
    shift=-v*eta*det*(ratio-1)/2
    check(shift.lo>0)
    print("central sign ratio, full TV increase",ratio,shift)
    print("correct old and modified",(1+tv)/2,(1+tv+shift)/2)


def charge(L):
    # Pull an affine form into the central block.
    return [sum(x*y for x,y in zip(L,col)) for col in zip(*rows)]


def band(j):
    return I((j-1)*(D//10**6),(j+1)*(D//10**6))


charges=[charge([band(i) for i in L]) for L in
         [(-784437,13213583,14361041),(-5603399,49074729,19459617)]]


def off(mom):
    add=[eta*val.sqrt()/2 for val in mom]
    check(add[0].lo*100>D and add[1].lo*100>3*D)
    th=I(38)/100+add[0]
    tz=I(12)/1000+add[1]
    # t S >= t Mbar - (r+u)tH. BR2 and AT2.
    supply=t*I(455)/100-I(2375)/1000*th
    cost=I(369458)/1000000+I(474)/100000*tz
    print("charge increment bounds",*add)
    print("tH tZ upper, supply lower, off upper",th,tz,supply,cost)
    check(supply.lo>D and 1000*cost.hi<370*D)


def quadrature(states):
    n=256
    nw=512
    grid=fejer(nw)
    cw=roots(2*nw)[1::2]
    cc=roots(2*n)[1::2]
    integrals=[[I(0)]*4 for _ in states]
    mom=[I(0)]*2
    # Fold the w integral at 0. Both signs of the block are retained.
    for i,(w,Bw) in enumerate(grid[:nw//2]):
        u=cw[nw//2-1-i]
        weight=2*Bw/n
        for z in cc:
            x,B,P,V,R=profile(u,z)
            X=w*B*P
            Z=w*B*V
            delta=x*X
            for j,(f,l,r) in enumerate(charges):
                change=f*delta+l*X+r*Z
                mom[j]+=weight*change*change
            yy=v*v*det*det*B*R
            for sign in (1,-1):
                f=1+sign*delta
                l=x+sign*X
                r=sign*(w+Z)
                q,x1,z1=(aa*f+bb*l+cc0*r for aa,bb,cc0 in rows)
                num=(x1*x1,x1*z1,z1*z1,yy)
                for (sx,sz),sums in zip(states,integrals):
                    den=q+x1*sx+z1*sz
                    factor=weight*eta/(2*den)
                    for j in range(4):
                        sums[j]+=factor*num[j]
    off(mom)
    return integrals


def risk(s,J,error):
    out=[j+error for j in J]
    for part in others:
        xx,zz,xz,yy=block(*part,s)
        out=[j+i for j,i in zip(out,(xx,xz,zz,yy))]
    for mass,(x,z) in [(W,tail),(1-t,null)]:
        factor=mass/(1+x*s[0]+z*s[1])
        for j,p in enumerate((x*x,x*z,z*z)):
            out[j]+=factor*p
    x,b,z,y=out
    det2=x*z-b*b
    f=(x+z)/det2+I(1)/y
    eig=(x+z-((x-z)*(x-z)+4*b*b).sqrt())/2
    low=min(eig.lo,y.lo)
    check(low>0)
    axis=tail[0]*s[0]+tail[1]*s[1]
    rem=W*(v*v-tail[0]*tail[0]-tail[1]*tail[1])/(1+axis)/(1-v*v)
    return f,f-rem/(I(low,low)*I(low,low)),out


def coefficient():
    # Tangent at an exact unit vector. Secants certify an upper plane.
    tau=-I(146)/1000
    x,z=2*tau/(1+tau*tau),(1-tau*tau)/(1+tau*tau)
    h=I(1)/2000
    points=[(x,z),(x+h,z),(x-h,z),(x,z+h),(x,z-h)]
    core=quadrature(points)
    # T_62(14/13) controls the uniform relative error.
    from fractions import Fraction
    prev,now=Fraction(1),Fraction(14,13)
    for j in range(2,63):
        prev,now=now,Fraction(28,13)*now-prev
    check(now>10**10)
    # Per integral and per quadrature: entries <= v^2*t/(1-1.001v).
    e=D//(5*10**11)
    err=I(-e,e)
    ev=[risk(s,J,err) for s,J in zip(points,core)]
    base,lower,mat=ev[0]
    grad=[I(((ev[j][0]-base)/h).lo,((base-ev[j+1][0])/h).hi) for j in (1,3)]
    dx,dz=grad
    upper=base+(dx*z-dz*x)*(dx*z-dz*x)/((dx*dx+dz*dz).sqrt()+x*dx+z*dz)
    print("pooled information",*mat)
    print("pooled inverse trace, gradient",base,*grad)
    print("witness lower upper",lower,upper)
    print("gain brackets",1-upper/(I(213329743)/100000),1-lower/(I(213329744)/100000))
    check(1000*upper.hi<2104631*D and 1000*lower.lo>2104629*D)


def main():
    cover()
    pole()
    control()
    blocks()
    coefficient()
    print("PASS")


if __name__=="__main__":
    main()
