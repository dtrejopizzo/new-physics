from fractions import Fraction as F
N,q,g=100000,F(17,20),F(63,100)
pi_lo,pi_hi=F(3141,1000),F(22,7)
def certificate(b,m,k):
    # m pilot attempts, k positive harmonics
    sq=k*(k+1)*(2*k+1)//6
    variance=F(12,1)/((N-m)*q*g*g)*(1+2*k+72*pi_hi**2*b*b*sq)
    bias=k*min(648*min(b*b,(F(1,4)+(2-q)*b*b)/(m*q)),72*pi_hi**2*b*b*k*k)
    tail=1/(pi_lo*(k+1))**2
    return 4*(variance+bias+tail)
for b in [F(0),F(1,1000),F(1,100),F(1,10),F(1)]:
    u,m,k=min((certificate(b,m,k),m,k) for m in (100,1000,5000,10000,25000,50000) for k in range(21))
    print('lag cap',b,'pilot',m,'harmonics',k,'upper ppm',-(-u*10**6//1))
