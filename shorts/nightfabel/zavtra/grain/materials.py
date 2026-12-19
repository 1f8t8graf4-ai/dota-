"""Visible surface shading and multi-directional soft shadows."""

SH = """
uniform sampler2D band,back,fine;
uniform sampler2DArray depths;
uniform mat4 sun[24];
uniform vec3 moveBag;
uniform float focus;
uniform int variant;
in vec3 localPos;

float visible(int i,vec3 p,vec3 n, float closeness){
    vec3 b=(sun[i]*vec4(p+n*.046,1.)).xyz*.5+.5;
    if(any(greaterThan(abs(b-.5),vec3(.497))))return 1.;
    float delta=(b.z-texture(depths,vec3(b.xy,i)).r)*112.;
    return 1.-smoothstep(.017,.108,delta)*mix(1.,exp(-max(0.,delta)*.32),closeness);
}
vec3 exposure(vec3 p,vec3 n){
    vec3 sum=vec3(0.);
    for(int i=0;i<24;i++){
        float v=visible(i,p,n,i<16?0.:1.);
        if(i<8)sum.x+=v;
        else if(i<16)sum.y+=v;
        else sum.z+=v;
    }
    return sum*.125;
}
vec4 surface(vec3 p,vec3 n){
    vec3 weights=pow(abs(n),vec3(4.));
    weights/=dot(weights,vec3(1));
    return weights.x*texture(fine,p.yz)+weights.y*texture(fine,p.xz)+weights.z*texture(fine,p.xy);
}
float lobe(vec3 r,vec3 dir,float power){
 return pow(max(0.,dot(r,normalize(dir))),power);
}
void main(){
    vec3 n=normalize(N), V=normalize(eye-P);
    if(dot(V,n)<0.)n=-n;
    float d=distance(eye,P);
    bool seat=K==1||K==6||K==13;
    bool paper=(K==2||K==3||K==4||K==7||K==12);
    vec3 relative=P-moveBag;
    if(!seat) {
      float j=style<.5?0.:smoothstep(.83,1.08,time);
      float a=.042*j,b=.015*(j-smoothstep(1.08,1.38,time));
      relative.xy=mat2(cos(b),-sin(b),sin(b),cos(b))*relative.xy;
      relative.xz=mat2(cos(a),sin(a),-sin(a),cos(a))*relative.xz;
    }
    vec3 c;
    float t=(style<.5?time:1.4+time);
    vec3 cold=vec3(.48,.715,1.08),sunset=vec3(1.0,.705,.39);
    float pass=g((mod(.78*P.x+.31*P.z+.41*P.y-41.*t+58.,64.)-32.)/12.);
    float streak=g((P.x+.65*P.y+.22*P.z+18.-17.*t)/10.);
    if(K==10){
      vec2 pt=vec2(P.x+.82*P.z,P.y);
      c=vec3(.022,.048,.095);
      for(int j=0;j<3;j++){
        float h=float(j);
        vec2 a=(pt+vec2(time*(46.+18.*h),h*5.))/vec2(16.,10.);
        vec2 id=floor(a);float m=noise(id);vec2 q=fract(a)-.5;
        q+=(vec2(m,noise(id+13.))-.5)*.51;
        float dst=length(q*vec2(1.02,1.44));
        vec3 lamp=m>.77?sunset:(m>.56?vec3(1.,.11,.041):cold);
        c+=lamp*step(.41,m)*(g(dst*4.)*.18+1.66*(1.-smoothstep(.14,.16,dst)));
      }
    }else{
      vec3 shadow=exposure(relative,n);
      float ao=.21+.79*shadow.z;
      vec3 L=normalize(vec3(-.69,.75,.32)),B=normalize(vec3(.58,.68,-.65));
      float key=sat(.5+.5*dot(L,n)), fill=sat(.5+.5*dot(n,B));
      vec3 ambient=vec3(.266,.295,.355)*ao;
      float bounce=.32+.68*smoothstep(-.8,13.,P.y);
      vec3 direct=sunset*(.75+.68*pass+.18*streak)*pow(key,1.64)*(.08+.92*shadow.x);
      vec3 indirect=cold*(.39+.32*streak)*pow(fill,1.86)*(.19+.81*shadow.y);
      vec3 glow=ambient+direct+indirect;
      if(paper){
         vec3 base=C;
         if(K==2)base=texture(ink,uv).rgb;
         if(K==12)base=texture(back,uv).rgb;
         if(K==4)base=texture(band,uv).rgb;
         float fiber=surface(localPos*.16,n).a;
         base*=1.+(fiber-.5)*.146;
         if(K==3){
             base=mix(base,vec3(.71,.682,.57),.48);
             glow=.31*vec3(.93,.88,.79)+.64*glow;
         }
         c=pow(max(vec3(.0),base),vec3(1.22))*glow;
         c+=.012*ao;
         if(K==2||K==12)c*=vec3(.86,.95,.90);
         if(K==7)c*=vec3(1.,1.17,1.32);
         c*=.77+.23*smoothstep(10.,17.3,P.y);
      }else{
         vec4 tile=surface(localPos*.128,n);
         float grain=tile.b-.5;
         float vary=surface(localPos*.037,n).a-.5;
         vec3 dn=tile.rga-.5;
         vec3 detail=normalize(n+dn*(K==0?.33:.147));
         vec3 r=reflect(-V,detail);
         float fres=pow(max(0.,1.-dot(n,V)),3.);
         float strip=g((r.y-.58+.09*sin(t*4.8))*6.)*smoothstep(.19,.62,-r.x);
         float overhead=lobe(r,vec3(-.28,.8,-.4),14.);
         float glint=lobe(r,vec3(.72,.49,-.64),25.);
         float left=lobe(r,vec3(-.87,.55,.18),11.);
         float right=lobe(r,vec3(.86,.64,.08),16.);
         float spec=.38+.66*pass;
         float light=dot(detail,L);
         vec3 base=pow(max(C,vec3(.001)),vec3(1.15));
         if(K==0){
            base*=1.+.39*grain+.39*vary+.21*(light-dot(L,n));
            base+=vec3(.026,.015,.006)*smoothstep(.55,1.,tile.b);
         }
         if(K==6)base*=.89+.08*sin(localPos.x*23.)*sin(localPos.y*25.);
         if(K==13)base*=.8+.28*sin(.79*localPos.z+19.*localPos.y+vary);
         c=base*glow;
         float gloss=K==11?.16:K==9?.27:seat?.6:1.;
         vec3 refl=cold*(.16*glint+.12*right+.06*overhead+.09*fres)*(.14+.86*shadow.y)
              +sunset*(.12*left+.102*strip+.13*fres)*spec*(.22+.78*shadow.x);
         c+=refl*gloss*(.88+.52*grain);
         c+=vec3(.093,.016,.006)*fres*streak;
         if(K==5){
            float metal=smoothstep(.04,.44,abs(r.y))+.45*smoothstep(.56,.62,r.z);
            c=C*(.14+.59*metal+.63*left+2.35*strip+1.1*pass*overhead)+cold*(glint+.39*fres);
            c*=.57+.43*shadow.x;
         }
         if(K==11)c*=.48+.38*smoothstep(8.,18.,P.y);
         if(seat){
            float a=length(max(vec2(0),abs(relative.xz)-vec2(17.,8.)));
            c*=1.-.85*g(a/9.)*g(P.y/11.);
            c+=cold*.032*(.4+streak)*ao;
         }
         if(K==0){
            c+=base*vec3(.23,.24,.31)*ao;
            c+=sunset*(.07+.15*pass)*pow(sat(dot(normalize(vec3(-.5,.4,.7)),detail)),12.)*shadow.x;
            c+=vec3(.95,.29,.12)*.17*pow(sat(dot(detail,normalize(vec3(.94,.1,.03)))),3.)*g((P.x-20.)/7.);
            c+=cold*.088*fres*pow(max(0.,dot(detail,normalize(vec3(-.1,.95,.19)))),2.);
            c+=cold*(.16+.12*streak)*lobe(r,vec3(.65,.55,-.39),8.)*ao;
            c+=cold*(.15+.15*streak)*pow(max(0.,dot(detail,normalize(vec3(.8,.52,-.65)))),4.)*ao;
            c+=.053*cold*fres*ao;
         }
         if(seat)c+=base*cold*(.42+.48*pass)*ao;
         c*=.39+.61*bounce;
      }
    }
    float blur=abs(1.-focus*gl_FragCoord.w)*(style<.5?19.:16.);
    if(any(isnan(c))||any(isinf(c)))c=C*.58;pix=vec4(clamp(c,0.,4.),blur);
}"""
POST = """#version 330
uniform sampler2D screen;
uniform float time,glow;
in vec2 uv;out vec4 pix;
void main(){
    vec4 raw=textureLod(screen,uv,0.);
    float l=clamp(log2(max(1.,raw.a*glow)),0.,5.);
    vec3 c=textureLod(screen,uv,l).rgb;
    vec2 stepv=exp2(l)*.84/vec2(textureSize(screen,0));
    for(int i=0;i<10;i++){
        float t=float(i)*.62832;
        c+=textureLod(screen,uv+stepv*vec2(cos(t),sin(t)),l).rgb;
    }
    c=mix(raw.rgb,c/11.,smoothstep(.05,1.,l));
    for(int i=3;i<=5;i++)c+=.086*max(vec3(0.),textureLod(screen,uv,float(i)).rgb-.78);
    vec2 d=uv-.5;
    c=max(vec3(.0),c*(1.205-.62*dot(d,d))-.014);
    c=c/(.99+.39*c);
    float grain=fract(52.982*fract(dot(gl_FragCoord.xy+time,vec2(.06711056,.00583715))));
    pix=vec4(c+vec3(.003,.005,.014)+.017*(grain-.5),1.);
}"""
