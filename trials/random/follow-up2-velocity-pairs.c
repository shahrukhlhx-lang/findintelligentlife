/* A4: 29 velocities as two equal stars caught in turn: v = g +- K sin(2 pi f t + p). All periods 0.5 to 30 days; same for 1,000 shuffles. stdin: n, then t v e; argument: number of shuffles. mode 2: one star, v = g + K sin */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NP 16
#define NG 9
int n;double t[99],v[99],e[99],gm[NG];static unsigned long long s=88172645463325252ULL;static double rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)/9007199254740992.0;}
static double *S2,*SA;static long nf;double f0,df;
static double best(const double*vv,const double*ee,double*of,double*op,double*og,double*ok){double b=1e30;static float D[NG][99],D2[NG];float w[99];for(int i=0;i<n;i++)w[i]=1/(ee[i]*ee[i]);for(int g=0;g<NG;g++){D2[g]=0;for(int i=0;i<n;i++){D[g][i]=fabs(vv[i]-gm[g])*w[i];D2[g]+=D[g][i]*fabs(vv[i]-gm[g]);}}
 for(long j=0;j<nf;j++)for(int p=0;p<NP;p++){double f=f0+j*df;float a[99],ss=0;for(int i=0;i<n;i++){double x=f*t[i]+p/(2.0*NP);x-=floor(x);a[i]=((float*)SA)[(int)(x*4096)&4095];ss+=a[i]*a[i]*w[i];}for(int g=0;g<NG;g++){float sd=0;for(int i=0;i<n;i++)sd+=a[i]*D[g][i];float c=D2[g]-sd*sd/ss;if(c<b){b=c;if(of){*of=f;*op=p/(2.0*NP);*og=gm[g];*ok=sd/ss;}}}}return b;}
int main(int c,char**a){int N=atoi(a[1]);double P1=atof(a[2]),P2=atof(a[3]);scanf("%d",&n);double lo=1e9,hi=-1e9;for(int i=0;i<n;i++){scanf("%lf%lf%lf",t+i,v+i,e+i);if(t[i]<lo)lo=t[i];if(t[i]>hi)hi=t[i];}for(int i=0;i<n;i++)t[i]-=lo;for(int g=0;g<NG;g++)gm[g]=-40+5*g;SA=malloc(4096*sizeof(float));for(int i=0;i<4096;i++)((float*)SA)[i]=fabs(sin(2*M_PI*(i+.5)/4096));f0=1/P2;df=1/((hi-lo)*8);nf=(1/P1-f0)/df;double f,p,g,k,b=best(v,e,&f,&p,&g,&k);printf("frequencies %ld best chi2 %.1f period %.5f middle %.0f half swing %.1f\n",nf,b,1/f,g,k);int m=0;double mn=1e9;double vv[99],ee[99];int id[99];for(int r=0;r<N;r++){for(int i=0;i<n;i++)id[i]=i;for(int i=n-1;i>0;i--){int j=rnd()*(i+1);int q=id[i];id[i]=id[j];id[j]=q;}for(int i=0;i<n;i++){vv[i]=v[id[i]];ee[i]=e[id[i]];}double x=best(vv,ee,0,0,0,0);m+=x<=b;if(x<mn)mn=x;}printf("shuffles as good %d of %d, best shuffle %.1f\n",m,N,mn);
 /* named periods, near them only */ double pn[3]={2.7097,5.4194,1.35485};for(int q=0;q<3;q++){f0=1/(pn[q]*1.0006);nf=(1/(pn[q]*.9994)-f0)/df+1;b=best(v,e,&f,&p,&g,&k);printf("near %.4f: chi2 %.1f period %.5f middle %.0f half swing %.1f\n",pn[q],b,1/f,g,k);}}
