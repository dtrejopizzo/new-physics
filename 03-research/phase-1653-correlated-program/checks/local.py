from fractions import Fraction as F
from itertools import product,combinations
def amplitudes(x,b):
    out={}
    for pair,amp in b.items():
        for bits in product(range(2),repeat=4):
            w=[i+4*j for i,j in zip(x+pair,bits)]
            if len(set(w))<4:continue
            sign=(-1)**(sum(bits[2:])+sum(i>j for i,j in combinations(w,2)))
            k=sum(1<<i for i in w)
            out[k]=out.get(k,0)+sign*amp
    return out
def fi(b,u0=F(0),u1=F(0),axis=0):
    mid=(u0+u1)/2
    norm=sum(x*x for x in b.values())
    H=D=F(0)
    scores=[]
    for n in range(5):
        masks=[sum(1<<i for i in z) for z in combinations(range(4),n)]
        m=len(masks)
        A=[[0]*m for i in masks]
        B=[[0]*m for i in masks]
        for x in product((0,1),(2,3)):
            v=amplitudes(x,b)
            j0,j1=1-2*x[0],5-2*x[1]
            for y in product((0,1),(2,3)):
                w=amplitudes(y,b)
                delta=(x[0]!=y[0],x[1]!=y[1])
                if axis==0: weight=(j0+j1+2*j0*j1*mid) if x==y else 0
                else: weight={(True,False):1+j1*mid,(False,True):1+j0*mid}.get(delta,0)
                for i,j in product(range(m),repeat=2):
                    c=sum(v.get(masks[i]+16*k,0)*w.get(masks[j]+16*k,0) for k in range(16))
                    if x==y:A[i][j]+=c*(1+(j0+j1)*mid+j0*j1*u0*u1)
                    B[i][j]+=c*weight
        # Z score, block Sylvester
        T=[]
        for i,j in product(range(m),repeat=2):
            T.append([F((A[i][u] if j==v else 0)+(A[v][j] if i==u else 0)) for u,v in product(range(m),repeat=2)]+[F(2*B[i][j])])
        cols=[]
        for j in range(m*m):
            r=next((i for i in range(len(cols),m*m) if T[i][j]),None)
            if r is None:continue
            i=len(cols)
            T[r],T[i]=T[i],T[r]
            T[i]=[x/T[i][j] for x in T[i]]
            for k in range(m*m):
                if k!=i and T[k][j]:T[k]=[x-T[k][j]*y for x,y in zip(T[k],T[i])]
            cols.append(j)
        assert all(not row[-1] for row in T[len(cols):])
        L=[F(0)]*(m*m)
        for i,j in enumerate(cols):L[j]=T[i][-1]
        H+=sum(L[i*m+j]*B[j][i] for i,j in product(range(m),repeat=2))
        D+=sum(A[i][i] for i in range(m))
    assert D==64*norm
    return H/D
for b in [{(0,3):1,(1,2):-1},{(0,1):1,(2,3):1,(0,3):1,(1,2):-1},{(0,1):1},{(0,1):1,(2,3):1}]:
    print(b,fi(b))
for a in range(1,7):
    print(a,fi({(0,1):1,(2,3):a*a,(0,3):a,(1,2):-a}))
h=F(124,117)
n=25000
for s in (500,750,1000,1250):
    v=F(1,4*s)
    gain=(h*h/(h+F(s,n))+(h-32*v)**2/(h+32*v))/2
    print(s,gain*10**6//1)
b={(0,1):1,(2,3):1,(0,3):1,(1,2):-1}
def trace(x,y):
    return (fi(b,x,y)+fi(b,x,y,1))/2
for j in range(5):
    x,y=F(j,20),F(j+1,20)
    print(j,*[round(trace(u,v)*10**6) for u,v in ((x,x),(x,y),(y,y))])
for j in range(5):
    x,y=F(j,20),F(j+1,20)
    for u,v in ((x,x),(x,y),(y,y)):
        assert trace(u,v)<=h+F(1,2000)+u*v/2
for i in (10,12,15,17):
    R=F(i,100)
    B=h+F(1,2000)+F(2,15)*R**2
    H=F(5,9)
    for s in (250,500):
        v=F(1,4*s)
        U=((H+F(s,50000))/H**2+(H+2*v+12*50000*R**2*v**2)/(H-2*v)**2)/50000+8*R**2*F(101,10**9)
        L=4/(50000*B+20/R**2)-8*R**2*F(101,10**9)
        print(i,s,L*10**9//1,-(-U*10**9//1),(1-U/L)*10**6//1)
