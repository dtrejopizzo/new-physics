from fractions import Fraction as Q
p=Q(1,2)
m=Q(1,16)
def G(x):
    return p*p/(p+x)
for n in (2,4,8,16,32,64,128,256,512,1024):
    e=p/n**2
    assert 1-p-5*e/2>=0
    h=n/(32*p)
    upper=(G(0)+G(e))/2-G(e/2)
    lower=Q(1,2)/(4/(m*e)+12/(h*e**2))
    assert 0<upper<=e**2/(4*p)
    assert lower==p/(128*n**2+768*n**3)
    assert lower**4<=(Q(5,3)**4)*p*upper**3
    print(n,'Fisher upper',upper,'entropy lower',lower,'ratio lower',lower/upper)
