/* Eight ordered centers with one binary response. No floating point. */
#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>
#include <stdlib.h>
#include <string.h>
#define G 96
#define O (14*G)
#define N (2*O+1)
#define M 8625
typedef __int128 Wide;
typedef int64_t Int;
static Int p[M],s[M],r[M],edge[N*(N+1)/2][3];
static Wide db[N],ds[N];
static Int dp[N][2],tmp[N][2];

static Int ceil13(Wide v){
    Wide a=G*G*10000; /* inputs 10^-17, outputs 10^-13 */
    Wide w=v/a+(v%a>0);
    if(w > 30000000000000000LL || w < -30000000000000000LL) exit(8);
    return (Int)w;
}

static void transitions(void){
    for(int gap=0;gap<N;gap++)for(int t=-1;t<=1;t++){
        memset(db,0,sizeof db); memset(ds,0,sizeof ds);
        for(int i=0;i<M;i++){
            /* Increment as the left grid index runs from 0 to N-gap-1. */
            Wide k=(Wide)2*gap*p[i];
            Wide b=(Wide)gap*((Wide)2*G*s[i]+(Wide)(2*O-gap)*p[i])
                 +(Wide)2*t*G*G*r[i];
            if(b<=0)continue;
            int end=N-gap;
            if(k && b<k*end)end=(int)((b+k-1)/k);
            db[0]+=b;ds[0]+=k;
            if(end<N-gap){db[end]-=b;ds[end]-=k;}
        }
        Wide u=0,v=0;
        for(int i=0;i<N-gap;i++){
            u+=db[i];v+=ds[i];
            int j=i+gap;
            edge[j*(j+1)/2+i][t+1]=ceil13(u-i*v);
        }
    }
}

static Int solve(int priced){
    Wide P=0,S=0,R=0;
    for(int i=0;i<M;i++){P+=p[i];S+=s[i];R+=r[i];}
    for(int i=0;i<N;i++)for(int a=0;a<2;a++){
        Wide z=i-O;
        dp[i][a]=ceil13(z*(2*G*S-z*P)+priced*(2*a-1)*G*G*R);
    }
    for(int j=1;j<8;j++){
        for(int q=0;q<N;q++)for(int b=0;b<2;b++){
            Int m=INT64_MIN;
            for(int i=0;i<=q;i++)for(int a=0;a<2;a++){
                Int val=dp[i][a]+edge[q*(q+1)/2+i][1+priced*(b-a)];
                if(val>m)m=val;
            }
            tmp[q][b]=m;
        }
        memcpy(dp,tmp,sizeof dp);
    }
    Int best=INT64_MIN;
    for(int i=0;i<N;i++)for(int a=0;a<2;a++)if(dp[i][a]>best)best=dp[i][a];
    return best;
}

int main(void){
    for(int i=0;i<M;i++){
        if(scanf("%" SCNd64 "%" SCNd64 "%" SCNd64,p+i,s+i,r+i)!=3)return 1;
        const Int bound=200000000000000000LL;
        if(p[i]<=0||p[i]>bound||s[i]<-bound||s[i]>bound||r[i]<-bound||r[i]>bound)return 2;
    }
    transitions();
    printf("%" PRId64 " %" PRId64 "\n",solve(0),solve(1));
    return 0;
}
