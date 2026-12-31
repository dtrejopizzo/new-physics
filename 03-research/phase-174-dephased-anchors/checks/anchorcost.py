from fractions import Fraction as F
k=6790
for j,n in [(155,10000),(100,1000),(50,500),(0,500)]:
    g=1-F(1,n)
    u=(1-g**6*(1-F(j,k)))/2
    risk=(F(24,5*k)+(1-g**4)/k+u*u)/(1-u)**2+F(2,10**6)
    assert risk<F(869,10**6)
    print(j,n,'upper millionths',-(-risk*10**6//1))
