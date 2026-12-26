"""Upper bounds on testing the full BR2 load polytope. Interval proof.
Index order 111,110,101,011,100,010,001. No external run-time input.
"""
from itertools import combinations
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


ETA = R(4)/5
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
    rows = [[coord(x) for x in row] for row in RAW]
    for j in (2,3):
        rows[j] = scale(rows[j],2)
    F,A,B,C,G = [row[:3] for row in rows]
    sF,sA,sB,sC,sG = (row[4] for row in rows)
    by,cy=rows[2][3],rows[3][3]
    f,c,g = basis(F,C,G)
    af,ac,ag = [dot(p,A) for p in (f,c,g)]
    bf,bc,bg = [dot(p,B) for p in (f,c,g)]
    # Normal matrix for k=HX-N(a,b,d). All parameters are interval objects.
    x,y=R(0),R(1)
    ratio=by/cy
    N=[[af,bf,x],[-y,x,x],[x,-y,-y],[x,-y,y],
       [ac,bc,ratio],[ac,bc,-ratio],[ag,bg,x]]
    H=[f+[x],[x]*4,[x]*4,[x]*4,c+[y/cy],c+[-y/cy],g+[x]]
    def name(I):
        return ''.join(map(str,I))
    def lin(rows,coeff):
        return [dot(col,coeff) for col in zip(*rows)]
    def det(rows):
        return dot(rows[0],cross(rows[1],rows[2]))
    def orient(I):
        if set(I)=={0,1,6}:
            check(all(N[i][2].h==N[i][2].l==0 for i in I),"flat")
            return x
        p=det([N[i] for i in I])
        check(p.l>0 or p.h<0,"triple "+name(I))
        return p
    indices=range(7)
    triples=[I for I in combinations(indices,3) if orient(I).h!=0]
    check(len(triples)==34,"triples")
    for I in combinations(indices,2):
        check(length(cross(*(N[i] for i in I))).l>0,"pair independence")
    candidates=[(str(i),N[i],[]) for i in indices]
    for quad in combinations(indices,4):
        coef=[orient(quad[:i]+quad[i+1:])*(-1)**i for i in range(4)]
        plus=tuple(k for k,t in zip(quad,coef) if t.l>0)
        minus=tuple(k for k,t in zip(quad,coef) if t.h<0)
        if len(plus)==len(minus)==2:
            ray=lin([N[i] for i in quad],[t if t.l>0 else x for t in coef])
            check(length(ray).l>0,"positive pair crossing")
            print("cross",name(quad),name(plus),name(minus),*ray)
            candidates.append((name(quad),ray,[plus,minus]))
    # In 0145 and 0456 the positive combination of 4,5 has d=0
    # and the two coefficients are equal. Both generate (a_c,b_c,0).
    for key in ("0145","0456"):
        parts=next(h for k,r,h in candidates if k==key)
        check((4,5) in parts and set(parts[0]+parts[1])==set(map(int,key)),"overlap")
    candidates=[item for item in candidates if item[0]!="0456"]
    check(len(candidates)==13,"ray count")
    stats=[]
    for key,r,pairs in candidates:
        # Solve each independent dual basis. Zero multipliers require
        # exact incidence, not a numerical threshold.
        planar=key in ("0","1","6","0145","2345")
        if key=="2345":
            # The crossing is fixed by d -> -d, which exchanges pairs 24,35.
            check(set(pairs)=={(2,4),(3,5)},"reflected ray")
        choices={}
        infeasible=0
        for I in triples:
            mat=[N[i] for i in I]
            q=[dot(row,r) for row in basis(*mat)]
            if any(a.h<0 for a in q):
                infeasible+=1
                continue
            for i,t in enumerate(q):
                if t.l<=0:
                    J=I[:i]+I[i+1:]
                    check(t.h>=0 and ((len(key)==1 and int(key) in J) or J in pairs or
                          (planar and set(J).issubset({0,1,6}))),"incidence "+key+" "+name(I))
                    q[i]=x
            S=name([i for i,t in zip(I,q) if t.l>0])
            if S not in choices:
                choices[S]=lin([H[i] for i in I],q)
        def margin(a,b):
            delta=sub(a,b)
            return delta[0]-V*length(delta[1:])
        keep=[]
        for h,a in choices.items():
            if not any(margin(a,b).l>0 for other,b in choices.items() if h!=other):
                keep.append(h)
        for h in choices:
            if h not in keep:
                check(any(margin(choices[h],choices[k]).l>0 for k in keep),"strict dominance")
        print("ray",key,"excluded",infeasible,"supports",','.join(sorted(choices)),
              "kept",','.join(sorted(keep)))
        stats.append(len(keep))
    print("linear binary ternary",*[stats.count(z) for z in (1,2,3)])
    check(min(stats)==1 and max(stats)==3 and stats.count(1)==3,"small ensembles")
    gap=sub(c,scale(f,ac/af))
    floor=gap[0]-V*length(gap[1:])
    check(floor.l>0,"separate faces on 2345")
    print("2345 margin",floor)
    # Sharp count for the whole load set.
    k=bc+ratio
    rr,u=af/bf,-ag/bg
    mu=(rr*k-ac)/(rr+u)
    check(0<mu.l and mu.h<k.l,"strict mixture")
    M,T=scale(f,y/bf),scale(g,y/bg)
    W=scale(f,ac/af)
    borders=[scale(M,k),scale(T,k),sub(scale(M,k),scale(sub(M,T),mu)),W]
    offsets=[row[0]-c[0] for row in borders]
    for i,v in enumerate(offsets):
        for w in offsets[:i]+offsets[i+1:]+[x]:
            for a in (v-w,v+w):
                check(a.l>0 or a.h<0,"separate slopes")
    nx=(T[0]-M[0])/(V*(M[1]-T[1]))
    ny=cy*dot(sub(borders[0],c),[y,V*nx,x])/V
    check(length([nx,ny]).h<D,"triple tie")
    cuts=[row[0]-V*length(row[1:]) for row in
          (g+[x],sub(c,W)+[y/cy])]
    check(all(a.h<0 for a in cuts) and g[0].l>0,"binary cuts")
    check(all(20*coord(a[0]).l>D for a in RAW),"light load")
    print("eight offsets",*offsets)
    print("eight tie",nx,ny,"cuts",*cuts)
    print("PASS")


if __name__=="__main__":
    main()
