from fractions import Fraction as F
p=F(3,5)
c=(1+p*p)/2
def zscore(a):
    return 1-(1-p*p)*a/(1+p*(1-a))
lo,hi=F(0),F(1)
for _ in range(80):
    a=(lo+hi)/2
    if c*a<zscore(a):
        lo=a
    else:
        hi=a
assert c*lo<=zscore(lo) and c*hi>=zscore(hi)
proj=c/(c+1-p*p)
assert c*lo>proj>p*p
t=1-lo
assert (t-t)/(1+t)==0 and (1-t*t)/(1+t)==lo
# Jensen contact polynomial identity at rational probes
for z in [F(j,32) for j in range(-32,33)]:
    assert (1+z)*(z-t)**2==z**3+(1-2*t)*z**2+(t*t-2*t)*z+t*t
q=F(1,3)
w=q*q+(1-q)**2
assert w==F(5,9) and ((1-q)**2-q*q)/w==p
def show(name,l,h):
    print(name,'endpoints in trillionths',int(l*10**12),-(-h*10**12//1))
show('all',c*lo,c*hi)
show('random projective',proj,proj)
show('paired parity',1-w+w*c*lo,1-w+w*c*hi)
show('paired number',1-w+w*p*p,1-w+w*p*p)
