from fractions import Fraction as F
p, d = 509, 255
n = [j*j % p for j in range(d)]
assert len(set(n)) == d
pairs = {(i+j, (n[i]+n[j]) % p) for i in range(d) for j in range(i,d)}
assert len(pairs) == d*(d+1)//2
pi = F(22,7)
def lower(k):
    x = (pi*k/d)**2
    return max(0, 1-x/6+x*x/120-x**3/5040)
assert F(1,60)**2 < 4*F(1,6)*F(3,5040)
assert F(178,1000)**2 > F(8,d)
upper = F(178,1000)+pi/64
r = F(23,24)/F(16,15)*(1-F(1,3200))
success = F(1,d)+F(2,d*d)*r*sum((d-k)*lower(k) for k in range(1,d))
lossy = F(16,25)*success+F(9,25*d)
print("pairs",len(pairs))
for key,x in [('upper',upper),('transfer',success),('lossy',lossy),('gap',lossy-upper)]:
    print(key, x*1000000//1, 'ppm rounded down')
