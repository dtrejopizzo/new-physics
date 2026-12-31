from fractions import Fraction as Q
S,D=8192,16047
p,t,e,h,u=Q(4999,10000),Q(1,5),Q(1,25),Q(1,50),Q(1,100)
ends=[Q(0),Q(9,10)]+[Q(j,1000) for j in range(960,1001)]
w=[]
for l,b in zip(ends,ends[1:]):
    k=Q(4,5)*t/(b+t)*(1-u)*S/(S+1)
    assert 0<3*k<2*t/b and t*(2+e)<1-t
    a=Q(103,100)
    cost=p*a*a/S*(1/b**2+(p+e)*(1-t)**2*t/(b+t)/(u*b*b))
    g=(k-t/b)*p*(p+e)+k*max(0,p+l-1)**2
    v=p/b-cost+(1-h)*g-h*t*p/b
    w.append(v)
    assert a*a/S/b**2*(1+(2+e)*(1-t)**2*t/(b+t)/u)<Q(1,100)
assert min(w)>Q(5116,10000)
assert Q(5116,10000)/S-Q(1,D)>Q(13,10**8)
print(len(w),"intervals; scaled lower in millionths",int(min(w)*10**6))
