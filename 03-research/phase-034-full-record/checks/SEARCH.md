# Choosing the frozen dual score

## Record check

13 December 2026. [Design](../DESIGN.md), [channel](../CHANNEL.md), [034 starting point](../README.md), [classical precedents](../bibliography/PRIORITY.md) and [quantum channel review](../bibliography/CHANNEL.md). Frame and dual reconstructions in phase 033 motivated a secondary global search for a single response-state rule. The following exploratory calculation selected the numbers only. The certificate uses no compiler, matrix library or optimizer.

## Selection

Use the physical cell rows produced by setup() in [channel.py](channel.py), including the rejection. In an empty working folder copy that reviewed script to channel.py. To reproduce the exploratory decimal inputs, save the following as input.py and run `python3 -I -S -B input.py > orth` there.

```python
import runpy
from math import sqrt
def adj(A):return [list(x.conjugate() for x in r) for r in zip(*A)]
def mat(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def basis(j):
 x,y,u,v,h,k,t,p=[float(j==i+1) for i in range(8)]
 s=(j==0)/3
 l=sqrt(2);m=sqrt(6)
 a=s+x/l+y/m;b=s-x/l+y/m;c=s-2*y/m
 return [[a,(u-1j*v)/l,(h-1j*k)/l],[(u+1j*v)/l,b,(t-1j*p)/l],[(h+1j*k)/l,(t+1j*p)/l,c]]
def rows(m):
 U,V,W,Z=m
 g=sqrt(1-U*U-V*V-W*W-Z*Z)
 J=[[1,0,-complex(U,V)/g],[0,1,-complex(W,Z)/g],[0,0,1/g]]
 def v(j):
    a,b,c=mat(mat(J,basis(j)),adj(J))
    return [int(j==0),b[1].real,b[0].real,b[0].imag,c[2].real,c[0].real,c[0].imag,c[1].real,c[1].imag]
 return [v(j) for j in range(9)]
def convert(r,T):
 return [sum(x*y for x,y in zip(r,z)) for z in T]

mod=runpy.run_path("channel.py")
raw,G=mod["setup"]()
T=rows(list(map(float,G)))
for r in raw:print(*convert(list(map(float,r)),T))
```

For each normalized raw column s compute H with generator coordinates Zs. Replace its largest eigenvalue by the maximum of the linear score on trace-one states minus t times half the squared centered norm. The maximizer is the projection of H/t onto trace-one positive matrices, obtained by shifting the three eigenvalues and clipping negative ones. This follows by completing the square and diagonalizing, since off-diagonal entries increase the distance. Its eight centered coordinates are the gradient by uniqueness. The value error is at most t/3 by the purity bound. Use BFGS in the trace-one hyperplane of scores, starting from the normalized identity block and decreasing t. The output headings lower and upper are **exploratory**. The lower column restores the quadratic penalty and assumes an exact moment identity. At nonzero residual it is not certified.

In binary64 under the system C++17 compiler, smoothing .1 gave an estimate .0845221 for the candidate transfer. At .0001 it was .0874159304. At .00001 the estimate was .0874159325 with projected gradient norm about 9.84e-9. Freeze this candidate before the two smaller scales .000003 and .000001, which gave the same estimated gain to ten places. The rejected calculations with an incorrect conjugation in the independent integer conversion had moment residual around .01784. Fixing the sign gave a residual below 1.4e-8. The [receipt](../experiments/channel.txt) uses all synthesized digits. The certificate checks positivity of the proposed states and the dual inequalities directly and repairs the residual.

For the tensor scan an unshifted test failed at three small directions. Add a real-contraction null form made from the skew part under block transpose of the regularized inverse, with regularizer .00001. Multipliers on the regularized low spectral approximation .001, .005, .01, .015, .02, .03, .05 and .1 gave approximate least eigenvalues .000505, .002523, .005041, .004256, .000076, −.008426, −.025699 and −.069662. These exploratory values came from real-pivot Hermitian elimination and bisection on [−.1,.1], 18 iterations. Only .01 enters the exact integer test in [RPA3](../PAIR.md).

Save the following original exploratory code as search.cpp in that same folder. The command is `clang++ -std=c++17 -O3 search.cpp -o search && ./search < orth > fit`. No random numbers. The score is the eight rows below the 1e-05 header. Floating-point trajectories may vary. Use the decimal array preserved in channel.py for the certificate.

