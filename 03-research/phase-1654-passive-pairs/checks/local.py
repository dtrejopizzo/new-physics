from fractions import Fraction as F
from itertools import product,combinations
def amplitudes(x,b):
    out={}
    for pair,amp in b.items():
        for bits in product(range(2),repeat=2+len(pair)):
            w=[i+4*j for i,j in zip(x+pair,bits)]
            if len(set(w))<len(w):continue
            sign=(-1)**(sum(bits[2:])+sum(i>j for i,j in combinations(w,2)))
            k=sum(1<<i for i in w)
            out[k]=out.get(k,0)+sign*amp
    return out
def scores(b):
    norm=sum(x*x for x in b.values())
    result=[F(0)]*6
    total=0
    amp={x:amplitudes(x,b) for x in product((0,1),(2,3))}
    for n in range(5):
        masks=[sum(1<<i for i in z) for z in combinations(range(4),n)]
        m=len(masks)
        A=[[0]*m for i in masks]
        B=[[[0]*m for i in masks] for _ in range(4)]
        for x,v in amp.items():
            for y,w in amp.items():
                diff=[i for i in range(2) if x[i]!=y[i]]
                if len(diff)>1:continue
                for l,h in v.items():
                    if l%16 not in masks:continue
                    i=masks.index(l%16)
                    for j,z in enumerate(masks):
                        val=h*w.get(z+16*(l//16),0)
                        if diff:B[2+diff[0]][i][j]+=val
                        else:
                            A[i][j]+=val
                            for q in range(2):B[q][i][j]+=val*(1-2*(x[q]%2))
        total+=sum(A[i][i] for i in range(m))
        pairs=list(combinations(range(m),2))+[(i,i) for i in range(m)]
        size=len(pairs)
        T=[]
        for i,j in pairs:
            def entry(u,v):
                return (A[i][u] if j==v else 0)+(A[v][j] if i==u else 0)
            T.append([F(entry(u,v)+(entry(v,u) if u!=v else 0)) for u,v in pairs]+[F(2*M[i][j]) for M in B])
        cols=[]
        for j in range(size):
            i=len(cols)
            r=next((r for r in range(i,size) if T[r][j]),None)
            if r is None:continue
            T[r],T[i]=T[i],T[r]
            T[i]=[x/T[i][j] for x in T[i]]
            for k in range(size):
                if k!=i and T[k][j]:
                    factor=T[k][j]
                    T[k]=[x-factor*y for x,y in zip(T[k],T[i])]
            cols.append(j)
        assert all(not any(row[size:]) for row in T[len(cols):])
        for r,col in enumerate(cols):
            i,j=pairs[col]
            for l,(u,v) in enumerate(((0,0),(1,1),(0,1),(2,2),(3,3),(2,3))):
                result[l]+=T[r][size+u]*B[v][i][j]*(1+(u!=v))*(1+(i!=j))
    assert total==4*(4<<len(next(iter(b))))*norm
    return [x/total for x in result]
def bound(b):
    a,d,j,u,v,k=scores(b)
    return u+v+abs(k)+F(1,2)*(max(0,a-u+(abs(j)-abs(k))/2)+max(0,d-v+(abs(j)-abs(k))/2))
N=32
one=max(bound({(0,):N-i,(2,):i}) for i in range(N//2+1))
two=max((bound({(0,1):(N-i)*(N-j),(0,3):(N-i)*j,(1,2):-i*(N-j),(2,3):i*j}),i,j) for i in range(N+1) for j in range(min(i,N-i)+1))
print(one,two)
for value,count in [(one,1),(two[0],2)]:
    e=F(count,N*N)
    upper=(value+8*e)/(1-e)
    print(-(-upper*10**6//1))
H=F(5,9)
s=500
v=F(1,4*s)
meter=(H*H/(H+F(s,50000))+(H-2*v)**2/(H+2*v))
print(meter*10**6//1)
n=50000
eps=F(101,10**9)
# sqrt(n)<=224, kinematic source score
physical=(H-eps*(1+224))**2/(H+F(s,n)+eps*n)+(H-2*v-eps*(1+224))**2/(H+2*v+eps*n)
print("physical meter ppm",physical*10**6//1)
assert physical>upper
