#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <math.h>
#define W 2401
#define H 1801
#define S (W*H)
#define T (3*S)
typedef struct{short n,m;unsigned short a,b;} Field;
static Field field[T];
static unsigned char forbidden[S],planes[S];
static unsigned short viad[S];
static int best[T],prev[T],done[T],epoch[T],serial,top,net,mode;
static double target;
typedef struct{int at,g,f;} Node;
static Node heap[3000000];
static int X(int i){return i%W;}
static int Y(int i){return i%S/W;}
static int idx(int x,int y,int l){return l*S+y*W+x;}
static int sq(int i){return i*i;}
static int dist(int i){Field z=field[i];return z.n==net?(z.m?z.b:999):(z.n?z.a:999);}
void mark(int i,int n,int d){
 Field *z=field+i;
 if(n==z->n){if(d<z->a)z->a=d;return;}
 if(!z->n||d<z->a){z->m=z->n;z->b=z->a;z->n=n;z->a=d;}
 else if(!z->m||d<z->b){z->m=n;z->b=d;}
}
void shape(int n,int bits,double a,double b,double c,double d,double rad,int kind){
 double rr=rad+1.65;
 int l=fmax(0,floor((a-rr)*10)),r=fmin(W-1,ceil((c+rr)*10)),u=fmax(0,floor((b-rr)*10)),v=fmin(H-1,ceil((d+rr)*10));
 for(int j=u;j<=v;j++)for(int i=l;i<=r;i++){
 double x=i*.1,y=j*.1,dx=fmax(0,fmax(a-x,x-c)),dy=fmax(0,fmax(b-y,y-d));
 int k=j*W+i;double q=sqrt(dx*dx+dy*dy)-rad;
 int z=(int)fmax(0,floor(q*1000+.00001));
 if(kind==1 && q<.40)forbidden[k]=1;
 if(kind==2 && q<.355)forbidden[k]=1;
 if(kind==3 && q<.30)forbidden[k]=1;
 if(kind==4 && q<.17)forbidden[k]=1;
 for(int t=0;t<3;t++)if(bits&(1<<t))mark(k+t*S,n,z);
 }}