```cpp
#include <cstdio>
#include <cmath>
#include <algorithm>
using namespace std;
const int M=72,N=8626;
using V=double[M];
double rows[N][9],vals[N][8];
double dot(const double *a,const double *b,int n=M){double t=0;for(int i=0;i<n;i++)t+=a[i]*b[i];return t;}
void corr(V x,double goal){double t=-goal;for(int j=0;j<8;j++) t+=x[j*9+j+1];for(int j=0;j<8;j++)x[j*9+j+1]-=t/8;}
double oracle(double*h,double*y,double t){
 double m=dot(h,h,8)/6,m1=sqrt(m);
 if(m1*6<=t){for(int j=0;j<8;j++)y[j]=h[j]/t; return 3*m/t;}
 double a=h[0]/sqrt(2)+h[1]/sqrt(6),b=-h[0]/sqrt(2)+h[1]/sqrt(6),c=-a-b;
 double d=h[2]/sqrt(2),e=h[3]/sqrt(2),f=h[4]/sqrt(2),g=h[5]/sqrt(2),p=h[6]/sqrt(2),q=h[7]/sqrt(2);
 double u=d*d+e*e,v=f*f+g*g,w=p*p+q*q;
 double det=a*b*c-u*c-v*b-w*a+2*(f*(d*p-e*q)+g*(e*p+d*q));
 double angle=acos(max(-1.,min(1.,det/(2*m*m1))))/3;
 double top=2*m1*cos(angle),bot=-2*m1*cos(1.047197551196597746-angle);
 if(-3*bot<=t){for(int j=0;j<8;j++)y[j]=h[j]/t;return 3*m/t;}
 bool rank1=(2*top+bot>=t);
 double r=rank1?top:bot;
 double den=3*(r*r-m),A=a*a+u+v,B=b*b+u+w,C=c*c+v+w;
 double yy[]={(A-B)/sqrt(2),(A+B-2*C)/sqrt(6),
     sqrt(2)*(-c*d+p*f+q*g),sqrt(2)*(-c*e+p*g-q*f),
     sqrt(2)*(-b*f+d*p-e*q),sqrt(2)*(-b*g+e*p+d*q),
     sqrt(2)*(-a*p+d*f+e*g),sqrt(2)*(-a*q+d*g-e*f)};
 for(int j=0;j<8;j++){
   y[j]=(yy[j]+r*h[j])/den;
   if(!rank1)y[j]=h[j]/t-(.5+1.5*r/t)*y[j];
 }
 return dot(h,y,8)-.5*t*dot(y,y,8);
}
double obj(V x,V gr,double t){
 fill(gr,gr+M,0.);
 double sum=0;
 for(int i=0;i<N;i++){
    double *r=rows[i],*y=vals[i],z[8];
    for(int j=0;j<8;j++)z[j]=dot(x+9*j,r,9)/r[0];
    sum+=r[0]*oracle(z,y,t);
    for(int k=0;k<8;k++)for(int j=0;j<9;j++)gr[9*k+j]+=y[k]*r[j];
 }
 corr(gr,0);
 return sum;
}
void search(V x,double t,int iter){
 V g,d,gg,y,v,s,xx;
 double H[M][M]={};
 for(int i=0;i<M;i++)H[i][i]=t+.002;
 double f=obj(x,g,t);int k=0;
 for(;k<iter;k++){
  double norm=sqrt(dot(g,g)); if(norm<1.e-8)break;
  for(int i=0;i<M;i++)d[i]=-dot(H[i],g);
  double line=1,ff;
  for(;;){
   for(int i=0;i<M;i++)xx[i]=x[i]+line*d[i];
   corr(xx,1);
   ff=obj(xx,gg,t);
   if(ff<=f+line*.001*dot(g,d)+1e-14||line<1e-12)break;
   line*=.5;
  }
  for(int i=0;i<M;i++){y[i]=gg[i]-g[i];s[i]=xx[i]-x[i];x[i]=xx[i];g[i]=gg[i];}
  f=ff; double den=dot(s,y);
  if(den<1e-23)break;
  for(int i=0;i<M;i++)v[i]=dot(H[i],y);
  double b=(den+dot(v,y))/(den*den);
  for(int i=0;i<M;i++)for(int j=0;j<M;j++)H[i][j]+=b*s[i]*s[j]-(v[i]*s[j]+v[j]*s[i])/den;
 }
 double gap=0;for(auto &z:vals)gap+=dot(z,z,8)*rows[&z-vals][0]*t/2;
 fprintf(stderr,"%d %.9g lower %.12f upper %.12f norm %.8g\n",k,t,f+gap,f+t/3,sqrt(dot(g,g)));
}
int main(){
 for(auto&r:rows)for(double &z:r)if(scanf("%lf",&z)!=1)return 1;
 V x={};corr(x,1);
 for(double t:{.1,.04,.015,.005,.002,.0007,.00025,.0001,.00003,.00001,.000003,.000001}){
   search(x,t,400);
   printf("%.13g\n",t);
   for(int i=0;i<M;i++)printf("%.17g%c",x[i],(i%9==8?'\n':' '));
   fflush(stdout);
 }
}
```
