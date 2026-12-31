from fractions import Fraction as F
def dual(pp,values):
 A=[[0,0,1,1],[0,0,1,-1],[1,1,0,0],[1,-1,0,0]]
 w=[0,0,2,-2]
 m=[2,2,1,1]
 d=[9,1,2,2]
 B,b,h,e=(A,w,m,d) if pp else ([[0,2],[2,0]],[-1,1],[2,2],[6,6])
 I=[(i,j) for i in range(4) for j in range(len(b))]
 weights=[w[i]+b[j] for i,j in I]
 M=[m[i]*h[j] for i,j in I]
 D=[d[i]*e[j] for i,j in I]
 X=[[A[i][k]*h[j]*(j==l)+B[j][l]*m[i]*(i==k) for k,l in I] for i,j in I]
 n=len(I)
 Y=[[0]*n for _ in I]
 it=iter(values)
 for i in range(n):
  for j in range(i+1):
   if weights[i]==weights[j]:Y[i][j]=Y[j][i]=next(it)
 assert next(it,None) is None
 for l in range(11):
  a=[[4*Y[i][j]+(40000*l*l+100)*M[i]*(i==j)-400000*l*X[i][j] for j in range(n)] for i in range(n)]
  prev=1
  for k in range(n):
   pivot=a[k][k]
   assert pivot>0
   for i in range(k+1,n):
    for j in range(k+1,n):
     a[i][j],rem=divmod(pivot*a[i][j]-a[i][k]*a[k][j],prev)
     assert rem==0
   prev=pivot
 return F(sum(D[i]*Y[i][i] for i in range(n)),144000000)+F(101,10000)
fp=dual(False,[1434659,1434659,-513049,1912705,513049,1912705,1678800,1195857,2245443,2591970,2591970,1678800,-1195857,2245443])
pp=dual(True,[179482,0,1057364,1723924,1723924,0,-863285,1057364,-119809,0,0,552837,-21175,2202849,21175,2202849,1496488,559630,1723924,559630,667371,-21175,2202849,1651621,361767,-753320,753320,-299576,1407072,1496488,-559630,1723924,-559630,667371,21175,2202849,361767,753320,-753320,-299576,65922,1407072,1651621])
J=(F(8,3)+6*fp+9*pp)/32
print(fp,pp,J)
N=50000
H=F(5,9)
v=F(1,2000)
for j in (6,7,8,9,10,12,14,17):
 R=F(j,100)
 r=R*F(1415,1000)
 E2=(F(2,3)-4/F(22,7)**2)*R**2
 assert F(512,1000)**2*R**2>=E2 and F(133,100)**2>=2*J
 B=J+2*F(133,100)*F(512,1000)*R+E2*(2+(2+2*r)**2/(2*(1-r)**2))
 L=4/(B+2*F(22,7)**2/N/R**2)
 U=(H+F(500,N))/H**2+(H+2*v+12*N*R**2*v**2)/(H-2*v)**2+8*N*R**2*F(101,10**9)
 print(j,int(L*10**6),-(-U*10**6//1),int((1-U/L)*10**6))
