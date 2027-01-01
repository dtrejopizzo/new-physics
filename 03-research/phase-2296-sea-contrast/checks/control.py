from fractions import Fraction as F
# Occupied symmetric orbital on two rails, exclusive outcomes.
events=[(1,0),(0,1)]
assert sum(F((a-c)*(b-d),4) for a,b in events for c,d in events)==-2*F(1,2)**2
# Rotate a filled sea orbital and its orthogonal signal.
count=0
for p in [F(i,16) for i in range(17)]:
    for x,y in [(1,-1),(0,1),(3,5)]:
        mean=p*x+(1-p)*y
        assert p*(x-mean)**2+(1-p)*(y-mean)**2==p*x*x+(1-p)*y*y-mean**2
        assert x+y-mean==(1-p)*x+p*y
        count+=1
print(count,'rotated controls and one correlated blank')
