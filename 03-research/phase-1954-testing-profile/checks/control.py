from fractions import Fraction as Q

def j(x):
    return sum(x**n/(n*(n-1)) for n in range(2,21,2))

def curvature(x):
    return sum(x**n for n in range(0,20,2))

count=0
for i in range(1,20):
    a=Q(i,20)
    for k in range(1,6):
        e=min(a,1-a)*k/6
        def loss(z):
            return (max(Q(0),a+e-z)+max(Q(0),a-e-z))/2-max(Q(0),a-z)
        xs=[0,a-e,a,a+e,1]
        assert sum((y-x)*(loss(x)+loss(y)) for x,y in zip(xs,xs[1:]))==e**2
        for l in range(1,11):
            u=Q(l,11)
            ratio=(j(u*(a+e))+j(u*(a-e))-2*j(u*a))/(u*e)**2
            assert 1<=curvature(u*(a-e))<=ratio<=curvature(u*(a+e))<=1/(1-u*u)
            count+=1
print(count,"rational profile and curvature controls passed")
