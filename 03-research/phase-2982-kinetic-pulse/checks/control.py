from fractions import Fraction as Q
pi=Q(22,7)
def check(h,root,theta,w,tau):
    assert root**2>=2*w*h
    bound=4*w*theta**2/h+root*((16*theta+4*theta**2)/h**2+4*pi*w*theta/h)
    return tau*bound
n=check(Q(4,10**6),Q(21,10000),pi+Q(3,10**5),Q(541,1000),Q(1,10**16))
b=check(Q(1,1000),Q(35,1000),pi+Q(2,100),Q(3,5),Q(1,10**9))
assert n<Q(2,10**6)
assert Q(88,100)*Q(1398,10**8)>Q(87,10**7)+n
assert b<Q(4,1000)
assert Q(88,100)*Q(98,10000)>Q(24,10000)+b
assert Q(88,100)-Q(12,1000)-Q(24,10000)-b>Q(86,100)
assert 4*200000*Q(47,10**6)**2<Q(43,1000)**2
print('narrow residual error <=',n,'wide <=',b)
