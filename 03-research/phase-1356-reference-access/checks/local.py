from fractions import Fraction as F
N,m,n=100000,66000,34000
spread=F(N,N-1)*(F(3,32)**2)*(F(1,n)+F(1,m))
assert spread<F(64,100000)**2
eps=F(1,100000)
bias=F(3,2)*(F(1,10**6)+98*eps)
P=F(57,4)+2*49**2*eps
Q=F(57,8)*F(33,64)+2*49**2*eps
assert P/m<F(148,10000)**2
risk=(Q/n+(F(148,10000)+2*bias+F(64,100000))**2)/F(55,1000)**2
print('risk ceiling ppm',risk*10**6//1+1)
assert risk<F(15,100)
q=F(5,7)
for K in (20,30,40):
    kept=sum((j+1)*(j+2)*q**j for j in range(K-1))*(1-q)**3/2
    print('cutoff',K,'ratio floor ppm',kept*1500000//1)
assert kept*F(3,2)>F(149,100)
