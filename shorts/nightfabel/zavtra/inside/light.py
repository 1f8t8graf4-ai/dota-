"""Interior renderer. World coordinates in metres, all lighting in the same room as the actors."""

from stage import *
import moderngl as gl

VS = """#version 330
uniform mat4 vp,model,sp;
uniform float time;
in vec3 pos,nor,color;
in float kind;
in vec2 uv;
out vec3 P,N,C,Q;
out vec4 S;
out vec2 UV;
flat out int K;
void main(){
 vec3 p=pos;
 if(kind==9.){
 float beat=time*6.28318+uv.x, h=max(0.,p.y-uv.y);
 float a=sin(beat)*.105, w=smoothstep(.15,1.51,h);
 p.x+=w*a+.16*max(h-1.6,0.)*sin(beat*2.);
 p.y-=.088*(.5+.5*cos(beat*2.))*smoothstep(.1,.98,h);
 p.z+=w*.08*cos(beat)+.14*max(h-1.6,0.)*cos(beat*2.);
 }
 P=(model*vec4(p,1)).xyz;N=mat3(model)*nor;C=color;K=int(kind);Q=pos;UV=uv;
 S=sp*vec4(P,1);gl_Position=vp*vec4(P,1);
}"""
FS = """#version 330
in vec3 P,N,C,Q;
in vec4 S;
in vec2 UV;
flat in int K;
uniform sampler2DShadow shadow;
uniform sampler2D noiseMap,atlas;
uniform vec3 eye,key;
uniform float time;
uniform int mode;
uniform bool flip;
out vec4 frag;
float sq(float a){return a*a;}
float power(vec3 p,float w){return 1./(1.+dot(p,p)*w);}
void main(){
 vec3 n=normalize(N),v=normalize(eye-P),l=normalize(key-P);
 if(dot(v,n)<0.)n=-n;
 float dist=length(P-eye),nv=max(0.,dot(n,v)),f=pow(1.-nv,3.);
 vec3 sc=S.xyz/S.w*.5+.5;
 float sh=1.;
 if(S.w>0. && all(lessThan(abs(sc-.5),vec3(.497)))){
 sc.z-=.00025+.00045*(1.-abs(dot(n,l)));
 vec2 a=vec2(.00062,0);
 sh=.25*(texture(shadow,sc+a.xyx)+texture(shadow,sc-a.xyx)+texture(shadow,sc+a.yxx)+texture(shadow,sc-a.yxx));
 }
 vec2 tx=Q.xy+Q.z*vec2(.42,.91);
 vec3 grain=texture(noiseMap,tx*.57).rgb-.5;
 float cloud=texture(noiseMap,tx*.075).g-.5;
 vec3 base=C;
 if(K!=9&&UV.x>0.)base*=texture(atlas,UV).rgb;
 if(K==8){
 float g=texture(noiseMap,Q.xz*vec2(.045,1.8)).g;
 base*=.98+.10*(g-.5)+.065*cloud;
 }
 if(K==1||K==2)base*=1.+grain.r*.15+cloud*.085;
 float rough=K==3?.76:(K==7?.33:.1);
 float spec=pow(max(0.,dot(n,normalize(l+v))),10.+rough*47.);
 vec3 r=reflect(-v,n);
 vec3 c=vec3(0.);
 float ao=.62+.38*smoothstep(-.05,.48,P.y);
 if(mode==1){
 float pulse=.65+.35*sin(time*12.566+.5);
 vec3 pink=vec3(1.,.112,.425),blue=vec3(.073,.57,1.),gold=vec3(1.,.46,.126);
 vec3 bar=vec3(P.x,P.y-1.6,P.z-3.);
 vec3 db=vec3(length(bar.xz)-2.94,bar.y,0.);
 vec3 lamp=gold*(.09+.79*power(db,.67));
 float fromStage=power(P-vec3(0,3,-12),.013);
 vec3 direction=mix(pink,blue,smoothstep(-4.,4.,P.x+sin(P.z)*2.));
 vec3 dif=vec3(.26,.26,.45)+lamp*(.4+.55*abs(n.y))+direction*(.6+.5*sin(P.z+time*2.))*(.4+.6*n.y);
 dif+=pink*sh*max(0.,dot(n,l))*fromStage*2.2;
 c=base*dif*ao+rough*spec*sh*pink*.49;
 c+=f*(.051+rough*.52)*(lamp+direction*.9);
 if(K==9){
 c=base*.36+vec3(.015,.017,.041)+(.39*f+.09*max(0.,dot(n,l)))*direction*(.45+.7*fromStage)*sh;
 c+=lamp*f*.17+lamp*.08*power(db,.55);
 }
 if(K==26)c=base*.51+f*.08;if(K==15)c=base*(.71+.28*sin(time*6.28+.5*P.x+P.z));
 if(K==16)c=base*(.58+.42*pulse);
 if(K==17)c=base*(.43+.4*sin(P.y*6.-time*6.+P.x*.53));
 if(K==6)c=vec3(.055,.041,.093)+.12*base*sh*direction*fromStage+lamp*.055;
 }else{
 vec3 sky=vec3(.47,.67,1.),warm=vec3(1.,.637,.319);
 vec3 amber=warm*power(P-key,2.1)*1.95*sh;
 vec3 a=vec3(.41,.44,.55)+sky*(.16+.48*max(0.,n.y)+.41*max(0.,-n.z));
 c=base*(a*ao+amber*max(0.,dot(n,l)));
 c+=rough*(.68*f*sky+.5*spec*amber+sky*.12*max(0.,r.y));
 c+=f*.09*sky+sky*.15*f*smoothstep(0.,2.,-P.z);
 if(K==6)c*=.61;
 if(K==8)c+=warm*.07*power(P-key,1.5);
 if(K==20)c=base*vec3(.85,.89,1.)+.18*warm*power(P-key,2.);
 if(K==21)c=base*(.86+.13*sin(time*4.+P.x*39.));
 }
 if(K==19)c=base;
 if(K==10)c=base*1.28;
 if(K==11)c=base*1.21;
 if(K==12)c=base*2.6;
 if(K==13)c=base*(.8+.16*sin(time*2.+P.x*1.3));
 if(K==14)c=base*(.72+.24*sin(time*5.+P.x*2.));
 if(K==18)c=base*(.8+.2*sin(time*12.57));
 if(K==22)c=base*(.43+.42*step(.5,fract(P.x*5.-time*.6)));
 if(K==23)c=base*(.75+.23*sin(time*2.+P.x*.3));
 if(K==24)c=base*(mode==2?(.79+.16*abs(n.z)):1.)+vec3(.045,.054,.084)*smoothstep(8.,30.,dist);
 if(K==25){c=base;if(max(c.r,max(c.b,c.g))<.17)discard;}
 frag=vec4(c,K==6?1.:0.);
}"""
POST = """#version 330
uniform sampler2D mainTex,zbuf,refl;
uniform mat4 ivp;
uniform vec3 eye;
uniform int mode;
uniform float time;
in vec2 st;
out vec4 frag;
float sq(float a){return a*a;}
float hash(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711056,.00583715))));}
vec3 fogspot(vec3 d,float dist,vec3 p,float width,vec3 color){
 vec3 e=p-eye;
 float t=clamp(dot(e,d),0.,dist);
 vec3 delta=e-d*t;
 float x=dot(delta,delta)/sq(width);
 return color*(.42/(1.+x*4.)+.64*exp(-x*3.));
}
void main(){
 vec4 tex=texture(mainTex,st);
 float z=texture(zbuf,st).r;
 vec4 q=ivp*vec4(st*2.-1.,z*2.-1.,1.);
 vec3 p=q.xyz/q.w;
 vec3 d=normalize(p-eye);
 float D=length(p-eye);
 vec3 c=tex.rgb;
 float grit=hash(st*vec2(720.,1280.));
 // Contact shadows at depth breaks.
 float ao=0.;
 if(D<28.){
 for(int i=0;i<8;i++){
 float a=float(i)*2.4+grit*.7;
 vec2 r=vec2(cos(a),sin(a)*.5625)*(.003+float(i)*.002);
 float delta=(z-texture(zbuf,st+r).r)*D*D*40.;
 ao+=smoothstep(.005,.08,delta)*(1.-smoothstep(.13,.41,delta));
 }
 c*=1.-ao*.052;
 }
 if(tex.a>.5){
 vec2 u=st+vec2(.0006,.002)*(grit-.5);
 vec3 rr=textureLod(refl,u,1.35+grit*.6).rgb;
 c+=rr*(mode==1?.365:.29)*(1.-.52*abs(d.y));
 }
 if(mode==1){
 float haze=1.-exp(-.027*D);
 vec3 mist=vec3(.094,.042,.154);
 c=mix(c,mist,haze*.82);
 vec3 pink=vec3(1.,.132,.448),blue=vec3(.09,.60,.92);
 c+=fogspot(d,D,vec3(0,4.,-13.),5.,pink*.49);
 c+=fogspot(d,D,vec3(0,4.7,3.),2.7,vec3(.22,.115,.04));
 // Closest approach of view and light rays. Limit to the actual depth.
 for(int i=0;i<8;i++){
 float j=float(i/2),side=i%2==0?1.:-1.;
 vec3 light=vec3(side*(4.9+j*.42),8.35,-11.5+5.25*j);
 vec3 dir=normalize(vec3(-side*(.36+.56*sin(time*1.91+j)), -1.,.29+.48*cos(time*1.56+j+side)));
 vec3 e=light-eye;
 float k=dot(d,dir),a=dot(d,e),b=dot(dir,e);
 float t=clamp((a-k*b)/max(.001,1.-k*k),0.,D);
 float h=clamp(t*k-b,0.,12.);
 vec3 gap=e+dir*h-d*t;
 float w=.094+h*(.07+.039*mod(j,2.));
 float g=dot(gap,gap)/sq(w);
 vec3 col=i%2==0?blue:pink;
 float beat=.79+.21*sin(time*12.566+j);
 float vol=(.51*exp(-g*1.78)+.07*exp(-g*.207))*(1.-.055*h);
 c+=col*(vol*beat+.13*exp(-dot(gap,gap)*1.1)*tex.a);
 c+=fogspot(d,D,light,.61,col*.82);
 }
 }else{
 c=mix(c,vec3(.18,.235,.355),min(.32,.005*D));
 if(mode==2)c+=fogspot(d,D,vec3(1.81,1.56,-3.67),1.69,vec3(.305,.17,.073));
 if(mode==2)c+=fogspot(d,D,vec3(-.84,1.23,.1),.59,vec3(.5,.246,.076));
 }
 vec2 cp=(st-.5)*vec2(.84,1.);
 c*=1.067-.64*dot(cp,cp);
 c+=vec3(.008,.009,.018);
 c+=(grit-.5)*.021;
 frag=vec4(c,1.);
}"""


