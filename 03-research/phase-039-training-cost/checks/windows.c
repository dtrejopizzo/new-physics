/* Two Fourier windows on coherent edge zero. Builds on cover.c.
   Midpoint and endpoint scales are fixed by windows.py. Integers on input are in units 10^-17.
   DP data have units 10^-12. No floating arithmetic. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <inttypes.h>
#include <string.h>
typedef int64_t I;
typedef __int128 W;
#define N 8626
#define NN 1537
#define S 16384LL
#define U 1000000000000LL
#define R (100000LL*U)
#define DEN (100000LL*S*S)
#define PRICE 1LL
static I CAP;
static int restrict_tail;
#define FINE 180
typedef struct {I f[9];} Mat;
typedef struct {I p,g,r;} Cell;
static Mat E[N],H[N],B[N],Q;
static W T[9];
static I Y[N];
static Cell row[16][N];
static I d0[2*NN],d1[2*NN],plain[2*NN];
static I dp[NN][2],tmp[NN][2];
static I fast[NN],work[NN];
static I boxes,raw,coarse,fine,priced,tests,top;
static void require(int x){if(!x)exit(3);}
static I mx(I a,I b){return a>b?a:b;}
static I ab(I a){return a<0?-a:a;}
static I ceildiv(W a,W b){
    W t=a/b+(a%b>0);
    require(t>=-8000000000000000000LL && t<=8000000000000000000LL);
    return (I)t;
}
static W dot(const Mat *m,const Mat *w){
    W a=0;for(int i=0;i<9;i++) a+=(W)m->f[i]*w->f[i]; return a;
}
static Mat outer(I *v){
    I a=v[0],b=v[1],c=v[2],d=v[3];
    Mat out={{S*S,a*a+b*b,c*c+d*d,2*a*S,-2*b*S,2*c*S,-2*d*S,2*(a*c+b*d),2*(b*c-a*d)}};return out;
}

/* Index t is the sum of the two grid indices. Collect linear prefixes
   in t at one gap, evaluated even for indices between grid midpoints. */
