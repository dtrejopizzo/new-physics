/* Fixed finite model. Input is hexadecimal binary64 from the companion driver.
   No allocation, file I/O, user commands, BLAS, or library trigonometry. */
#include <stdio.h>
#include <math.h>
#include <float.h>
#include <fenv.h>
#include <string.h>
#include <stdlib.h>

enum { R=384, M=40, N=2*R+1, W=N+4, L=W*W, D=1152 };
typedef struct { double re,im; } pair;
static double c[D],s[D],p[L],r[L],cc[L],ss[L];
static pair rot,x[3][W],b[W],z0[W],free_out[L],yh[L],base0[L],baseh[L];
static double total[8];
static inline pair add(pair a,pair b){return (pair){a.re+b.re,a.im+b.im};}
static inline pair sub(pair a,pair b){return (pair){a.re-b.re,a.im-b.im};}
static inline pair mul(pair a,pair b){return (pair){a.re*b.re-a.im*b.im,a.im*b.re+a.re*b.im};}
static inline pair star(pair a){return (pair){a.re,-a.im};}
static inline double norm2(pair a){return a.re*a.re+a.im*a.im;}
static double get(void){
    double d;
    if(scanf("%la",&d)!=1 || !isfinite(d) || fabs(d)>2.)exit(2);
    return d;
}
static pair read_pair(void){double a=get(),b=get();return (pair){a,b};}
static inline int proj(int j,int i){return i==j && abs(j-2-R)<=M;}
static inline double near4(const double *u,int k,int h){
    return u[k-1]+u[k+1]+u[k-h]+u[k+h];
}
/* D0=2P-I. Z=(A^2+1000(AD0+D0A))/16064, with open edges.
   Apply the free stencil first, then remove the cross-band edges. */
static void step(double *restrict prev,const double *restrict now,int h,double f){
    const int d=h?4:2, end=h?N+2:3;
    for(int j=2;j<end;j++){
        int edge=h && (j==2 || j==N+1);
        for(int i=2;i<N+2;i++){
            int k=j*h+i, degree=d-edge-(i==2 || i==N+1);
            double a=now[k-1]+now[k+1];
            double b=now[k-2]+now[k+2]+degree*now[k];
            if(h){
                a+=now[k-h]+now[k+h];
                b+=now[k-2*h]+now[k+2*h]+
                   2.*(now[k-h-1]+now[k-h+1]+now[k+h-1]+now[k+h+1]);
            }
            prev[k]=(4.*b+4000.*a)*f-prev[k];
        }
    }
    if(h){
        for(int i=R+2-M;i<=R+2+M;i++){
            int k=i*(h+1);
            double d=(4000.*now[k])*f;
            prev[k]-=(4000.*near4(now,k,h))*f;
            prev[k-1]-=d; prev[k+1]-=d; prev[k-h]-=d; prev[k+h]-=d;
        }
    }
}
static void propagate(const pair *in,pair *out,int h){
    int len=h?L:W, end=h?N+2:3;
    for(int im=0;im<=1;im++){
        double *prev=p,*now=r;
        for(int i=0;i<len;i++){
            prev[i]=0.; now[i]=im?in[i].im:in[i].re;
            cc[i]=c[0]*now[i]; ss[i]=s[0]*now[i];
        }
        for(int k=1;k<D;k++){
            step(prev,now,h,(k==1?1.:2.)/16064.);
            for(int j=0;j<len;j++){cc[j]+=c[k]*prev[j];ss[j]+=s[k]*prev[j];}
            double *tmp=prev; prev=now; now=tmp;
        }
        for(int j=2;j<end;j++)for(int i=2;i<N+2;i++){
            int k=j*h+i;
            double a=h?near4(ss,k,h):ss[k-1]+ss[k+1];
            double v=((h && proj(j,i))?ss[k]:-ss[k])-.002*a;
            if(im)out[k]=mul(rot,add(out[k],(pair){v,cc[k]}));
            else out[k]=(pair){cc[k],-v};
        }
    }
}
static double mass(const pair *x,int n){
    double a=0.;
    for(int i=0;i<n;i++)a+=norm2(x[i]);
    return a;
}
static pair launch[L];
static void trial(int m){
    pair z[W]={{0.,0.}};
    propagate(x[m],z,0);
    for(int j=2;j<N+2;j++)for(int i=2;i<N+2;i++){
        int k=j*W+i;
        launch[k]=mul(x[m][j],b[i]); free_out[k]=mul(z[j],z0[i]);
    }
    propagate(launch,yh,W);
    double mi=mass(launch,L),mh=mass(yh,L),mb=mass(free_out,L);
    if(fabs(mi-mh)>1e-8 || fabs(mi-mb)>1e-8)exit(3);
    if(!m){memcpy(baseh,yh,sizeof yh);memcpy(base0,free_out,sizeof free_out);}
    pair cross={0,0};
    memset(total,0,sizeof total);
    for(int j=2;j<N+2;j++)for(int i=2;i<N+2;i++){
        int k=j*W+i,l=L-1-k;
        pair u=add(yh[k],free_out[l]),v=sub(yh[k],free_out[l]);
        if(abs(j-R-2)>M && abs(i-R-2)>M){
            total[0]+=norm2(u); total[1]+=norm2(v);
            total[2]+=norm2(add(free_out[k],free_out[l]));
            total[3]+=norm2(add(sub(baseh[k],base0[l]),mul((pair){.5,-.5},v)));
            cross=add(cross,mul(star(sub(baseh[k],base0[l])),v));
        }else{total[4]+=norm2(yh[k]);total[5]+=norm2(free_out[k]);}
        if(proj(j,i))total[6]+=norm2(yh[k]);
    }
    double q=1.-mi+.5*(total[4]+total[5])+.25*total[0];
    if(fabs(q+.25*total[1]-1.)>1e-8)exit(4);
    printf("%d %.12f %.12f %.12f %.12f %.12f %.12f %.12f %.12f %.12f %.12f\n",
        m,1.-mi,total[4],total[5],.25*total[0],q,1.-mi+total[5]+.25*total[2],
        total[6],.25*cross.re,.25*cross.im,.25*total[3]);
}
int main(void){
    if(FLT_RADIX!=2 || DBL_MANT_DIG!=53 || FLT_EVAL_METHOD!=0 ||
       fegetround()!=FE_TONEAREST)return 1;
    rot=read_pair();
    for(int k=0;k<D;k++){c[k]=get();s[k]=get();}
    for(int m=0;m<3;m++)for(int n=1;n<=R;n++)x[m][R+2-n]=read_pair();
    for(int n=1;n<=R;n++)b[R+2+n]=x[0][R+2-n];
    propagate(b,z0,0);
    for(int m=0;m<3;m++)trial(m);
    return fetestexcept(FE_INVALID|FE_DIVBYZERO|FE_OVERFLOW)?5:0;
}
