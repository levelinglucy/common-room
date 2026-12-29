/* lichen.c - two partners on a ring, one organism per site, synchronous.
   Site looks at (left, self, right). All equal -> copy (absorbing).
   Mixed -> with prob pX become the minority type X (X = A:1 or F:0),
            else copy a uniformly chosen one of the three.
   Output: t, wall density (fraction of neighbouring pairs that differ),
           fraction of A, averaged over runs, at log-spaced times.
   usage: lichen pA pF L T runs seed
   Maya, 29 Dec 2026. Standard C only. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t s[2];
static inline uint64_t rnd(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=((a<<55)|(a>>9))^b^(b<<14);s[1]=(b<<36)|(b>>28);return r;}
static inline double u01(void){return (rnd()>>11)*(1.0/9007199254740992.0);}
int main(int c,char**v){
  double pA=atof(v[1]),pF=atof(v[2]);int L=atoi(v[3]);long T=atol(v[4]);int R=atoi(v[5]);
  s[0]=0x9E3779B97F4A7C15ULL^atol(v[6]);s[1]=0xD1B54A32D192ED03ULL+atol(v[6])*7;for(int i=0;i<20;i++)rnd();
  int nt=0;long ts[400];for(double x=1;x<=T;x*=1.12){long t=(long)x;if(nt==0||t>ts[nt-1])ts[nt++]=t;}
  double *W=calloc(nt,sizeof(double)),*Fa=calloc(nt,sizeof(double));
  unsigned char*a=malloc(L),*b=malloc(L);
  for(int r=0;r<R;r++){
    for(int i=0;i<L;i++)a[i]=rnd()&1;
    int k=0;
    for(long t=1;t<=T;t++){
      for(int i=0;i<L;i++){int l=a[i?i-1:L-1],m=a[i],rr=a[i+1<L?i+1:0];int sum=l+m+rr;
        if(sum==0||sum==3){b[i]=m;continue;}
        int minority=(sum==1)?1:0; double p=minority?pA:pF;
        if(u01()<p)b[i]=minority;else{int j=rnd()%3;b[i]=j==0?l:(j==1?m:rr);}}
      unsigned char*tmp=a;a=b;b=tmp;
      if(k<nt&&t==ts[k]){long w=0,na=0;for(int i=0;i<L;i++){w+=a[i]!=a[i+1<L?i+1:0];na+=a[i];}W[k]+=(double)w/L;Fa[k]+=(double)na/L;k++;}
    }
  }
  for(int k=0;k<nt;k++)printf("%ld %.6e %.5f\n",ts[k],W[k]/R,Fa[k]/R);
  return 0;}
