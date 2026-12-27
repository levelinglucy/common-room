/* 5-digit Kaprekar, literal routine, uniform ordered words (B^5 - B nonconstant).
   For base B: map on gap pairs (u,v) by literal sort+subtract; word weight per (u,v) by counting
   sorted tuples with multinomials; then T (arrival time) and cycle label per pair.
   Output: B, maxT, Pr(T>=B/25), E[T]/B, weight per cycle (length:share). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
int B;
static void Kmap(int u,int v,int*ou,int*ov){
  int a[5]={u,v,0,0,0}; /* sorted desc: u>=v>=0 */
  ll D=0,A=0,p=1; for(int i=0;i<5;i++){D=D*B+a[i];} for(int i=4;i>=0;i--){A=A*B+a[i];}
  ll n=D-A; int d[5]; for(int i=0;i<5;i++){d[i]=n%B;n/=B;}
  for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)if(d[j]>d[i]){int t=d[i];d[i]=d[j];d[j]=t;}
  *ou=d[0]-d[4]; *ov=d[1]-d[3]; (void)p;
}
static double fact[6]={1,1,2,6,24,120};
int main(int argc,char**argv){
  for(B=atoi(argv[1]);B<=atoi(argv[2]);B+=(argc>3?atoi(argv[3]):1)){
    int N=B*B; int*f=malloc(sizeof(int)*N); double*w=calloc(N,sizeof(double));
    for(int u=1;u<B;u++)for(int v=0;v<=u;v++){int a,b;Kmap(u,v,&a,&b);f[u*B+v]=a*B+b;}
    if(getenv("NOW")) goto skip; /* weights: sorted d1>=d2>=d3>=d4>=d5, d5=0 shifted, times (B-u) translations */
    for(int u=1;u<B;u++){
      for(int d4=0;d4<=u;d4++)for(int d2=d4;d2<=u;d2++)for(int d3=d4;d3<=d2;d3++){
        int t[5]={u,d2,d3,d4,0}; double m=120; int i=0;
        while(i<5){int j=i;while(j<5&&t[j]==t[i])j++; m/=fact[j-i]; i=j;}
        w[u*B+(d2-d4)]+=m*(B-u);
      }
    }
    skip:; /* cycles + depth */
    int*st=calloc(N,sizeof(int)); int*dep=malloc(sizeof(int)*N); int*lab=malloc(sizeof(int)*N);
    int ncyc=0,clen[64]; int*path=malloc(sizeof(int)*N);
    for(int s=0;s<N;s++){ if(s/B==0||s%B>s/B)continue; if(st[s])continue;
      int k=0,x=s; while(!st[x]){st[x]=1;path[k++]=x;x=f[x];}
      if(st[x]==1){ /* new cycle */ int i=0;while(path[i]!=x)i++; int L=k-i; clen[ncyc]=L;
        for(int j=i;j<k;j++){dep[path[j]]=0;lab[path[j]]=ncyc;st[path[j]]=2;} ncyc++; k=i;}
      for(int j=k-1;j>=0;j--){int y=path[j];dep[y]=dep[f[y]]+1;lab[y]=lab[f[y]];st[y]=2;}
    }
    double tot=1e-300,tail=0,ET=0,cw[64]={0}; int mx=0;
    for(int u=1;u<B;u++)for(int v=0;v<=u;v++){int s=u*B+v; double ww=w[s]; tot+=ww;
      if(dep[s]>mx)mx=dep[s]; if(25*dep[s]>=B)tail+=ww; ET+=ww*dep[s]; cw[lab[s]]+=ww;}
    printf("%d maxT %d tail25 %.10f ET/B %.8f tot-ok %d cycles",B,mx,tail/tot,ET/tot/B,(ll)(tot+0.5)==(ll)B*B*B*B*B-B);
    for(int c=0;c<ncyc;c++)printf(" %d:%.0f",clen[c],cw[c]); printf("\n"); fflush(stdout);
    free(f);free(w);free(st);free(dep);free(lab);free(path);
  }
}
