"""Forward passes and wet road. All geometry is in the same camera space."""

V = """#version 330
uniform mat4 proj;
in vec3 p,c;
in float k;
in vec2 uv;
out vec3 P,C;
flat out int K;
out vec2 UV;
void main(){
 P=p;C=c;K=int(k);UV=uv;
 gl_Position=proj*vec4(p,1);
}"""
F = """#version 330
in vec3 P,C;
flat in int K;
in vec2 UV;
uniform sampler2D letters;
out vec4 col;
float rnd(vec2 p){return fract(sin(dot(mod(p,811.),vec2(41.47,73.75)))*4375.77);}
void main(){
 vec3 c=C;
 if(K==1){
 vec2 a=UV/vec2(3,3.05);vec2 q=fract(a);
 float h=rnd(floor(a)+floor(P.xy/40));
 c*=.53+.22*q.y;
 c*=1.-.33*step(.91,q.y);
 if(abs(q.x-.5)<.303&&q.y>.17&&q.y<.81){
 c=vec3(.069,.129,.208);
 if(h>.655)c=mix(vec3(1,.57,.239),vec3(1,.96,.8),h*h)*(.86+.14*q.y);
 else if(h<.13)c=vec3(.44,.67,.91);
 c*=.62+.38*smoothstep(.017,.041,abs(q.x-.5));
 c*=.48+.52*smoothstep(.17,.61,q.y);
 if(q.y>.76||q.x<.221)c*=.53;
 }
 }else if(K==2){
 float a=sin(UV.x*7.+P.x); c*=.6+.3*UV.y+.12*a;
 if(UV.y<.7+.24*sin(9.*UV.x)||abs(UV.y-1.6)<.042)c*=.35;
 }else if(K>=10){
 float a=texture(letters,vec2(1.-UV.x,(float(K-10)+1.-UV.y)/16.)).r;
 if(a<.1)discard;
 c*=a;
 }
 float d=gl_FragCoord.w;
 float fog=1.-exp(-.009/d);
 if(P.x>270.){fog*=.58;c+=vec3(.39,.18,.044)*smoothstep(20.,90.,P.z);}
 c+=vec3(.19,.109,.018)*exp(-abs(P.y)*.035-abs(P.z)*.084)*smoothstep(45.,160.,P.x);
 c=mix(c,vec3(.135,.272,.475)+vec3(.15,.16,.13)*exp(-abs(P.z)*.045),fog);
 col=vec4(c,1);
}"""
S = """#version 330
out vec2 tex;
void main(){tex=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(tex*2.-1.,.99999,1);}
"""
ROAD = """#version 330
uniform sampler2D refl;
uniform mat4 inv;
uniform vec3 eye;
uniform float run;
in vec2 tex;
out vec4 col;
float hash(vec2 p){vec3 a=fract(vec3(p.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float noise(vec2 p){
 vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
 return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);
}
void main(){
 vec4 tmp=inv*vec4(tex*2.-1.,0.,1.);vec3 D=normalize(tmp.xyz/tmp.w-eye);
 vec3 c=mix(vec3(.38,.548,.725),vec3(.016,.065,.187),smoothstep(.0,.48,D.z));
 c+=.038*noise(D.xy*9.+D.z*18.);
 if(D.z<-.0001){
 float t=-eye.z/D.z;vec2 p=eye.xy+t*D.xy;
 float n=noise(p*vec2(12.,18.))-.5;
 float m=noise(p*vec2(.34,1.8));
 float grit=hash(floor(p*160.));
 vec2 uv=tex+vec2(n*.003,n*.024+.009*(m-.5))*min(1.,8./t);
 vec3 img=vec3(0);
 for(int j=-4;j<=4;j++)img+=texture(refl,uv+vec2(0.,float(j)*.005)).rgb/9.;
 c=vec3(.064,.101,.161)+.023*n+.024*(grit-.5);
 float Y=abs(p.y);
 float lane=abs(fract(Y/3.6+.5)-.5);
 float dash=step(.628,fract(.14*p.x))*step(lane,.02);
 if(abs(Y-.13)<.061||abs(Y-10.65)<.09) c+=vec3(.64,.421,.134);
 else c+=vec3(.31,.36,.4)*dash;
 if(abs(p.x-27.)<2.1&&fract(p.y*.93)>.45)c+=vec3(.32,.33,.32);
 c+=img*(.37+.53*m+.11*n);
 float dist=length(vec2((p.x-run)/2.45,(p.y+5.4)/.99));
 c*=.28+.72*smoothstep(.76,1.25,dist);
 for(int j=0;j<2;j++){
 float yy=p.y+5.4+float(j)*1.51-.755;
 c+=vec3(.82,.017,.024)*exp(-abs(p.x-run+2.55)*.91-abs(yy)*4.2)*(.54+m);
 }
 c+=vec3(.21,.15,.082)*exp(-.035*pow(abs(p.x-run-6.),2.)-.28*pow(abs(p.y+5.4),2.));
 c+=vec3(.16,.095,.041)*exp(-.09*pow(abs(mod(p.x+3.,16.)-8.),2.)-.2*pow(abs(Y-8.5),2.));
 c=mix(c,vec3(.36,.41,.534),smoothstep(30.,187.,t));
 vec4 pt=inverse(inv)*vec4(p,0.,1.);gl_FragDepth=pt.z/pt.w*.5+.5;
 }else gl_FragDepth=.9999999;
 col=vec4(c,1);
}
"""
LV = """#version 330
uniform mat4 proj;uniform float H;
in vec3 p,co;in float rad;
out vec3 C;
void main(){gl_Position=proj*vec4(p,1);
gl_Position.z-=.001;
gl_PointSize=clamp(H*rad/gl_Position.w,1.,650.);
C=co*min(1.,90./gl_Position.w);
}"""
LF = """#version 330
in vec3 C;out vec4 col;
void main(){
 vec2 uv=gl_PointCoord-.5;
 float d=length(uv);
 float a=exp(-d*10.)*.56+exp(-d*30.)*.67+.11*exp(-abs(uv.y)*180.-abs(uv.x)*6.);
 col=vec4(C*a*(1.-smoothstep(.38,.5,d)),0.);
}"""
