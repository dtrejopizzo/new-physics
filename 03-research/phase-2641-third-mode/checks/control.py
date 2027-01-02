from fractions import Fraction as R
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c
def conj(x): return x[0],-x[1]
def scale(k,x): return k*x[0],k*x[1]
def add(*xs): return tuple(map(sum,zip(*xs)))
def norm(x): return mul(x,conj(x))[0]
for i in range(1,101):
    t,u=R(i,101),R(101-i,101)
    X,Y=R(3,5),R(1,4)
    a,b,c=(t/3,u/7),(u/8,-t/6),(R(1,8),R(-1,9))
    h=scale(-1/u,add(scale(1-Y,a),mul(c,b)))
    k=scale(1/t,add(scale(-X,b),mul(conj(c),a)))
    W=add(scale(norm(a)/t-norm(b)/u,c),scale(-1,mul(a,conj(k))),scale(-1,mul(h,conj(b))))
    assert W==scale((t*(1-Y)+u*X)/(t*u),mul(a,conj(b)))
w=R('0.00077')
assert 1+4*w*w>(1+R('0.00000009')/R('0.08'))**2
assert (1+R('0.3374684247372617998'))/2+R('0.00000009')>R('0.6687343023')
print("100 rational complex identities; conservative success > 0.6687343023 given Paper 02 bounds")
