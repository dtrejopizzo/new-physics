from fractions import Fraction as F
M=[5867,5871,5881,5897,5921,5952,5992,6041,6102,6177,6269]
R=F('.35')
N=1000
def node(i):
    j=min(9,10*i//N)
    z=F(i,N)
    bank=M[j]+(10*z-j)*(M[j+1]-M[j])
    return max(bank,3940/(1-4*R**2*z))
total=24/R**2
# Round each node up to 0.001, then integrate linear chords exactly.
values=[F(-(-1000*node(i)//1),1000) for i in range(N+1)]
for i in range(N):
    a=1-F(i,N)
    b=a-F(1,N)
    slope=N*(values[i+1]-values[i])
    total+=(values[i]+slope*a)*(a**4-b**4)-4*slope*(a**5-b**5)/5
print('trace ceiling',total,'risk floor',4/total)
assert 4/total>F('.000657')
