// Second check of the DS construction, written independently of the Python check.
//
// Compile with g++ -O2 -std=c++20. The argument selects the cases:
//   1   exhaustive cases (k, phi, ell) = (2,2,3), (2,2,5), (3,3,3), (3,2,4), (3,3,4)
//   2   exhaustive case (4,3,5)
//   3   play for (k, h, phi) = (9,3,7), (16,4,9)
//   4   play for (25,5,11), (36,6,13)
//   5   play for (49,7,15), (64,8,17)
//
// Exhaustive part: the largest closed set R of colour pairs is found with a work list (not by repeated
// sweeps), the pseudo-cube property of P is checked move by move, and DS(F) is found by peeling.
// Play part: for k = h^2 and phi = 2h + 1 the certificate S of the proof is maintained against an
// adversary that may recolour any index with any colour (more than the +-1 moves the proof needs). After
// every move the program checks that every set with h indices of its own colour keeps a witness on the
// correct side of S, and that no phi-set is completed.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef unsigned long long ull;
static int ipow(int a,int b){int r=1;while(b--)r*=a;return r;}
void partA(int k,int phi,int l){
  int N=ipow(l,k); vector<vector<int>> dig(N,vector<int>(k)); for(int a=0;a<N;a++){int x=a; for(int i=0;i<k;i++){dig[a][i]=x%l;x/=l;}}
  vector<int> pw(k,1); for(int i=1;i<k;i++)pw[i]=pw[i-1]*l;
  vector<vector<int>> Ks; for(int m=0;m<(1<<k);m++) if(__builtin_popcount(m)==phi){vector<int> K; for(int i=0;i<k;i++) if(m>>i&1)K.push_back(i); Ks.push_back(K);} 
  if((int)Ks.size()>=l){puts("too few colours");return;}
  vector<char> B(N,1); for(int a=0;a<N;a++) for(size_t c=0;c<Ks.size();c++){bool all=true; for(int i:Ks[c]) all&=dig[a][i]==(int)c+1; if(all)B[a]=0;}
  auto mv=[&](int a,int i,int s){int d=dig[a][i],e=(d+s+l)%l; return a+(e-d)*pw[i];};
  vector<char> R((size_t)N*N); vector<pair<int,int>> st; for(int a=0;a<N;a++)for(int b=0;b<N;b++){R[(size_t)a*N+b]=B[a]&&B[b]; if(!R[(size_t)a*N+b])st.push_back({a,b});}
  auto dead=[&](int a,int b){for(int i=0;i<k;i++)for(int s=-1;s<=1;s+=2)for(int u=-1;u<=1;u+=2) if(!R[(size_t)mv(a,i,s)*N+b]&&!R[(size_t)a*N+mv(b,i,u)]) return true; return false;};
  while(!st.empty()){auto [a,b]=st.back(); st.pop_back(); for(int i=0;i<k;i++)for(int s=-1;s<=1;s+=2){int x[2][2]={{mv(a,i,s),b},{a,mv(b,i,s)}}; for(auto&q:x) if(R[(size_t)q[0]*N+q[1]]&&dead(q[0],q[1])){R[(size_t)q[0]*N+q[1]]=0; st.push_back({q[0],q[1]});}}}
  ll cnt=0; set<int> firsts; for(int a=0;a<N;a++)for(int b=0;b<N;b++) if(R[(size_t)a*N+b]){cnt++;firsts.insert(a);}
  printf("A k=%d phi=%d l=%d: |R|=%lld start alive=%d",k,phi,l,cnt,(int)R[0]);
  if(!cnt){puts("");return;}
  // P closed? every (t,t',x,x') and every one of the 3k directions
  bool ok=true; for(int a=0;a<N&&ok;a++)for(int b=0;b<N&&ok;b++) if(R[(size_t)a*N+b]) for(int i=0;i<k;i++)for(int e=0;e<2;e++)for(int g=0;g<2;g++){ // x_i=t_i+e, x'_i=t'_i+g
      int s=e?1:-1,u=g?1:-1; int a2=mv(a,i,s), b2=mv(b,i,u);
      // legality: x_i in {t2,t2+1}
      int xi=(dig[a][i]+e)%l, yi=(dig[b][i]+g)%l; bool la=(xi==dig[a2][i]||xi==(dig[a2][i]+1)%l), lb=(yi==dig[b2][i]||yi==(dig[b2][i]+1)%l);
      if(!la||!lb) ok=false; if(!(R[(size_t)a2*N+b]||R[(size_t)a*N+b2])) ok=false; }
  // DS of F (coordinates T_1..T_k, X_1..X_k) by peeling each projection
  int best=0; vector<array<int,2>> F; for(int a:firsts) for(int e=0;e<(1<<k);e++) F.push_back({a,e});
  for(int m=1;m<(1<<(2*k));m++){ int sz=__builtin_popcount(m); if(sz<=best) continue; vector<int> C; for(int c=0;c<2*k;c++) if(m>>c&1)C.push_back(c);
    set<vector<int>> Z; for(auto&f:F){vector<int> z; for(int c:C) z.push_back(c<k?dig[f[0]][c]:(dig[f[0]][c-k]+(f[1]>>(c-k)&1))%l); Z.insert(z);} 
    bool ch=true; while(ch&&!Z.empty()){ch=false; for(size_t j=0;j<C.size();j++){ map<vector<int>,int> L; for(auto&z:Z){auto y=z;y[j]=-1;L[y]++;} for(auto it=Z.begin();it!=Z.end();){auto y=*it;y[j]=-1; if(L[y]==1){it=Z.erase(it);ch=true;}else ++it;}}}
    if(!Z.empty()) best=sz; }
  printf(" pseudo-cube on %d points: %s, DS(F)=%d (bound %d)\n",3*k,ok?"yes":"NO",best,k+phi-1); }
