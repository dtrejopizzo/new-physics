from fractions import Fraction as F
eta=F(19,20)
eps=F(1,8192)
a=eta**6/2
h=eta**3/2+(2*eta*(1-eta))**3/4
v=F(249,250)
e=F(13,250)
R=a*v/(h+24*eps)
err=(a/100+72*eps)/(h-24*eps)+F(9,2000)+e
assert R-err>F(17,24)+e
x=F(11,100)
assert err/R<x-x**3/6
M=128
counts=[0]*(4*M)
for j in range(M):
    for k in range(8):
        counts[(2*j+2*M*bin(k).count("1"))%(4*M)]+=1
assert counts[::2]==[4]*(2*M) and not any(counts[1::2])
assert 1-v*v<F(9,100)**2
assert a*(1-F(9,100)-F(1,2*M))>F(33,100)
print('directions',2*M,'pure worst ratio',1-F(1,2*M))
print('noisy ideal FI > 33/100, finite-window witness margin',R-err-F(17,24)-e)
