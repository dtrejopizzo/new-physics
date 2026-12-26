"""Phase 020, SPATIAL.md. Deterministic outward interval check.
BR2 and JT4 constants, integer grid and vector routines from phase 019
checks/precision.py. Each RAW entry is a lower endpoint in 1e-19
units with width one, except exact y zeros. Entries are for single
words F,A,B+,C+,G in (weight,x,z,y,off) order. Reflected partners
have identical weight,x,z,off and opposite y. No input files.
"""
from math import isqrt


def check(valid, name):
    if not valid:
        raise ArithmeticError(name)


D = 10**120


class R:
    """Real interval with endpoints in multiples of 1/D."""
    __slots__ = ('l', 'h')

    def __init__(self, a, b=None):
        if b is None:
            self.l, self.h = D*a//1, -((-D*a)//1)
        else:
            self.l, self.h = a, b
        check(type(self.l) == type(self.h) == int and self.l <= self.h, 'bounds')

    def __neg__(x):
        return R(-x.h,-x.l)

    def __add__(x,y):
        if not isinstance(y,R):
            y = R(y)
        return R(x.l+y.l,x.h+y.h)

    __radd__ = __add__

    def __sub__(x,y):
        return x+(-y)

    def __rsub__(x,y):
        return -x+y

    def __mul__(x,y):
        if not isinstance(y,R):
            y = R(y)
        vals = x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h
        return R(min(vals)//D,-((-max(vals))//D))

    __rmul__ = __mul__

    def __truediv__(x,y):
        if isinstance(y,int):
            check(y>0,'integer divisor')
            return R(x.l//y,-((-x.h)//y))
        if y.h<0:
            return (-x)/(-y)
        check(y.l>0,'interval divisor')
        return x*R(D*D//y.h,-((-D*D)//y.l))

    def __repr__(x):
        def dec(n):
            return ('-' if n<0 else '')+str(abs(n)//10**16)+'.'+str(abs(n)%10**16).zfill(16)
        step = D//10**16
        return '['+dec(x.l//step)+', '+dec(-((-x.h)//step))+']'


RAW = (
    (520358513572304682, -138757657652982538, 499766806178907582, 0, 1447942220008676),
    (1212591482277750659, 62734969102529970, 704840795287623288, 0, 472522878766781290),
    (849208300303019566, -74074666352571940, 114541971499876978, 275432245815469249, 617429333777777807),
    (1858971520278888518, 270792671898366489, -147614343466104956, 546785382176955225, 1913378736131987927),
    (932852618533559743, -240344725017311568, -247342406484799810, 0, 1201287051305208170),
)

V = R(133)/1000


def dot(u,v):
    check(len(u)==len(v),'dot')
    return sum(x*y for x,y in zip(u,v))


def root(x):
    check(x.l >= 0,'radicand')
    return R(isqrt(x.l*D),isqrt(x.h*D)+1)


def length(u):
    return root(dot(u,u))


def scale(v,k):
    return [x*k for x in v]


def sub(u,v):
    return [a-b for a,b in zip(u,v)]


def cross(u,v):
    return [u[i]*v[j]-u[j]*v[i] for i,j in ((1,2),(2,0),(0,1))]


def basis(u,v,w):
    a,b,c = cross(v,w),cross(w,u),cross(u,v)
    factor = R(1)/dot(u,a)
    return [scale(row,factor) for row in (a,b,c)]


def main():
    def coord(n):
        return R(n*(D//10**19),(n+1)*(D//10**19)) if n else R(0)
    raw = [[coord(x) for x in row] for row in RAW]
    rows = list(raw)
    for j in (2,3):
        rows[j] = scale(rows[j],2)
    F,A,B,C,G = [row[:3] for row in rows]
    sF,sA,sB,sC,sG = (row[4] for row in rows)
    by,cy=rows[2][3],rows[3][3]
    f,c,g = basis(F,C,G)
    af,ac,ag = [dot(p,A) for p in (f,c,g)]
    bf,bc,bg = [dot(p,B) for p in (f,c,g)]
    residual_a = sA-dot([af,ac,ag],[sF,sC,sG])
    residual_b = sB-dot([bf,bc,bg],[sF,sC,sG])
    def inv(x):
        return R(1)/x
    da,db = residual_a,residual_b
    r,u = af/bf,-ag/bg
    M,N = scale(f,inv(bf)),scale(g,inv(bg))
    h = scale(sub(M,N),inv(r+u))
    ell=[dot(q,[sF,sC,sG]) for q in zip(f,c,g)]
    def narrow(n):
        return R(n*(D//10**16),(n+1)*(D//10**16))
    t=(narrow(9700940527700345)+narrow(1494421591941238))*2/5
    zero,one,two = R(0),R(1),root(R(2))
    alpha=R(54)/100

    def strict(x):
        check(x.l>0,'strict sign '+str(x))

    def same(x,y):
        d=x-y
        check(d.l<=0<=d.h and d.h-d.l<D//10**12,'identity '+str(d))

    def flip(row):
        return row[:3]+[-row[3],row[4]]

    cols=list(zip(raw[0],raw[1],raw[2],flip(raw[2]),raw[3],flip(raw[3]),raw[4]))
    e=scale(h[1:],inv(length(h[1:])))+[zero]
    faxis=[e[1],-e[0],zero]
    y=[zero,zero,one]

    def vector(a,b,d):
        return [a*i+b*j+d*k for i,j,k in zip(e,faxis,y)]

    strict(da)
    strict(-db)
    strict(-da-u*db)
    floor=t*ell[0]+db
    strict(floor-R(370)/1000)
    print('t and spatial floor',t,floor)
    print('axis',*e[:2])
    print('coefficient optimum',9*inv(t*V*V))
    for latitude in (False,True):
        if latitude:
            print('latitude')
            poles=[scale(e,-1)]
            a,d=one/3,2*one/3
            wp,ws=one/4,3*one/16
            contrast=t*V*two/4
        else:
            print('antipodes')
            poles=[e,scale(e,-1)]
            a,d=zero,inv(two)
            wp=ws=one/6
            contrast=t*V/3
        # In either family the u,w labels at fixed sign project to
        # the same point in x,z. The second pair is directed along w
        # at kappa=0 and duplicates the first pair at kappa=1.
        directions=poles+[vector(a,s*d,j*s*d) for j in (1,-1) for s in (1,-1)]
        weights=[wp]*len(poles)+[ws]*4
        same(sum(weights),one)
        info=[]
        for n in directions:
            same(dot(n,n),one)
            X=[one]+scale(n[:2],V)
            H=dot(h,X)
            if H.l>0:
                pos=H
            else:
                strict(-H)
                pos=zero
            m,n0=dot(M,X),dot(N,X)
            if latitude:
                strict(n0)
                strict(m)
            info.append((X,V*n[2],pos,m,n0))
        supply=t*dot(weights,[n0 if p.l>0 else m for x,Y,p,m,n0 in info])
        if latitude:
            strict(supply-1)
            print('supply and fraction',supply,inv(supply))
        Hbar=dot(weights,[v[2] for v in info])
        minimum=floor if latitude else t*(ell[0]+db*M[0]+(da-r*db)*Hbar)
        strict(R(416)/1000-minimum)
        kernels=[]
        print('H price event contrast',Hbar,minimum,contrast)
        for i,(x,Y,p,m,n0) in enumerate(info):
            if latitude:
                a=zero
                b=(n0 if p.l>0 else m)/supply
            else:
                a=p
                b=m-r*a
            kF=dot(f,x)-af*a-bf*b
            kC=dot(c,x)-ac*a-bc*b
            kG=dot(g,x)-ag*a-bg*b
            if latitude:
                strict(kF)
                strict(kG)
            else:
                same(kF,zero)
                if a.l>0:
                    same(kG,zero)
                else:
                    strict(kG)
            dbias=alpha*Y/by
            cbias=(1-alpha)*Y/cy
            k=[kF,a,b+dbias,b-dbias,kC+cbias,kC-cbias,kG]
            for v in k[2:6]:
                strict(v)
            for col,w in zip(cols,x+[Y]):
                same(dot(col,k),w)
            if len(poles)<=i<len(poles)+2:
                s=1 if Y.l>0 else -1
                print('sign',s,'B C after subtraction',b-s*dbias,kC-s*cbias)
            kernels.append(k)
        for j in range(2):
            same(dot(cols[4],kernels[-4+j]),dot(cols[4],kernels[-2+j]))
        for kappa in (0,1):
            arm=kernels if not kappa else kernels[:-2]+kernels[-4:-2]
            loads=[t*dot(weights,col) for col in zip(*arm)]
            for j,val in enumerate(loads):
                if j==int(latitude):
                    same(val,zero)
                else:
                    strict(val)
                if latitude and j in (2,3):
                    same(val,one)
                else:
                    strict(1-val)
            same(dot(cols[4],loads),minimum)
            if not kappa:
                base=loads
                print('loads 111 110 101 011 100 010 001',*base)
            else:
                for x0,x1 in zip(base,loads):
                    same(x0,x1)
        print('half replacement coefficient', 3*inv(t*V*V)*
              ((1+V/3)*(1-V+R(8)/3) if latitude else R(11)/3))


if __name__ == '__main__':
    main()
