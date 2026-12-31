from fractions import Fraction as F
count=0
for j in range(1,100):
    s=F(j,100)
    e=1-s
    for k in range(101):
        r=F(k,100)
        rho=(e+r)/(1+e)
        assert (rho<=F(1,2))==(r<=s/2)
        # Early pulse exact ratio at cumulative power u.
        for u in (F(0),F(1,10),F(1)):
            emitted=e*(e+r)/(e+s*u)**2
            intensity=1/(1-s*u)+1/(e+s*u)
            assert emitted/intensity==rho*(e*(1-s*u)/(e+s*u))
        count+=1
print(count,'diagonal threshold fixtures')
# Equal diagonals 1/2, coherence -1/2 and sqrt(e)=1/2.
rho=(F(1,8)+F(1,2)+F(1,2))/F(5,4)
assert rho==F(9,10)
print('correlated compression',rho)
