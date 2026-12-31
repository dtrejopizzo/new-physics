from fractions import Fraction as F
def L(q,n=6):
    return 1-(1-q)**n-n*q*(1-q)**(n-1)
lo,mid,hi=map(F,['.09','.092','.094'])
eps=(4*2*F(22,7)/200)**2
gain=L(lo)*(1-eps)
info=L(lo)*(1-eps)**2
passive=hi*(1-(1-hi)**5)
risk=2*L(hi)*(F(1,25000)+F(2,12500))/gain**2
print('error, gain, FI, passive, risk',eps,gain,info,passive,risk)
assert eps<F('.016') and info>F('.091') and gain>F('.093')
assert passive<F('.037') and info>2*passive and risk<F(".0049")
print('nominal FI lower, ideal 8',L(mid)*(1-eps)**2,L(mid,8))
assert L(mid)*(1-eps)**2>mid