static void bins(int n,Cell *r,int m,I G,I gap,int sign,I *out){
    int l=2*m-1;
    memset(d0,0,l*sizeof(I));memset(d1,0,l*sizeof(I));
    for(int i=0;i<n;i++){
        I v=gap*(2*G*r[i].g+(m-1)*r[i].p)+2*sign*G*G*r[i].r;
        if(v<=0)continue;
        I k=gap*r[i].p;
        int end=v>=k*(l-1)?l-1:(int)(v/k);
        d0[end]+=v;d1[end]+=k;
    }
    I a=0,b=0;
    for(int t=l-1;t>=0;t--){a+=d0[t];b+=d1[t];out[t]=a-t*b;}
}
/* For unpriced transitions successive row maximizers are monotone. */
static void plainrow(int l,int h,int a,int b){
    if(l>h)return;
    int j=(l+h)/2,idx=a;
    I z=INT64_MIN;
    for(int i=a;i<=j && i<=b;i++){
        I y=fast[i]+(j-i)*plain[i+j];
        if(y>z){idx=i;z=y;}
    }
    work[j]=z;
    plainrow(l,j-1,a,idx);
    plainrow(j+1,h,idx,b);
}
#define NG 32
static I gaps[NG],val[2][NG][2*NN],slope[2][NG][2*NN];
static int grp[NN];
static I calls;
static void table(int n,Cell *r,int m,I G){
    int count=0;
    for(int a=0,b;a<m-1;a=b){
        b=a+1+a/3;
        if(b>=m)b=m-1;
        require(count+1<NG);
        gaps[count]=a;
        for(int d=a;d<b;d++)grp[d]=count;
        if(b==m-1)grp[b]=count;
        for(int t=0;t<2;t++){
            I *x=val[t][count],*y=val[t][count+1];
            if(a==0)bins(n,r,m,G,a,2*t-1,x);
            bins(n,r,m,G,b,2*t-1,y);
            for(int j=0;j<2*m-1;j++){
                I z=y[j]-x[j];
                slope[t][count][j]=z/(b-a)+(z%(b-a)>0);
            }
        }
        count++;
    }
}
/* Select bands on a subgrid by exact prefix and suffix upper values. */
#define STRIDE 6
#define NC 257
static I prefix[8][NC][2],suffix[NC][2],buf[NC][2];
static inline void shift(int i,int j,I *q,I *x,I *w){
    int d=j-i,t=j+i,s=grp[d];
    I z=d-gaps[s];*q=d*plain[t];
    *x=val[0][s][t]+z*slope[0][s][t];
    *w=val[1][s][t]+z*slope[1][s][t];
}
static int mn(int a,int b){return a<b?a:b;}
static I banded(int m,I bonus,I P,I target){
    int q=STRIDE,l=(m-1)/q,low[8],high[8];
    require(l<NC && l*q==m-1);
    I allowance=ceildiv((W)P*q*q,4);
    for(int i=0;i<=l;i++){
        for(int c=0;c<2;c++){
            prefix[0][i][c]=dp[q*i][c];
            suffix[i][c]=i==l?bonus:0;
        }
    }
    for(int k=1;k<8;k++){
        for(int j=0;j<=l;j++){
            I a=INT64_MIN,b=INT64_MIN;
            for(int i=0;i<=j;i++){
                I z,x,w;
                shift(i*q,j*q,&z,&x,&w);
                I *r=prefix[k-1][i];
                a=mx(a,mx(r[0]+z,r[1]+x));
                b=mx(b,mx(r[1]+z,r[0]+w));
            }
            prefix[k][j][0]=a;prefix[k][j][1]=b;
        }
    }
    for(int k=7;k>=0;k--){
        int a=l+1,b=-1;
        for(int i=0;i<=l;i++)for(int j=0;j<2;j++){
            if(prefix[k][i][j]+suffix[i][j]+allowance>=target){
                a=mn(a,i);b=(int)mx(b,i);
            }
        }
        if(b<0)return target;
        low[k]=(int)mx(0,a*q-q/2-1);high[k]=mn(m-1,b*q+q/2+1);
        if(k==0)break;
        for(int i=0;i<=l;i++){
            I u=INT64_MIN,v=INT64_MIN;
            for(int j=i;j<=l;j++){
                I z,x,w;
                shift(i*q,j*q,&z,&x,&w);
                u=mx(u,mx(suffix[j][0]+z,suffix[j][1]+w));
                v=mx(v,mx(suffix[j][1]+z,suffix[j][0]+x));
            }
            buf[i][0]=u;buf[i][1]=v;
        }
        memcpy(suffix,buf,(l+1)*2*sizeof(I));
    }
    for(int k=1;k<8;k++){
        low[k]=(int)mx(low[k],low[k-1]);
        for(int j=low[k];j<=high[k];j++){
            I a=INT64_MIN,b=INT64_MIN;
            int h=mn(j,high[k-1]);
            if(h<low[k-1])return target;
            for(int i=low[k-1];i<=h;i++){
                I z,x,w;
                shift(i,j,&z,&x,&w);
                a=mx(a,mx(dp[i][0]+z,dp[i][1]+x));
                b=mx(b,mx(dp[i][1]+z,dp[i][0]+w));
            }
            tmp[j][0]=a;tmp[j][1]=b;
        }
        if(low[k]>high[k])return target;
        memcpy(dp+low[k],tmp+low[k],(high[k]-low[k]+1)*2*sizeof(I));
    }
    I best=target;
    for(int i=low[7];i<=high[7];i++)best=mx(best,mx(dp[i][0],dp[i][1])+(i==m-1?bonus:0));
    return best;
}
static W pold[NN],pnew[NN];
static int SG,extended,chart;
static I ps[NN],hs[NN];
static void cubicrow(int l,int h,int a,int b,I G,I O){
    if(l>h)return;
    int j=(l+h)/2,idx=a;
    I J=j-O;
    W high=0;
    for(int i=a;i<=j && i<=b;i++){
        I L=i-O;
        I aa=400*G+9*SG*(L+J);
        I bb=200*G*(L+J)+6*SG*(L*L+L*J+J*J);
        I t=(bb+O*aa)/aa;
        require(0<=t && t<=2*O); /* intersection of two tangents */
        W x=pold[i]+(j-i)*((W)aa*hs[t]-(W)bb*ps[t]);
        if(i==a || x>high){idx=i;high=x;}
    }
    pnew[j]=high;
    cubicrow(l,j-1,a,idx,G,O);
    cubicrow(j+1,h,idx,b,G,O);
}
static I cubic(int n,Cell *r,I G){
    /* Split each in-range retained ratio onto adjacent grid nodes.
       ps[t],hs[t] are suffix sums at indices strictly greater than t. */
    int O=extended?15*G:7*G/2,m=2*O+1;
    require(m<=NN && (G%2)==0);
    I P=0,H=0;
    memset(ps,0,m*sizeof(I));memset(hs,0,m*sizeof(I));
    for(int i=0;i<n;i++){
        I p=r[i].p,h=G*r[i].g;P+=p;H+=h;
        if(h<=-O*p)continue;
        if(h>=O*p){ps[m-2]+=p;hs[m-2]+=h;continue;}
        I k=(h+O*p)/p;
        I f=h-(k-O)*p;
        ps[k]+=f;hs[k]+=(k+1-O)*f;
        if(k){ps[k-1]+=p-f;hs[k-1]+=(k-O)*(p-f);}
    }
    for(int i=m-2;i>=0;i--){ps[i]+=ps[i+1];hs[i]+=hs[i+1];}
    for(int i=0;i<m;i++){
        I z=i-O;
        pold[i]=(W)z*((400*G+9*SG*z)*(W)H-(200*G+6*SG*z)*(W)z*P);
    }
    int cut=O-7*G/2;
    /* For the extreme test the first pass restricts the final node.
       The second pass restricts the initial node. */
    W best=0,first[NN];
    memcpy(first,pold,m*sizeof(W));
    for(int leg=0;leg<=restrict_tail;leg++){
        if(leg)memcpy(pold,first,m*sizeof(W));
        for(int k=1;k<8;k++){
            cubicrow(0,m-1,0,(k==1 && leg)?cut:m-1,G,O);
            memcpy(pold,pnew,m*sizeof(W));
        }
        int start=restrict_tail && !leg?m-1-cut:0;
        for(int i=start;i<m;i++) if(pold[i]>best)best=pold[i];
    }
    return ceildiv(best+(extended?84:58)*(W)G*P,200*G*G*G);
}
static I upper(int n,Cell *r,I charge,int pay,int G,int A,I base){
    if(SG)return cubic(n,r,G);
    int O=G*A,m=2*O+1;
    require(m<=NN && G<=192 && A==4);
    I P=0,g=0,y=0,cost=0,cost2=0,gg=0,yy=0;
    for(int i=0;i<n;i++){
        P+=r[i].p;g+=r[i].g;y+=r[i].r;
        gg+=ab(r[i].g);yy+=ab(r[i].r);
        require(P<=20*U && gg<=20*U && yy<=U/10);
        I v=ab(r[i].g)-A*r[i].p;
        if(v>0){
            I d=ceildiv((W)v*v,r[i].p);
            if(r[i].g<0)cost+=d;else cost2+=d;
        }
    }
    if(G>48 && (P>3*U/2 || gg>3*U/2))return 1000*U;
    bins(n,r,m,G,1,0,plain);
    for(int i=0;i<m;i++){
        I z=i-O,a=z*(2*G*g-z*P);
        if(i==0)a+=cost*G*G;
        fast[i]=a;
        dp[i][0]=a-G*G*y;dp[i][1]=a+G*G*y;
    }
    I best=INT64_MIN;
    if(pay){
        calls++;
        table(n,r,m,G);
        require(ab(base)<5*U);
        I target=(-base-charge-20000000LL)*G*G;
        best=banded(m,cost2*G*G,P,target);
        return ceildiv(4*(W)best+P,4*G*G)+charge;
    }else{
        for(int k=1;k<8;k++){
            plainrow(0,m-1,0,m-1);
            memcpy(fast,work,m*sizeof(I));
        }
        if(restrict_tail){
            require((7*G)%2==0);
            int cut=O-7*G/2;
            for(int i=m-1-cut;i<m;i++)best=mx(best,fast[i]+(i==m-1?cost2*G*G:0));
            for(int i=0;i<=cut;i++)fast[i]=dp[i][0]+G*G*y;
            for(int k=1;k<8;k++){
                plainrow(0,m-1,0,k==1?cut:m-1);
                memcpy(fast,work,m*sizeof(I));
            }
        }
    }
    for(int i=0;i<m;i++)best=mx(best,fast[i]+(i==m-1?cost2*G*G:0));
    return ceildiv(4*(W)best+P,4*G*G)+pay*charge;
}
static I peak(I a,I b,I u){
    I z=ab(a-b);
    if(z>=4*u)return mx(a,b);
    return ceildiv((W)8*u*(a+b+2*u)+(W)z*z,16*u);
}
static I combine(I *v,I da,I db){
    I f[16];memcpy(f,v,sizeof(f));
    for(int j=0;j<4;j++){
        I h=j<2?da:db;
        I c=ceildiv(-T[j<2?1:2]*h*h,(W)DEN*1000000);
        for(int t=0;t<(8>>j);t++)f[t]=peak(f[2*t],f[2*t+1],c);
    }
    return f[0];
}
static void corners(Mat *m,I *v,int j,I da,I db){
    I u[4];
    for(int k=0;k<4;k++)u[k]=v[k]+((j>>k)&1?1:-1)*(k<2?da:db);
    *m=outer(u);
}
static int box(I *v,I da,I db,int depth){
    boxes++;top=mx(top,depth);
    if(extended){
        /* For chart 1, FGW5 already tests the central codebooks. */
        restrict_tail=chart==1 && ab(v[0])+da<=5*S/8 && ab(v[1])+da<=5*S/8;
    }
    Mat m[16]; I a[16],f[16],charge=-PRICE*1327*(U/10000000);
    I D=2*da*da,F=2*db*db;
    for(int j=0;j<16;j++){
        corners(m+j,v,j,da,db);
        W z=0;for(int i=0;i<9;i++)z+=T[i]*m[j].f[i];
        a[j]=ceildiv(z,(W)DEN*1000000);
        m[j].f[1]-=D;m[j].f[2]-=F;
    }
    if(combine(a,da,db)<0){raw++;return 1;}
    if(depth<2)return 0;
    int n=0;
    for(int i=0;i<N;i++){
        int keep=1;
        W de=(W)D*E[i].f[1]+(W)F*E[i].f[2];
        for(int j=0;j<16;j++){
            W p=dot(E+i,m+j);
            if(p<=0 || 20*p<9*de){keep=0;break;}
            I pp=(I)(p/DEN),g=(I)(dot(H+i,m+j)/DEN);
            if(pp<1 || ab(g)>15*pp){keep=0;break;}
            row[j][n]=(Cell){pp,g,Y[i]};
        }
        if(!keep){charge+=ab(Y[i]);continue;}
        for(int j=0;j<16;j++)a[j]+=ceildiv(-dot(B+i,m+j),DEN);
        if(i==N-1){
            for(int j=0;j<16;j++)a[j]+=ceildiv((W)(SG?211:200)*row[j][n].g*row[j][n].g,200*row[j][n].p);
            charge+=ab(Y[i]);
        }else n++;
    }
    int stage=0;
    for(int j=0;j<16;j++){
        tests++;
        /* Allow the truncation of every retained signed slope and price. */
        I base=a[j]+(extended?390:147)*N;
        f[j]=base+upper(n,row[j],0,0,extended?10:SG?16:12,4,base);
        if(f[j]>=0){
            stage=mx(stage,1);
            f[j]=base+upper(n,row[j],0,0,extended?26:SG?52:46,4,base);
            if(f[j]>=0 && depth>=(extended?5:6))f[j]=base+upper(n,row[j],0,0,extended?48:SG?(SG>0?192:112):140,4,base);
            if(!SG && !restrict_tail && f[j]>=0 && charge<0 && depth>=8){
                stage=2;
                f[j]=base+upper(n,row[j],charge,1,FINE,4,base);
            }
        }
        if(f[j]>=0){
            return 0;
        }
    }
    if(combine(f,da,db)>=0)return 0;
    if(stage==2)priced++;else if(stage)fine++;else coarse++;
    return 1;
}
static void rec(I *v,I da,I db,int depth){
    if(box(v,da,db,depth))return;
    require(depth<12 && da%2==0 && db%2==0);
    for(int j=0;j<16;j++){
        I u[4];for(int k=0;k<4;k++)u[k]=v[k]+((j>>k)&1?1:-1)*(k<2?da:db)/2;
        rec(u,da/2,db/2,depth+1);
    }
}
static I readunit(void){
    I z;
    require(scanf("%" SCNd64,&z)==1 && z>=-2*R && z<=2*R);
    return z;
}
/* Small controls for unpriced monotonicity, price increments, clipping and bands. */
static void selftest(void){
    Cell r[]={{900,-4200,-400},{1200,1500,3000},{2300,-1400,-1900},
              {4100,6000,7000},{3500,12000,-5000},{2400,-4800,0},{2000,14000,800}};
    int n=7,m=49,G=6;
    I P=0,g=0,y=0,L=0,Ri=0,prev[49][2],nxt[49][2];
    for(int k=0;k<n;k++){
        P+=r[k].p;g+=r[k].g;y+=r[k].r;
        I q=ab(r[k].g)-4*r[k].p;
        if(q>0){
            I d=ceildiv((W)q*q,r[k].p);
            if(r[k].g<0)L+=d;else Ri+=d;
        }
    }
    require(L>0 && Ri>0);
    bins(n,r,m,G,1,0,plain);
    table(n,r,m,G);
    int strict=0;
    for(int j=0;j<m;j++)for(int i=0;i<=j;i++){
        I e[3];shift(i,j,&e[1],&e[0],&e[2]);
        for(int t=-1;t<=1;t++){
            I exact=0;
            for(int k=0;k<n;k++)exact+=mx(0,(j-i)*(2*G*r[k].g+(m-1-j-i)*r[k].p)+2*t*G*G*r[k].r);
            require(e[1+t]>=exact && ((i!=j && t!=0)||e[1+t]==exact));
            strict+=e[1+t]>exact;
        }
    }
    require(strict>0);
    for(int i=0;i<m;i++){
        I z=i-4*G,v=z*(2*G*g-z*P)+(i==0?L*G*G:0);
        fast[i]=v;dp[i][0]=v-G*G*y;dp[i][1]=v+G*G*y;
    }
    memcpy(prev,dp,sizeof(prev));
    for(int k=1;k<8;k++){
        plainrow(0,m-1,0,k==1?3:m-1);
        for(int j=0;j<m;j++){
            I z=INT64_MIN;
            nxt[j][0]=nxt[j][1]=INT64_MIN;
            for(int i=0;i<=j;i++){
                I e[3];shift(i,j,&e[1],&e[0],&e[2]);
                if(k>1 || i<=3)z=mx(z,fast[i]+e[1]);
                for(int t=0;t<2;t++)for(int u=0;u<2;u++)
                    nxt[j][t]=mx(nxt[j][t],prev[i][u]+e[1+t-u]);
            }
            require(z==work[j]);
        }
        memcpy(prev,nxt,sizeof(prev));memcpy(fast,work,m*sizeof(I));
    }
    I best=INT64_MIN;
    for(int i=0;i<m;i++)best=mx(best,mx(prev[i][0],prev[i][1])+(i==m-1?Ri*G*G:0));
    /* This low cutoff keeps every path. The other cutoff rejects all paths. */
    require(banded(m,Ri*G*G,P,-1000000000LL)==best);
    memcpy(dp,prev,sizeof(prev));
    require(banded(m,Ri*G*G,P,1000000000LL)==1000000000LL);
    require(peak(0,0,7)==7 && peak(-1,7,1)==7 && peak(4,0,2)==5);
}
int main(int argc,char **argv){
    selftest();
    /* Compare the cubic grid with independently enumerated values. */
    for(SG=-1;SG<=1;SG+=2){
        Cell r[]={{9,-40,0},{12,2,0},{23,-14,0},{41,60,0},{35,120,0},{24,-48,0}};
        I test=cubic(6,r,6);
        require(test==(SG>0?786:766));
    }
    require(argc==2 || argc==3);CAP=atoll(argv[1]);
    restrict_tail=(CAP==954980);
    extended=argc==3;
    if(extended){
        chart=atoi(argv[2]);
        require(chart>=1 && chart<=3);
        SG=(CAP==957493)-(CAP==958747);
        require(SG!=0);
    }else SG=(CAP==957546)-(CAP==958800);
    require(SG || restrict_tail || CAP==958015 || CAP==958048);
    for(int j=0;j<9;j++){Q.f[j]=readunit();T[j]=-(W)CAP*Q.f[j];}
    I total[28]={0};
    for(int i=0;i<N;i++){
        for(int f=0;f<3;f++)for(int j=0;j<9;j++){
            I v=readunit();total[9*f+j]+=ab(v);
            require(total[9*f+j]<=2*R);
            (f==0?E+i:f==1?H+i:B+i)->f[j]=v;
            if(f==2)T[j]+=(W)1000000*v;
        }
        I y=readunit();total[27]+=ab(y);require(total[27]<=4*R);
        Y[i]=(I)(((W)PRICE*y)/100000000);
    }
    I v[4]={0};rec(v,extended?S:5*S/8,extended?S:5*S/2,0);
    I leaves=raw+coarse+fine+priced;
    require(15*boxes+1==16*leaves);
    printf("cap x 1e6 %"PRId64" boxes %"PRId64" leaves %"PRId64" depth %"PRId64" tests %"PRId64" raw coarse fine priced %"PRId64" %"PRId64" %"PRId64" %"PRId64" calls %"PRId64"\n",CAP,boxes,leaves,top,tests,raw,coarse,fine,priced,calls);
    return 0;
}
