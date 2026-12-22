// Second check of the two graph-dimension constants, written independently of the Python check.
// Compile with g++ -O2; no arguments.
// Lower bound: minimise alpha + delta + max_u min_{a <= alpha, d <= delta} I / log2(1/s) with s = u - a + d and
// I = H(s) - u H(a/u) - (1 - u) H(d/(1 - u)). Upper bound: least alpha with
// H(u) <= H(alpha) + (1 - u/2) H(min(1/2, alpha/(1 - u/2))) for all u.
#include <bits/stdc++.h>
using namespace std;
static double H(double x){ if(x<=0||x>=1) return 0; return -(x*log2(x)+(1-x)*log2(1-x)); }
static double w(double u,double a,double d){ double s=u-a+d; if(s>=1-1e-12) return 0; if(s<=1e-12) return 1e9;
  double I=H(s)-u*H(a/u)-(1-u)*H(d/(1-u)); if(I<0) I=0; return I/log2(1/s); }
static double inner(double u,double al,double de){ // min over the rectangle, grid then coordinate refinement
  if(u<=al||1-u<=de) return 0; double A=min(al,u),D=min(de,1-u); int n=60; double best=1e9,ba=0,bd=0;
  for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double a=A*i/n,d=D*j/n,v=w(u,a,d); if(v<best){best=v;ba=a;bd=d;}}
  double sa=A/n,sd=D/n; for(int it=0;it<60;it++){ bool imp=false; for(int di=-1;di<=1;di++)for(int dj=-1;dj<=1;dj++){ double a=min(A,max(0.0,ba+di*sa)),d=min(D,max(0.0,bd+dj*sd)),v=w(u,a,d); if(v<best-1e-15){best=v;ba=a;bd=d;imp=true;}} if(!imp){sa/=2;sd/=2;} }
  return best; }
static double J(double al,double de,double*wu){ double worst=0; for(int k=1;k<400;k++){ double u=k/400.0, v=inner(u,al,de); if(v>worst){worst=v; if(wu)*wu=u;} } return worst; }
int main(){
  double best=9,ba=0,bd=0;
  for(double al=0.15;al<=0.27;al+=0.01) for(double de=0.08;de<=0.20;de+=0.01){ double t=al+de+J(al,de,nullptr); if(t<best){best=t;ba=al;bd=de;} }
  double st=0.005; for(int it=0;it<14;it++){ bool imp=false; for(int di=-1;di<=1;di++)for(int dj=-1;dj<=1;dj++){ double al=ba+di*st,de=bd+dj*st,t=al+de+J(al,de,nullptr); if(t<best-1e-12){best=t;ba=al;bd=de;imp=true;}} if(!imp) st/=2; }
  double wu=0, j=J(ba,bd,&wu);
  printf("lower: min total %.5f at alpha=%.4f delta=%.4f pin=%.5f worst u=%.3f -> R >= %.4f (a+b)\n",best,ba,bd,j,wu,1/best);
  auto ok=[&](double al){ for(int k=1;k<20000;k++){ double u=k/20000.0, x=al/(1-u/2); if(H(u)>H(al)+(1-u/2)*H(min(0.5,x))+1e-15) return false;} return true; };
  double lo=0.05,hi=0.2; for(int it=0;it<60;it++){ double mid=(lo+hi)/2; if(ok(mid)) hi=mid; else lo=mid; }
  printf("upper: alpha* = %.6f -> R <= %.4f (a+b)\n",hi,1/(2*hi));
}
