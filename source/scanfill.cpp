// Fills a real scanword: every square is a letter or a hint. A picture hint may take several squares.
// scanfill words.txt cols rows seed seconds picW picH [words to skip...]   (prints JSON; word = text,x,y,down,hintx,hinty)
#include <bits/stdc++.h>
using namespace std;typedef bitset<700> BS;
int W,H,PW,PH;mt19937 R;vector<string>D;vector<char>skip_;
int g[14][14],px=-1,py=-1; // g:1 hint 0 letter 2 picture
struct Wd{int r,c,v,l;int hb;};
int rnd(int n){return R()%n;}
bool pic(int r,int c){return PW&&r>=py&&r<py+PH&&c>=px&&c<px+PW;}
struct Ev{double cost;vector<Wd>ws;vector<int>own;int X;};
Ev eval(){Ev e;e.cost=0;e.X=0;static int cov[14][14];memset(cov,0,sizeof cov);auto&ws=e.ws;
for(int r=0;r<H;r++)for(int c=0;c<W;){if(g[r][c]){c++;continue;}int s=c;while(c<W&&!g[r][c])c++;if(c-s>1){ws.push_back({r,s,0,c-s,-1});for(int k=s;k<c;k++)cov[r][k]++;}}
for(int c=0;c<W;c++)for(int r=0;r<H;){if(g[r][c]){r++;continue;}int s=r;while(r<H&&!g[r][c])r++;if(r-s>1){ws.push_back({s,c,1,r-s,-1});for(int k=s;k<r;k++)cov[k][c]++;}}
for(int r=0;r<H;r++)for(int c=0;c<W;c++)if(!g[r][c]){if(!cov[r][c])e.cost+=12;if(cov[r][c]==2)e.X++;}
int two=0;for(auto&w:ws){if(w.l==2)two++;if(w.l==6)e.cost+=.8;if(w.l>6)e.cost+=15*(w.l-6);}e.cost+=two>1?5*(two-1):two*1.;
static int id[14][14];int B=0;memset(id,-1,sizeof id);int pb=-1;for(int r=0;r<H;r++)for(int c=0;c<W;c++){if(g[r][c]==1)id[r][c]=B++;else if(g[r][c]==2){if(pb<0)pb=B++;id[r][c]=pb;}}
int n=ws.size();vector<vector<int>>ad(n);for(int i=0;i<n;i++){auto&w=ws[i];auto t=[&](int r,int c){if(r>=0&&c>=0&&r<H&&c<W&&g[r][c])ad[i].push_back(id[r][c]);};if(!w.v){if(w.c)t(w.r,w.c-1);else{t(w.r-1,0);t(w.r+1,0);}}else{if(w.r)t(w.r-1,w.c);else{t(0,w.c-1);t(0,w.c+1);}}}
vector<vector<int>>mb(B);vector<int>mw(n,-1);vector<char>vis;int cap=1;
function<bool(int)>tr=[&](int i){for(int b:ad[i]){if(vis[b])continue;vis[b]=1;if((int)mb[b].size()<(b==pb?1:cap)){mb[b].push_back(i);mw[i]=b;return true;}for(auto&x:mb[b])if(tr(x)){x=i;mw[i]=b;return true;}}return false;};
for(int i=0;i<n;i++){vis.assign(B,0);tr(i);}cap=2;int dbl=0;for(int i=0;i<n;i++)if(mw[i]<0){vis.assign(B,0);if(!tr(i))e.cost+=12;else dbl++;}
for(auto&m:mb)if(m.empty())e.cost+=12;e.cost+=dbl*.3+e.X*1.0;for(int i=0;i<n;i++)ws[i].hb=mw[i];
e.own.assign(B,0);for(int r=H-1;r>=0;r--)for(int c=W-1;c>=0;c--)if(id[r][c]>=0)e.own[id[r][c]]=r*W+c;return e;}
void rndGrid(){for(int r=0;r<H;r++)for(int c=0;c<W;c++)g[r][c]=rnd(100)<30;if(PW){px=rnd(W-PW+1);py=rnd(H-PH+1);for(int r=py;r<py+PH;r++)for(int c=px;c<px+PW;c++)g[r][c]=2;}}
vector<BS>len;vector<array<array<BS,26>,8>>M;long lim;
struct Sl{vector<array<int,3>>x;};
bool solve(const vector<Wd>&ws,vector<BS>dom,vector<int>&as,const vector<Sl>&S){int n=ws.size(),b=-1,bc=1e9;for(int i=0;i<n;i++)if(as[i]<0){int k=dom[i].count();if(!k)return false;if(k<bc){bc=k;b=i;}}if(b<0)return true;if(--lim<0)return false;
vector<int>cs;for(size_t k=dom[b]._Find_first();k<700;k=dom[b]._Find_next(k))cs.push_back(k);shuffle(cs.begin(),cs.end(),R);
for(int k:cs){auto d2=dom;bool ok=true;for(auto&x:S[b].x)if(as[x[1]]<0){d2[x[1]]&=M[ws[x[1]].l][x[2]][D[k][x[0]]-'A'];if(d2[x[1]].none()){ok=false;break;}}if(!ok)continue;for(int i=0;i<n;i++)if(i!=b&&as[i]<0)d2[i].reset(k);as[b]=k;if(solve(ws,d2,as,S))return true;as[b]=-1;if(lim<0)return false;}return false;}
set<string>photo={"GUITAR","PLANT","CHAIR","CHESS","DOOR"};
int main(int a,char**v){W=atoi(v[2]);H=atoi(v[3]);R.seed(atoi(v[4]));double sec=atof(v[5]);PW=atoi(v[6]);PH=atoi(v[7]);set<string>sk;for(int i=8;i<a;i++)sk.insert(v[i]);ifstream f(v[1]);string s;while(getline(f,s)){string w=s.substr(0,s.find('|'));if(w.size()<8&&!sk.count(w))D.push_back(w);}
sort(D.begin(),D.end());D.erase(unique(D.begin(),D.end()),D.end());len.resize(9);M.resize(9);for(size_t i=0;i<D.size();i++){int l=D[i].size();len[l][i]=1;for(int k=0;k<l;k++)M[l][k][D[i][k]-'A'][i]=1;}
auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};double best=-1e9;string out;long pats=0,sol=0;double minX=1e9;
while(el()<sec){rndGrid();Ev e=eval();double T=6;for(int it=0;it<9000;it++){T=6*pow(.02,it/9000.);int r=rnd(H),c=rnd(W);if(g[r][c]==2)continue;int r2=r,c2=c;g[r][c]^=1;bool sw=rnd(2);if(sw){r2=min(H-1,max(0,r+rnd(3)-1));c2=min(W-1,max(0,c+rnd(3)-1));if(g[r2][c2]!=2&&(r2!=r||c2!=c))g[r2][c2]^=1;else sw=false;}Ev q=eval();if(q.cost<=e.cost||exp((e.cost-q.cost)/T)*1000>rnd(1000))e=q;else{g[r][c]^=1;if(sw)g[r2][c2]^=1;}}
if(e.cost>e.X+9)continue;pats++;minX=min(minX,(double)e.X);auto&ws=e.ws;int n=ws.size();vector<Sl>S(n);for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(!ws[i].v&&ws[j].v){auto&A=ws[i];auto&B=ws[j];if(B.c>=A.c&&B.c<A.c+A.l&&A.r>=B.r&&A.r<B.r+B.l){S[i].x.push_back({B.c-A.c,j,A.r-B.r});S[j].x.push_back({A.r-B.r,i,B.c-A.c});}}
vector<BS>dom(n);bool ok=true;for(int i=0;i<n;i++){dom[i]=len[ws[i].l];if(PW&&e.own[ws[i].hb]==py*W+px)for(size_t k=0;k<D.size();k++)if(!photo.count(D[k]))dom[i].reset(k);}for(int rep=0;rep<3&&ok;rep++){vector<int>as(n,-1);lim=6000;if(!solve(ws,dom,as,S))continue;sol++;double sc=n*2;for(auto&w:ws)sc+=w.l==2?-4:w.l==3?-.3:w.l>4?.7:.3;if(sc>best){best=sc;ostringstream o;o<<"{\"cols\":"<<W<<",\"rows\":"<<H<<",\"pic\":["<<px<<","<<py<<","<<PW<<","<<PH<<"],\"words\":[";for(int i=0;i<n;i++){int q=e.own[ws[i].hb];o<<(i?",":"")<<"[\""<<D[as[i]]<<"\","<<ws[i].c<<","<<ws[i].r<<","<<ws[i].v<<","<<q%W<<","<<q/W<<"]";}o<<"]}";out=o.str();
vector<string>G(H,string(W,'#'));for(int r=0;r<H;r++)for(int c=0;c<W;c++)if(g[r][c]==2)G[r][c]='P';for(int i=0;i<n;i++)for(int k=0;k<ws[i].l;k++)G[ws[i].r+(ws[i].v?k:0)][ws[i].c+(ws[i].v?0:k)]=D[as[i]][k];cerr<<"score "<<sc<<" words "<<n<<" cross "<<e.X<<"\n";for(auto&x:G)cerr<<x<<"\n";}}}
cerr<<pats<<" patterns, min cross "<<minX<<", "<<sol<<" filled\n";cout<<out;}
