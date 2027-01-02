from math import comb,gcd
from fractions import Fraction as Q
def lcm(a,b):
    return a*b//gcd(a,b)
K=(Q(9802,10000)*Q(98,100))**2/2
M=Q(98,100)**2
C=Q(12,13)
q=Q(97,103)**2
r=Q('0.19144155248')
h=Q('0.46096971293')
L=Q('0.09001282333')
U=Q('0.09001282335')
def parts(x,y):
    X,Y=1-x*x,1-y*y
    D=1-K*(x*x+M*X*Y)
    R=D*D-4*K*K*M*x*x*X*Y
    T=1-K*y*y
    return (X+M*x*x*Y)*D-4*K*M*x*x*X*Y,M*X*y*y*D,Y,R,T
def f(x,y):
    a,b,Y,R,T=parts(x,y)
    return q*K*a/(2*R),q*K*(b/R+Y/T)/2
x=Q('0.91673674136')
y=Q('0.92394271208')
z=Q('0.85105491248')
w=(1+z-2*C)/(1+z-x-y)
assert 0<w<1 and w*(x+y)+(1-w)*(1+z)==2*C
vals=[w*a+(1-w)*b for a,b in zip(f(x,y),f(1,z))]
assert L<min(vals)<U
print('weight',w,'lower',L,'upper',U)
class P(dict):
    def __add__(self,b):
        out=P(self)
        for i,v in poly(b).items():
            out[i]=out.get(i,0)+v
        return out
    __radd__=__add__
    def __sub__(self,b): return self+(-1)*b
    def __rsub__(self,b): return b+(-1)*self
    def __mul__(self,b):
        out=P()
        for (i,j),v in self.items():
            for (k,l),u in poly(b).items():
                t=i+k,j+l
                out[t]=out.get(t,0)+v*u
        return out
    __rmul__=__mul__
def poly(v): return v if isinstance(v,P) else P({(0,0):v})
x=P({(1,0):1})
y=P({(0,1):1})
a,b,Y,R,T=parts(x,y)
gap=(U-h*(x+y-2*C))*R*T-q*K/2*(r*a*T+(1-r)*(b*T+Y*R))
n=max(i for i,j in gap)
m=max(j for i,j in gap)
def coeff(i,j):
    return sum(v*Q(comb(i,k),comb(n,k))*Q(comb(j,l),comb(m,l))
               for (k,l),v in gap.items() if k<=i and l<=j)
B=[[coeff(i,j) for j in range(m+1)] for i in range(n+1)]
scale=1
for row in B:
    for v in row: scale=lcm(scale,v.denominator)
B=[[int(v*scale) for v in row] for row in B]
def split(row):
    left,right=[],[]
    while row:
        left.append(row[0]<<(len(row)-1))
        right.append(row[-1]<<(len(row)-1))
        row=[a+b for a,b in zip(row,row[1:])]
    return left,right[::-1]
def certify(B,depth=0):
    if min(map(min,B))>0: return 1,depth
    assert depth<80
    halves=zip(*(split(row) for row in zip(*B)))
    (a,i),(b,j)=[certify(t,depth+1) for t in halves]
    return a+b,max(i,j)
print('bidegree',n,m,'positive leaves and maximum depth',certify(B))
base=q*K*(1-C*C)/(2*(1-K*C*C))
assert Q('1.804')*base<L<U<Q('1.805')*base
assert Q('1.177')*min(f(C,C))<L<U<Q('1.178')*min(f(C,C))
assert 0<r<1 and h>0
print('gain vs compressed 80.4 to 80.5 percent, vs symmetric full 17.7 to 17.8 percent')
