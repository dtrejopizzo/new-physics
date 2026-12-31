from fractions import Fraction as Q
from math import isqrt
n=4096
scale=10**12
v=[isqrt((n*n+3*i*i)*scale**2)//n for i in range(n+1)]
lo=Q(sum(v[:-1]),n*scale)
hi=Q(sum(v[1:])+n,n*scale)
def out(name,l,h):
    assert 0<l<=h
    print(name,'in millionths',l*10**6//1,-((-h*10**6)//1))
out('L',lo,hi)
out('D',1/(2*hi),1/(2*lo))
el,eh=(1-1/(3*lo))/2,(1-1/(3*hi))/2
out('E/s',el,eh)
zl,zh=(2/hi-1)/3,(2/lo-1)/3
xl,xh=(2-2/lo-zh)/2,(2-2/hi-zl)/2
vl,vh=2/xh+1/zh,2/xl+1/zl
out('V',vl,vh)
assert vl>16 and el>Q(3,8)
