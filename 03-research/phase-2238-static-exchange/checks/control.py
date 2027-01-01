from fractions import Fraction as F
c=F(97,200)
n=144
# coefficients of E[prod(1+t X)(1+u X)] with one factor pair per site
def moments(start):
    D={(start,0,0):1}
    for _ in range(n):
        R={}
        for (b,i,j),v in D.items():
            for z,T in enumerate(((8999,1),(9,8991))[b]):
                for h,k,w in ((0,0,400),(1,0,97*z),(0,1,97*z),(1,1,97)):
                    if i+h<=2 and j+k<=2:
                        key=z,i+h,j+k
                        R[key]=R.get(key,0)+v*T*w
        D=R
    def E(i,j):
        return F(sum(D[z,i,j] for z in (0,1)),(9000*400)**n)
    assert E(0,0)==1 and E(2,0)==E(0,2)
    return E(2,0),E(2,2)
a=[10,-7,4,-2]
V=sum(x*x for x in a)
L=sum(x*y for x,y in zip(a,a[1:]))
M,Q=moments(1)
_,R=moments(0)
p=F(1,10)
J=333*288*(p*c*5*M)**2/(c/2*(p*(V+L)*Q+(1-p)*V*R))
print('dark and bright angular variances times two',V,V+L)
print('information floor in thousandths',int(1000*J))
print('separable ceiling',100000*p/4)
assert J>2500
K=J*332/333
assert K>2500 and 10>2*len(a)+1
print('balanced calibrated floor in thousandths',int(1000*K))
