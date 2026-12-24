#version 330
in vec2 pt;
uniform sampler2D source,zBuffer,target;
uniform float time,focus;
uniform vec2 lamp,crown;
out vec4 outPixel;
float gauss(float x){return exp(-x*x);}
float random(vec2 p){vec3 a=fract(vec3(p.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
void main(){
    vec2 aspect=vec2(.5625,1.);
    vec2 res=vec2(textureSize(source,0));
    vec2 pp=pt-.5;
    float depth=texture(zBuffer,pt).r;
    float z=.015/max(.00001,1.-depth*(1.-.015/300.));
    float diff=abs(1.-focus/z);
    float lod=log2(max(1.,(diff-.057)*res.x*.0046));
    lod*=1.-.96*gauss((time-3.77)*5.);vec3 base=textureLod(source,pt,clamp(lod,0.,4.)).rgb;
    vec3 bloom=max(vec3(0.),textureLod(source,pt,3.).rgb-.51)*.24;
    bloom+=max(vec3(0.),textureLod(source,pt,5.).rgb-.37)*.18;
    vec2 off=(pt-lamp)*aspect;
    vec3 aura=vec3(1.,.51,.19)*(.32*gauss(length(off)*13.)+.12*gauss(length(off)*5.))*smoothstep(3.12,3.84,time);
    vec3 rgb=base+bloom+aura;
    rgb*=1.025-.33*dot(pp,pp);
    rgb=mix(vec3(dot(rgb,vec3(.21,.72,.07))),rgb,1.035);
    rgb=rgb*1.04-.009+vec3(.005,.011,.018);
    rgb-=max(vec3(0.),rgb-.84)*.37;
    // A compact tracked annotation. Fade it before the lens tilts down.
    if(time>3.64 && time<5.12){
      float a=smoothstep(3.73,3.97,time)*(1.-smoothstep(4.76,4.96,time));
      vec2 p=pt-crown-vec2(0.,(.186)+.019*(1.-a));
      vec2 size=vec2(.768,.104)*(.87+.13*a);
      vec2 u=p/size*vec2(1.,-1.)+.5;
      float shade=gauss(p.y*10.)*gauss(p.x*2.35);
      rgb*=1.-.55*shade*a;
      vec4 c=texture(target,u);
      rgb=mix(rgb,c.rgb,c.a*a);
    }
    rgb+=(random(gl_FragCoord.xy+fract(time)*411.)-.5)*.021;
    outPixel=vec4(rgb,1.);
}