// Part B. colours: a colour is a phi-subset (as bitmask) or 0 = neutral; the cycle visits neutral colours between coloured ones. We let the adversary name the next colour freely (stronger than +-1 steps).
void partB(int k,int h,int phi,ll steps,unsigned seed){
  mt19937_64 g(seed); ull full=(k==64)?~0ull:((1ull<<k)-1); vector<ull> t[2]; t[0].assign(k,0);t[1].assign(k,0); ull S=g()&full; int maxh=0; ll newhigh=0;
  auto high=[&](int s){map<ull,ull> ag; for(int i=0;i<k;i++) if(t[s][i]) ag[t[s][i]]|=1ull<<i; vector<pair<ull,ull>> r; for(auto&p:ag) if(__builtin_popcountll(p.second)>=h) r.push_back(p); for(auto&p:ag) maxh=max(maxh,__builtin_popcountll(p.second)); return r;};
  auto rsub=[&](int i,ull must){ // random phi-subset containing i, preferring 'must'
    ull K=1ull<<i; while(__builtin_popcountll(K)<phi){ ull pool=(must&~K)?(must&~K):(full&~K); int r=g()%__builtin_popcountll(pool); while(r--)pool&=pool-1; K|=pool&-pool;} return K;};
  for(ll it=0;it<steps;it++){ int i=g()%k; ull nc[2]; for(int s=0;s<2;s++){ // greedy adversary: with prob 3/4 continue the largest unfinished pile containing i
      ull bestK=0;int bv=-1; map<ull,int> c; for(int j=0;j<k;j++) if(t[s][j]) c[t[s][j]]++; for(auto&p:c) if((p.first>>i&1)&&t[s][i]!=p.first&&p.second>bv){bv=p.second;bestK=p.first;} 
      int r=g()%8; if(bestK&&r<6) nc[s]=bestK; else if(r==6) nc[s]=0; else nc[s]=rsub(i,g()&g()&full);} 
    int s=(S>>i&1)?1:0; // i in S: move side 2 (index 1); else move side 1 (index 0)
    t[s][i]=nc[s]; auto after=high(s); auto other=high(1-s);
    // fixed witnesses of the other side
    ull W=0; for(auto&p:other){ ull c=p.first&~p.second&(s==1?S:~S); if(!c){printf("B FAIL: other side lost witness\n");return;} W|=c&-c; }
    for(auto&p:after){ ull c=p.first&~p.second&(s==1?~S:S); if(!c){ newhigh++; ull free=p.first&~p.second&~W; if(!free){printf("B FAIL: no free witness k=%d h=%d phi=%d step %lld\n",k,h,phi,it);return;} ull w=free&-free; if(s==1) S&=~w; else S|=w; } if(p.second==p.first){printf("B FAIL: complete set\n");return;} } }
  printf("B k=%d h=%d phi=%d: %lld steps survived, new high sets %lld, largest pile %d < phi; gives M(%d,%d)>=%d\n",k,h,phi,steps,newhigh,maxh,k+phi-1,k+phi-1,3*k); }
int main(int c,char**v){ int part=atoi(v[1]); if(part==1){partA(2,2,3);partA(2,2,5);partA(3,3,3);partA(3,2,4);partA(3,3,4);} if(part==2){partA(4,3,5);} if(part==3){partB(9,3,7,3000000,1);partB(16,4,9,2000000,2);} if(part==4){partB(25,5,11,1500000,3);partB(36,6,13,1000000,4);} if(part==5){partB(49,7,15,800000,5);partB(64,8,17,600000,6);} }
