// Surface nets over a smooth union of swept, tapered bones and oriented tissue volumes.
// Vertices are shared across cells. Normals come from the gradient of the full field.
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdint>
#include <array>
using namespace std;
struct Vec {
 float x,y,z;
 Vec operator+(Vec b)const{return {x+b.x,y+b.y,z+b.z};}
 Vec operator-(Vec b)const{return {x-b.x,y-b.y,z-b.z};}
 Vec operator*(float s)const{return {x*s,y*s,z*s};}
 float dot(Vec b)const{return x*b.x+y*b.y+z*b.z;}
 float length()const{return sqrtf(dot(*this));}
};
struct Vertex { Vec p,n; };
extern "C" int skin(float *pr,int total,float step,Vertex *out,int *tri,int limit,int*nt){
 Vec low={-52,-72,-66};
 int X=int(220/step),Y=int(212/step),Z=int(140/step),W=X*Y,N=W*Z;
 vector<float> f(N,40);
 auto sample=[&](int i,int j,int k){return low+Vec{float(i),float(j),float(k)}*step;};
 for(int h=0;h<total;h++){
  float *p=pr+20*h;
  Vec a={p[2],p[3],p[4]}, b={p[5],p[6],p[7]},edge=b-a;
  float sm=p[1], r=p[8],end=p[9],d=1/max(.0001f,edge.dot(edge));
  Vec u={p[10],p[11],p[12]},v={p[13],p[14],p[15]},w={p[16],p[17],p[18]};
  float reach=max(r,end)+sm+step*4;
  if(p[0]){b=a;reach+=1;}
  Vec m=(Vec{min(a.x,b.x),min(a.y,b.y),min(a.z,b.z)}-low-Vec{reach,reach,reach})*(1/step);
  Vec t=(Vec{max(a.x,b.x),max(a.y,b.y),max(a.z,b.z)}-low+Vec{reach,reach,reach})*(1/step);
  for(int z=max(1,int(m.z));z<=min(Z-2,int(t.z));z++)
   for(int y=max(1,int(m.y));y<=min(Y-2,int(t.y));y++)
    for(int x=max(1,int(m.x));x<=min(X-2,int(t.x));x++){
     Vec q=sample(x,y,z)-a;
     float dist;
     if(!p[0]){
      float k=clamp(q.dot(edge)*d,0.f,1.f);
      dist=(q-edge*k).length()-(r+(end-r)*k);
     }else{
      Vec s={q.dot(u),q.dot(v),q.dot(w)};
      float l=s.length();
      Vec grad=u*s.x+v*s.y+w*s.z;
      dist=(l-1)*l/max(.00001f,grad.length());
      if(l<.001f)dist=-1;
     }
     float &e=f[x+y*X+z*W],blend=max(0.f,sm-abs(dist-e));
     e=min(e,dist)-blend*blend/(4*sm);
    }
 }
 int idx=0,faces=0;
 int axis[]={1,X,W},c[]={0,1,X,X+1,W,W+1,W+X,W+X+1};
 vector<int> id(W*2,-1);
 auto slot=[&](int i){return i%(W*2);};
 for(int k=1;k<Z-2;k++)for(int j=1;j<Y-2;j++)for(int i=1;i<X-2;i++){
  int o=i+j*X+k*W;
  unsigned mask=0;for(int a=0;a<8;a++)if(f[o+c[a]]<0)mask|=1<<a;
  if(!mask||mask==255)continue;
  if(idx>=limit||faces>=limit*9-18)return -1;
  Vec mid={},grad={};
  int count=0;
  for(int a=0;a<8;a++){
   int m=o+c[a];
   grad=grad+Vec{f[m+1]-f[m-1],f[m+X]-f[m-X],f[m+W]-f[m-W]};
   for(int b=0;b<3;b++){
    if(a&(1<<b))continue;
    float l=f[m],r=f[m+axis[b]];
    if((l<0)==(r<0))continue;
    float s=l/(l-r);
    mid=mid+Vec{(a&1)+(b==0?s:0),((a>>1)&1)+(b==1?s:0),((a>>2)&1)+(b==2?s:0)};
    count++;
   }
  }
  int n=id[slot(o)]=idx++;
  out[n]={sample(i,j,k)+mid*(step/count),grad*(1/max(.00001f,grad.length()))};
  for(int b=0;b<3;b++){
   if((f[o]<0)==(f[o+axis[b]]<0))continue;
   int l=axis[(b+1)%3],r=axis[(b+2)%3];
   if(f[o]>=0)swap(l,r);
   int a=id[slot(o-l)],d=id[slot(o-r)],e=id[slot(o-l-r)];
   if(min({a,d,e})<0)continue;
   for(int index:{n,a,e,n,e,d})tri[faces++]=index;
  }
 }
 *nt=faces/3;
 return idx;
}