void push(int i,int g,int f,int p){
 if(top>2999990){printf("heap overflow\n");exit(1);}
 int a=++top;while(a>1&&heap[a/2].f>f){heap[a]=heap[a/2];a/=2;}heap[a]=(Node){i,g,f};
 best[i]=g;epoch[i]=serial;prev[i]=p;
}
Node pop(){
 Node n=heap[1],x=heap[top--];int k=1;
 while(k*2<=top){int a=k*2;if(a<top&&heap[a+1].f<heap[a].f)a++;
 if(heap[a].f>=x.f)break;heap[k]=heap[a];k=a;}
 heap[k]=x;return n;
}
int via(int k){if(forbidden[k])return 0;return dist(k)>=460&&dist(k+S)>=460&&dist(k+S*2)>=460;}
int delta[]={1,W+1,W,W-1,-1,-1-W,-W,1-W};
int estimate(int k,int end){
 if(mode)return 0;
 int x=abs(X(k)-X(end)),y=abs(Y(k)-Y(end));
 return x>y?x*11+y*4:y*11+x*4;
}
int findpath(int start,int end,int layers,int level){
 serial++;top=0;push(start,0,0,-1);int count=0;
 while(top){
 Node z=pop();int i=z.at,k=i%S,g=z.g;
 if(done[i]==serial||g!=best[i])continue;done[i]=serial;
 if(++count>(mode?180000:2100000))break;
 if(mode){if(via(k) && (mode==4||(mode==1?X(k)<1374:mode==2?X(k)>1386:1)))return i;}
 else if(i==end || (k==(end%S) && layers==7))return i;
 int layer=i/S;int par=prev[i];
 for(int h=0;h<8;h++){
 int j=i+delta[h];if(X(j)<11||X(j)>2389||Y(j)<11||Y(j)>1789||done[j]==serial)continue;
 int a=dist(j);if(a<239)continue;
 int b=(h%2?14:10)+(par<0||i-par==delta[h]||abs(i-par)>=S?0:23);
 if(a<320)b+=4;
 if(a<target*500+157)b+=(target>.4?15:4);
 if(layer==2)b+=level?11:36;
 if(layer==1 && start<S && end<S)b+=target>.45?4:1;
 if(layer==0 && start>=S && end>=S)b+=4;
 if(epoch[j]!=serial||best[j]>g+b)push(j,g+b,g+b+estimate(j,end),i);
 }
 if(!mode && via(k)){
 for(int h=0;h<3;h++)if(h!=layer&&(h<2||level)){
 int j=k+h*S;int v=g+(target>.4?710:290);
 if(done[j]!=serial&&(epoch[j]!=serial||best[j]>v))push(j,v,v+estimate(j,end),i);
 }}
 }
 return -1;
}
static int path[80000];static int job;
static FILE *out;
void viaprint(int k){
 int x=X(k),y=Y(k);fprintf(out,"V %d %d %d %d\n",net,x,y,job);
 shape(net,7,x*.1,y*.1,x*.1,y*.1,.30,2);
}
int sizes[]={150,200,240,300,400,500,600,800,1000,1200,1500,1800,2000,2400,2800};
int width(int u,int v){
 int lim=2*((dist(u)<dist(v)?dist(u):dist(v))-161);int n=150;
 for(int a=1;a<15;a++)if(sizes[a]<=lim && sizes[a]<=target*1000+.1)n=sizes[a];return n;
}
void segment(int a,int b,int w){
 if(a==b)return;
 fprintf(out,"T %d %d %d %d %d %d %d %d\n",net,a/S,X(a),Y(a),X(b),Y(b),w,job);
 double x=X(a)*.1,y=Y(a)*.1,u=X(b)*.1,v=Y(b)*.1;
 int t=1<<(a/S);
 if(x==u||y==v)shape(net,t,fmin(x,u),fmin(y,v),fmax(x,u),fmax(y,v),w*.0005,0);
 else {int r=abs(X(a)-X(b));for(int h=0;h<=r;h++){double xx=x+(u-x)*h/r,yy=y+(v-y)*h/r;shape(net,t,xx,yy,xx,yy,w*.0005+.006,0);}}
}
void emit(int i){
 int len=0;for(int a=i;a!=-1;a=prev[a])path[len++]=a;
 if(mode)viaprint(i);
 for(int h=0;h<len-1;){
 int a=path[h],b=path[h+1];if(a/S!=b/S){viaprint(a);h++;continue;}
 int w=width(a,b);int j=h+1;
 while(j<len-1&&path[j+1]-path[j]==b-a&&width(path[j],path[j+1])==w)j++;
 segment(a,path[j],w);h=j;}
}
int main(int argc,char **argv){
 FILE *f=fopen("jobs.txt","r");out=fopen("routes.txt","w");
 int kind,n,mask,k,ok=0,bad=0,layers;
 double x,y,u,v,r;
 while(fscanf(f,"%d",&kind)==1){
 if(kind==0){fscanf(f,"%d%d%lf%lf%lf%lf%lf%d",&n,&mask,&x,&y,&u,&v,&r,&k);shape(n,mask,x,y,u,v,r,k);}
 if(kind==1){
 int a,b,c,d;fscanf(f,"%d%d%d%d%d%d%d%lf%d",&job,&net,&a,&b,&c,&d,&mode,&target,&layers);
 int start=idx(a,b,(layers&8)?1:0),end=idx(c,d,(layers&2)&&((layers&7)!=7)?1:0);layers&=7;
 int z=findpath(start,end,layers,0);if(z<0&&!mode)z=findpath(start,end,layers,1);
 if(z<0){printf("MISS %d %d %d %d %d %d\n",job,net,a,b,c,d);fflush(stdout);bad++;continue;}
 emit(z);ok++;
 }
 if(kind==2){fscanf(f,"%d%d%d",&net,&n,&mask);int p=idx(n,mask,0);if(via(p))viaprint(p);}
 }
 printf("OK %d MISS %d\n",ok,bad);fclose(out);
 return 0;
}
