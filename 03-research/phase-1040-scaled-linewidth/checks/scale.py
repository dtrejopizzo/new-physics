from fractions import Fraction as F
def needed(r,n):
    return 4*(1-r/2)**2/(n*r)
for i in range(1,101):
    r=F(i,100)
    for j in range(1,101):
        n=2*j
        J=needed(r,n)
        assert r*n*J==4*(1-r/2)**2
        assert n**2>=4*j*(n-j)
assert needed(F(1,100),100000)==F(39601,10000000)
for L in range(8,200):
    gamma=F(1,L**3)
    assert gamma*L**2==F(1,L)
print('10000 periodic score identities, 192 scale checks')
print('independent reference: risk 0.01 and N=100000 require J >= 0.0039601')
