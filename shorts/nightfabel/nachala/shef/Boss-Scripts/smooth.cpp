#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstring>
// Spatial antialias for narrow moving edge highlights. One frame in = one frame out.
int main(int argc,char**argv){
 int w=std::atoi(argv[1]),h=std::atoi(argv[2]),n=w*h;
 std::vector<unsigned char> in(n*3),out(n*3); std::vector<float> lum(n);
 auto sample=[&](int i,float x,float y,int k)->float{
   int u=std::floor(x),v=std::floor(y);float a=x-u,b=y-v;
   auto p=&in[(i+u+w*v)*3+k];
   return (p[0]+a*(p[3]-p[0]))*(1-b)+(p[w*3]+a*(p[w*3+3]-p[w*3]))*b;
 };
 while(fread(in.data(),1,3*n,stdin)==size_t(3*n)){
   memcpy(out.data(),in.data(),3*n);
   for(int i=0;i<n;++i)lum[i]=in[3*i]*.245f+in[3*i+1]*.637f+in[3*i+2]*.118f;
   for(int j=2;j<h-2;++j)for(int x=2;x<w-2;++x){
    int i=j*w+x;
    float c=lum[i],a=lum[i-w],b=lum[i+w],l=lum[i-1],r=lum[i+1];
    float range=std::max({a,b,c,l,r})-std::min({a,b,c,l,r});
    if(range<7)continue;
    float al=lum[i-w-1],ar=lum[i-w+1],bl=lum[i+w-1],br=lum[i+w+1];
    float sy=al+2*l+bl-ar-2*r-br,sx=bl+2*b+br-al-2*a-ar;
    float norm=1.f/sqrtf(sx*sx+sy*sy+1.f);sx*=norm;sy*=norm;
    float ov=std::min(std::abs(a+b+l+r-4*c)*.35f/range,1.f);
    float k=std::min((range-7.f)/19.f,1.f);
    float mix=.45f*k,soft=k*(.114f+.34f*ov);
    for(int t=0;t<3;++t){
     auto p=&in[i*3+t];
     float e=(sample(i,sx,sy,t)+sample(i,-sx,-sy,t))*.5f;
     float f=(p[-3]+p[3]+p[-3*w]+p[3*w])*.25f;
     out[i*3+t]=std::clamp(int(p[0]+mix*(e-p[0])+soft*(f-p[0])+.5f),0,255);
    }
   }
   if(fwrite(out.data(),1,3*n,stdout)!=size_t(3*n))return 1;
 }
}
