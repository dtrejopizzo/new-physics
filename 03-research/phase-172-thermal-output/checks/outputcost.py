from fractions import Fraction as F
M,B,L,G=400000,25,8192,800
a,t=F(1,50),F(199,200)
def inv(x):
    s=u=F(1)
    for i in range(1,101):
        u*=F(x,i)
        s+=u
    return 1/s
b=(32/(a*L))**16+inv(B*(1-a))
q=(t*b+inv(B))/(1+t)
r=inv(F(3*G,2*B))
row=2*L*r/(3*G*(1-r))
for name,x in [('correlations',M*row),('product',M*(1-t*t)*q),('total',M*(row+(1-t*t)*q))]:
    print(name,'upper in 1e-15',-(-x*10**15//1))
assert x<F(1,4000000)
