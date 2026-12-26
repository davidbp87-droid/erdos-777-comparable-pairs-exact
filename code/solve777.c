// Exact c(n,m) = max comparable pairs in an m-subset family of subsets of [n].
// Branch and bound over sets (bitmask adjacency); empty set and full set are
// fixed in the family by an exchange argument (each is comparable with every
// other set, so replacing any member by it does not decrease the pair count).
// Usage: solve777 n m best_init [prefix]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n,m,S;
static unsigned long long adj[128];
static int deg_[128];
static int order[128]; static int O;
static unsigned long long suffixMask[129];
static int best; static unsigned long long bestMask, chosenMask;
static unsigned long long nodes;
void rec(int idx,int chosenCnt,int curPairs){
  nodes++;
  int slots=m-chosenCnt;
  if(slots==0){ if(curPairs>best){best=curPairs;bestMask=chosenMask;} return; }
  if(idx>=O || O-idx<slots) return;
  // bound1
  int gains[128]; int g=0;
  for(int i=idx;i<O;i++){int s=order[i]; gains[g++]=__builtin_popcountll(adj[s]&chosenMask);}
  int gg[128]; memcpy(gg,gains,g*sizeof(int));
  int top=0;
  for(int t=0;t<slots;t++){int bi=t; for(int i=t+1;i<g;i++) if(gg[i]>gg[bi]) bi=i; int tmp=gg[t];gg[t]=gg[bi];gg[bi]=tmp; top+=gg[t];}
  // pairs among future bound via undecided degrees
  unsigned long long undec=suffixMask[idx];
  int ud[128]; int u=0;
  for(int i=idx;i<O;i++){int s=order[i]; int d=__builtin_popcountll(adj[s]&undec); if(d>slots-1)d=slots-1; ud[u++]=d;}
  int topu=0;
  for(int t=0;t<slots;t++){int bi=t; for(int i=t+1;i<u;i++) if(ud[i]>ud[bi]) bi=i; int tmp=ud[t];ud[t]=ud[bi];ud[bi]=tmp; topu+=ud[t];}
  int ub=curPairs+top+topu/2;
  if(ub<=best) return;
  int s=order[idx];
  chosenMask|=1ULL<<s;
  rec(idx+1,chosenCnt+1,curPairs+__builtin_popcountll(adj[s]&(chosenMask^(1ULL<<s))));
  chosenMask&=~(1ULL<<s);
  rec(idx+1,chosenCnt,curPairs);
}
int main(int argc,char**argv){
  n=atoi(argv[1]); m=atoi(argv[2]); best=atoi(argv[3]);
  S=1<<n;
  for(int a=0;a<S;a++){adj[a]=0; for(int b=0;b<S;b++) if(a!=b && ((a&b)==a||(a&b)==b)) adj[a]|=1ULL<<b; deg_[a]=__builtin_popcountll(adj[a]);}
  O=0; for(int a=1;a<S-1;a++) order[O++]=a;
  for(int i=0;i<O;i++) for(int j=i+1;j<O;j++) if(deg_[order[j]]>deg_[order[i]]){int t=order[i];order[i]=order[j];order[j]=t;}
  suffixMask[O]=0; for(int i=O-1;i>=0;i--) suffixMask[i]=suffixMask[i+1]|(1ULL<<order[i]);
  chosenMask=(1ULL<<0)|(1ULL<<(S-1));
  // optional prefix: 0/1 decisions for first K sets in branch order
  const char* prefix = argc>4?argv[4]:"";
  int K=strlen(prefix); int cnt=2; int cur=1;
  for(int i=0;i<K;i++) if(prefix[i]=='1'){
    int s=order[i];
    cur+=__builtin_popcountll(adj[s]&chosenMask);
    chosenMask|=1ULL<<s; cnt++;
  }
  if(cnt>m){ printf("n=%d m=%d best=%d nodes=0 family:\n",n,m,best); return 0; }
  if(cur>best && cnt==m){ best=cur; bestMask=chosenMask; }
  rec(K,cnt,cur);
  printf("n=%d m=%d best=%d nodes=%llu family:",n,m,best,nodes);
  for(int a=0;a<S;a++) if((bestMask>>a)&1) printf(" %d",a);
  printf("\n");
  return 0;
}
