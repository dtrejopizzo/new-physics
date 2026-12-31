from fractions import Fraction as Q
D=256
M=D*D-1
K=1+M+D
N=100000
p=Q(1,2)
a,b=Q(3,4),Q(1,4)
n=N//6
assert 2*K*10**10<4**(8*K)
bias=4*N*Q(1,10**10)
lo=1/(1+8*N*p*p*b/M)-bias
hi=2*Q(5,4)**2*(2/(4*a*b)+4/(a-b)**2)/(n*p*p/2)+bias
assert lo>Q(567,1000) and hi<Q(29,1000)
print('plane lower',lo,'exchange upper',hi,'modes',K,'aperture',64*K)