class Room(eng.Engine):
    def __init__(self, a, mode, width=576):
        w = int(os.getenv("WIDTH", width))
        h = w * 16 // 9
        old = eng.vs, eng.fs
        eng.vs = VS
        eng.fs = FS
        super().__init__(w, h, a)
        eng.vs, eng.fs = old
        for t in (self.atlas, self.noise):
            t.anisotropy = 2
        ctx = self.ctx
        self.mode = mode
        self.rgb = ctx.texture((w, h), 4)
        self.z = ctx.depth_texture((w, h))
        self.z.compare_func = ""
        self.z.filter = (gl.NEAREST, gl.NEAREST)
        self.refl = ctx.texture((w // 3, h // 3), 4)
        for u in [self.rgb, self.z, self.refl]:
            u.repeat_x = u.repeat_y = False
        self.scene = ctx.framebuffer([self.rgb], self.z)
        self.mirror = ctx.framebuffer(
            [self.refl], ctx.depth_renderbuffer(self.refl.size)
        )
        self.post = ctx.program(
            vertex_shader="""#version 330
  out vec2 st;
  void main(){st=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(st*2.-1.,0.,1.);}""",
            fragment_shader=POST,
        )
        self.quad = ctx.vertex_array(self.post, [])
        for j, u in enumerate(["mainTex", "zbuf", "refl"]):
            self.post[u].value = j + 3

    def shot(
        self,
        parts,
        eye,
        target,
        fov,
        t,
        key=(-0.84, 1.23, 0.1),
        look=(0, 0.7, 0.25),
        roll=0,
        reflection=True,
    ):
        vp = (
            perspective(fov, self.w / self.h) @ tr(rot=(0, 0, roll)) @ view(eye, target)
        )
        self.vp = vp
        sp = perspective(101, 1, 0.075 if self.mode != 1 else 1, 70) @ view(key, look)
        self.sh.use()
        self.sh.clear()
        for name, m in parts.items():
            if name in ("sky", "other"):
                continue
            self.s["m"].write((sp @ m).T.astype("f").tobytes())
            self.geo[name][1].render()
        self.p["sp"].write(sp.T.astype("f").tobytes())
        for prog in (self.p, self.post):
            prog["time"].value = t
            prog["mode"].value = self.mode
            prog["eye"].value = tuple(eye)
        self.p["key"].value = key
        for flip, fb in [(1, self.mirror), (0, self.scene)]:
            fb.use()
            fb.clear(0.024, 0.031, 0.067)
            if flip and not reflection:
                continue
            mat = tr(scale=[1, -1, 1]) if flip else tr()
            self.p["vp"].write((vp @ mat).T.astype("f").tobytes())
            for name, m in parts.items():
                if flip and name in ("floor", "crowd2"):
                    continue
                self.p["model"].write(m.T.astype("f").tobytes())
                self.geo[name][0].render()
        self.refl.build_mipmaps()
        for j, u in enumerate((self.rgb, self.z, self.refl)):
            u.use(3 + j)
        self.fb.use()
        self.fb.clear()
        self.post["ivp"].write(np.linalg.inv(vp).T.astype("f").tobytes())
        self.quad.render(mode=gl.TRIANGLES, vertices=3)
        a = (
            np.frombuffer(self.fb.read(components=4, alignment=1), np.uint8)
            .reshape(self.h, self.w, 4)[::-1, :, :3]
            .copy()
        )
        return cv2.resize(a, (720, 1280), interpolation=cv2.INTER_CUBIC)
