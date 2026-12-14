// Depth test for opaque Canvas mesh layers. xy in subpixels, positive camera depth.
#include <cstdint>
#include <cmath>
#include <algorithm>
#include <vector>
struct Point {float x,y,z;};
extern "C" void draw(int w, int h, int n, Point *v, uint32_t *col, uint32_t *pixels) {
    std::vector<float> z(w*h,0);
    for(int k=0;k<n;k++,v+=3){
        Point a=v[0], b=v[1], c=v[2];
        if(std::min({a.z,b.z,c.z})<.03f) continue;
        int x0=std::max(0,(int)std::ceil(std::min({a.x,b.x,c.x})));
        int x1=std::min(w-1,(int)std::max({a.x,b.x,c.x}));
        int y0=std::max(0,(int)std::ceil(std::min({a.y,b.y,c.y})));
        int y1=std::min(h-1,(int)std::max({a.y,b.y,c.y}));
        if(x1<x0||y1<y0)continue;
        float d=(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);
        if(std::abs(d)<1.e-6f)continue;
        float dx=(c.y-a.y)/d,dy=(a.x-c.x)/d,ex=(a.y-b.y)/d,ey=(b.x-a.x)/d;
        for(int y=y0;y<=y1;y++) for(int x=x0;x<=x1;x++){
            float u=(x-a.x)*dx+(y-a.y)*dy,vv=(x-a.x)*ex+(y-a.y)*ey;
            if(u<-.00001||vv<-.00001||u+vv>1.00001) continue;
            float depth=(1-u-vv)/a.z+u/b.z+vv/c.z;
            int pos=y*w+x;
            if(depth>z[pos]){z[pos]=depth;pixels[pos]=col[k];}
        }
    }
}
