from fractions import Fraction as F
def mgf(p,z):
    return p*z/(1-(1-p)*z)
z=F(21,20)
for percent,b,k,j in [(100,5,7030,175),(99,5,6790,155),(98,5,6540,135),(95,7,4520,80)]:
    l=F(percent,100)
    p=l*l/2
    q=l**4
    assert (1-p)*z<1 and (1-q)*z<1
    tail=mgf(p,z)**(k+1)*mgf(q,z)**(b*k)/z**50000
    assert tail<F(1,10**6)
    u=F(j,2*k)
    risk=(F(24,b*k)+u*u)/(1-u)**2+F(1,10**6)
    print(percent,b,k,j,'upper millionths',-(-10**6*risk.numerator//risk.denominator))
    assert risk<F(87,100000)
