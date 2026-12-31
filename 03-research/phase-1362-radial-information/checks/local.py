from fractions import Fraction as F
a=F(7,2)
s=a-1
def p(n): return (s/a)**n/(3*a)
def r(n): return 2/a**2-4*n/(s*a**2)+n*(n-1)/(s*s*a*a)
def row(h):
    A,B=h*(h-1),(h-2)*(h-3)
    i,j,k=range(h,h-5,-2)
    P=p(i)+p(j)+p(k)
    R=sum(p(n)*r(n) for n in (i,j,k))/P
    return [A*p(k)*(R-r(k)),B*p(i)*(R-r(i)),3*A*B*p(k)/(32*a**4)]
def det(M):
    (a,b,c),(d,e,f),(g,h,i)=M
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
M=[row(h) for h in (4,5,6)]
D=det(M)
assert D and r(0)!=r(2) and r(4)!=r(2)
w=[det([([1,1,0] if j==i else M[j]) for j in range(3)])/D for i in range(3)]
assert [sum(w[i]*M[i][j] for i in range(3)) for j in range(3)]==[1,1,0]
bound=4/sum(abs(x)*h*(h-1) for x,h in zip(w,(4,5,6)))**2
print('dual',*w)
print('gain lower bound',bound)
