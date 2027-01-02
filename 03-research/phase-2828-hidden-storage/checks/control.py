from fractions import Fraction as F
g=F(65,10**7)
def gain(k):
    t=F(94,100)/(k-1)
    a=F(6,100)
    for j in range(1,k):
        x=F(314159,100000)*t*((j+1)//2)/2
        a*=(x-x**3/6+x**5/120-x**7/5040)**2
    return a/k
G=gain(9)
assert 1>10*G and all(gain(k)>=(10-k)*G for k in range(2,10))
for n in range(145,155):
    mass=64*g*g*(1+5*G)/((160-n)*G)
    assert mass<1
    tv=F(113,1000)*mass+2*g+g*g
    risk=1/(23800*tv+(F(22,7)/F(35,100))**2)
    print(n,int(mass*10**9)+1,int(risk*10**9))
    if n==151:
        assert mass<F(14945,100000) and risk>F(2071,10**6)
a=F(147,16)
lost=a*36/(9*11800)
assert 64*F(49,4)*(1-lost)>780
assert 2*F(2040,1)/F(22,7)/2/48>6
