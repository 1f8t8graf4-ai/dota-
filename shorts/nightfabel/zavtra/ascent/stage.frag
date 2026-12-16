#version 330
uniform sampler2D ink, skyline, grainmap;
uniform vec3 eye;
uniform float time, cover, fade, reveal;
in vec3 P,N,C,L;
in vec2 uv;
flat in int kind;
layout(location=0) out vec4 paint;
float sat(float v){return clamp(v,0.,1.);}
float sq(float v){return v*v;}
float gauss(float x){return exp(-x*x);}
float grain(vec2 x){return texture(grainmap,x).r-.5;}
float boxsd(vec2 x,vec2 size){vec2 d=abs(x)-size; return length(max(d,0.))+min(max(d.x,d.y),0.);}
vec3 dusk(vec2 x){return texture(skyline,clamp(x,.001,.999)).rgb;}
float noise1(vec2 p){return fract(sin(dot(mod(p,127.),vec2(57.7,119.61)))*438.17);}
const vec3 apricot = vec3(1.,.60,.28);
const vec3 amber = vec3(1.,.79,.50);
const vec3 blue = vec3(.46,.72,1.);
const vec3 ice = vec3(.68,.87,1.);
const vec3 lamp = vec3(-.546,1.116,.46);
vec3 lit(){
 vec3 n=normalize(N),v=normalize(eye-P);
 if(dot(n,v)<0.)n=-n;
 vec3 r=reflect(-v,n);
 float fr=pow(1.-sat(dot(n,v)),3.);
 if(kind==5)return C; // luminous material
 if(kind==6)return dusk(uv);
 if(kind==7){ // corporate glass
    vec2 g=uv*vec2(28.,24.);
    vec2 cell=floor(g);
    float h=noise1(cell);
    vec2 u=fract(g);
    vec3 sky=dusk(vec2(.5,.46)+vec2(.36*r.x,-.42*r.y)+vec2(.004,.003)*h);
    float band=smoothstep(.03,.07,u.y)*smoothstep(.0,.08,1.-u.y);
    float wall=smoothstep(.008,.04,u.x)*smoothstep(.008,.04,1.-u.x);
    vec3 glow=mix(vec3(.12,.20,.27),vec3(.85,.51,.23),smoothstep(.77,1.,h));
    float blinds=.70+.30*smoothstep(.0,.22,fract(u.y*13.+u.x*.2));
    vec3 color=vec3(.018,.04,.062)+sky*(.16+.63*fr+h*.08)+glow*blinds*(.12+.55*h)*smoothstep(.21,.56,u.y);
    color+=max(h-.47,0.)*gauss((u.y-.73-u.x*.03)*90.)*smoothstep(.24,.54,u.x)*apricot;
    float y=(P.y+26.)/2.17;
    vec2 g2=vec2(P.x/.515,y);
    vec2 xy=fract(g2);
    float h2=noise1(floor(g2));
    float glow2=smoothstep(.32,.89,h2);
    float ref=gauss((r.x-.13)*5.)+.3*gauss((r.x-.42)*12.);
    float blinds2=.57+.43*sat(fract(xy.y*19.+.18*xy.x)*9.);
    float lightstrip=smoothstep(.63,.74,xy.y)*(1.-smoothstep(.76,.85,xy.y));
    float dark= .16+.84*smoothstep(1.25,2.5,min(abs(P.y+15.19),abs(P.y+6.51)));
    vec3 inside=(.03+.63*glow2)*(blinds2*(.35+.65*xy.y)+.4*lightstrip)*mix(vec3(.14,.41,.62),vec3(.99,.53,.23),smoothstep(.71,.95,h2));
    color=(color*.67+inside*dark+ref*vec3(.026,.069,.096))*(.76+.24*sat(8.*xy.x));
    float flow=exp(-abs(P.y-mix(-24.,.34,clamp((time+.35)/3.56,0.,1.)))*.32);
    color+=apricot*.11*flow*exp(-abs(abs(P.x)-3.4)*1.8);
    float office=smoothstep(.35,.73,h2);
    // Small desks and shading fins behind the glass. Window reflections drift in front.
    float yy=fract(y-.014);
    float idx=floor(g2.x);
    float silhou=step(yy,.21+.12*noise1(vec2(idx,2.1)))*step(.3,xy.x)*step(xy.x,.8);
    float shadow=step(.16,yy)*step(yy,.205);
    color*=1.-.49*max(silhou,shadow)*office;
    color+=dark*apricot*gauss((yy-.72)*100.)*.47*glow2*smoothstep(.27,.4,xy.x);
    color+=vec3(.11,.18,.27)*gauss((r.x-.10+r.y*.32)*7.)*(.2+.65*h2);
    return mix(vec3(.015,.031,.053),color,wall*band)*C;
 }
 if(kind==8){ // type printed on a plane outside the glass
    vec4 q=texture(ink,uv);
    if(q.a<.36)discard;
    float flare=gauss((uv.x-time*1.1+.4)*6.)+.8*gauss((uv.x-(time-1.42)*1.3)*8.);
    float shine=gauss((uv.y-.47)*7.);
    if(q.b<.66)q.rgb*=mix(vec3(1.,1.,.98),vec3(.93,.8,.63),smoothstep(.48,.75,uv.y));
    return q.rgb*(1.025+flare*.28-uv.y*.225+shine*.12)*C*reveal;
 }
 if(kind==9){ // exterior metal
    vec3 metal=(.13+.44*fr+.6*gauss((r.x+.34)*6.)+.17*gauss((r.x-.3)*15.))*C;
    float flow=exp(-abs(P.y+17.-time*5.)*.9)*gauss((abs(P.x)-3.45)*2.);
    return apricot*flow+metal+(.18+fr*.33)*dusk(vec2(.55+.35*r.x,.49-.52*r.y))*mix(ice,C,.42);
 }
 if(kind==10){ // backlit frit glass across the tower
    float b=gauss((L.x+.8*sin(L.y*.71))*1.6);
    vec3 sref=dusk(vec2(.5,.46)+vec2(.36*r.x,-.42*r.y));
    return C*(.7+.3*fr)+ice*(.024+.034*b)*(.7+.3*sin(10.*P.y+P.x*.2))+sref*.081;
 }
 if(kind==16){ // a luminous trace runs along the vertical fins
    float rise=-18.+time*5.84;
    float h=rise-P.y;
    float hot=gauss((h-.14)*1.6)+.68*gauss(h*.27)*step(.05,h);
    return vec3(.23,.18,.14)+hot*vec3(2.,1.26,.42);
 }
 if(kind==17){
    return C*(.56+.25*gauss((P.x+.62)*4.)+.4*gauss((P.x-.4)*5.));
 }
 if(kind==11){ // last window
    vec3 m=dusk(vec2(.46+.49*r.x,.47-.37*r.y));
    return mix(vec3(.08,.14,.21),m,.75);
 }
 vec2 grainUV=P.xz+P.yy*vec2(.067,1.);
 float fleck=grain(grainUV*1.08);
 vec3 toLamp=lamp-P;
 float ldist=length(toLamp);
 vec3 lw=normalize(toLamp);
 float ll=(.08+.092*max(dot(lw,n),0.0))/(.05+ldist*ldist);
 ll*=.35+.65*smoothstep(-.86,-.24,P.z);
 vec3 sun=normalize(vec3(.55,.35,-.84));
 float rim=sat(dot(n,sun))*.8+fr*.12;
 float sky=sat(dot(n,normalize(vec3(-.44,1,.42))));
 float highlight=sat(dot(r,sun));
 float diffuse=sat(dot(n,normalize(vec3(-.72,.69,.38))));
 float focus=gauss((P.x-.12)/1.17)*gauss((P.z-.69)/.87);
 vec3 irradiance=vec3(.24,.32,.49)+sky*ice*.35+diffuse*vec3(.51,.48,.45)+rim*apricot*.82+ll*apricot;
 vec3 rgb=C*irradiance;
 vec3 streaks=amber*gauss((r.z+.4)*8.)+blue*gauss((r.x+.47)*5.);
 if(kind==1){ // burnished metal: narrow reflected windows
    float line=.38*gauss((r.x-.49)*20.)+.6*gauss((r.z+.95)*23.);
    vec3 ref=dusk(vec2(.49+r.x*.42,.49-r.y*.56));
    rgb=C*(.12+ref*.71+streaks*.56+fr*.25+line+.03*fleck);
    rgb+=C*amber*(pow(highlight,32.)*.82+pow(sat(dot(lw,r)),18.)*2.);
 }
 if(kind==2){ // dark leather
    float seam=1.;
    if(L.y>.65 && L.z<.06){
      seam-=.38*gauss((L.y-.852)*115.)+.18*gauss((L.y-1.295)*185.);
    }
    float emb=grain(vec2(L.x,L.y+L.z)*.9);
    rgb=C*(.72+emb*.12)*irradiance+ice*.07*diffuse+vec3(.075,.111,.16)*fr;
    rgb+=apricot*(.25*pow(highlight,4.)+fr*.6*max(0.,-n.z+.1))+.30*ll*apricot;
    rgb+=vec3(.018*emb);
    float h=gauss((L.y-1.11+.17*L.x)/.32);
    rgb*=.64+.21*h;
    float rimline=pow(1.-abs(n.z),2.)*smoothstep(.81,1.,L.y);
    rgb+=mix(ice*.19,apricot*.33,smoothstep(-.2,.25,L.x))*rimline;

    rgb+=ice*.073*gauss((L.x+.23)/.055)*h;
    rgb+=vec3(.21,.097,.038)*gauss((L.x-.252)/.045)*h;
    float edgeLight=pow(abs(n.x),2.)*gauss((L.y-1.10)*1.26);
    rgb+=mix(vec3(.08,.19,.3),vec3(.63,.31,.16),smoothstep(-.2,.3,L.x))*edgeLight;
    rgb+=vec3(.45,.22,.102)*smoothstep(1.37,1.445,L.y);
    rgb+=ice*.055*gauss((L.y-.75-L.x*.11)*15.);
    rgb+=apricot*.115*gauss((L.y-1.33-L.x*.13)*27.);
    rgb*=1.-.56*gauss((L.y-1.291)*104.);

    rgb*=(.86+.14*seam)*(.27+.73*smoothstep(.43,.69,L.y));
 }
 if(kind==3){ // quarter-cut walnut
    vec2 g=vec2(P.x,P.z+P.y*.76);
    float w=grain(g*vec2(.04,.53))+.55*grain(g*vec2(.05,1.6));
    rgb=C*(1.+.16*w)*irradiance+vec3(.045,.054,.074)*fr;
    float glint=gauss((P.x+.639+(P.z-.59)*.21)*6.);
    rgb+=apricot*glint*.21*gauss((P.z-.74)*2.1)*max(0.,n.y);
    rgb*=.69+.22*sky;
    rgb+=max(0.,n.y)*gauss((P.x+.54-.24*(P.z-.7))/.115)*vec3(.33,.145,.05)*gauss((P.z-.82)/.51);
    rgb+=max(0.,n.y)*gauss((P.x-.45)/.15)*vec3(.02,.07,.155)*fr;
    rgb+=gauss((P.x-.65)*8.)*apricot*.14*fr;
 }
 if(kind==4){ // desktop mat
    rgb=C*irradiance+ice*.065*fr+.026*fleck;
    float pen=length(vec2(P.x-.273+.236*(P.z-.749),max(0.,abs(P.z-.749)-.071)));
    rgb*=1.-.79*exp(-pen*92.);

 }
 if(kind==12){ // a lamp with a linen diffuser
    rgb=mix(vec3(.58,.253,.103),vec3(1.21,.823,.392),pow(1.-uv.y,.73));
    rgb*=.99+.024*fleck+.045*sin(uv.x*394.);
 }
 if(kind==13 || kind==14){
    vec3 t=texture(ink,uv).rgb;
    float paper=grain(uv*vec2(.8,1.8))*.022;
    if(kind==13){
       float foil=smoothstep(.28,.65,t.r);
       float spec=.27+.49*gauss((uv.x+uv.y*.38-.23-(time-5.3)*.74)*5.);
       rgb=mix(t*(.66+.081*fleck)*irradiance+ice*.075*fr+paper,t*(.73+spec),foil);
       rgb+=vec3(.04,.062,.060)*gauss((uv.x+.48*uv.y-.49)/.28);
       rgb*=.85+.22*uv.x;
       rgb*=1.-.4*gauss((uv.x-.042)*138.);
       rgb+=ice*.07*gauss((uv.x-.052)*115.);
    }else{

       float edge=.28*gauss(uv.x*16.)+.062*gauss((1.-uv.x)*24.);
       rgb=t*vec3(.94,.97,1.)*(.913+paper-edge+.041*uv.x);
       rgb*=1.-.08*gauss((uv.x-.49*uv.y-1.)/.21);
       if(cover<1.53)rgb*=.53+.47*smoothstep(.93*cos(cover)-.1,cos(cover)+.15,uv.x);
       if(cover>1.53)rgb*=.97-.31*gauss(uv.x*5.)*sat(3.-cover);
       rgb*=1.-.16*gauss((uv.x-.105)*(4.1+2.*sat(3.-cover)));
    }
 }
 if(kind==15){ // floor
    rgb=C*irradiance+fr*dusk(vec2(.5+.5*r.x,.58-.5*r.y))*.28;
    rgb*=1.-.63*exp(-dot(P.xz,P.xz)*.9);
 }
 // Contact shadows stay in world units on the desk.
 if((kind==4||kind==3) && abs(P.y-.76)<.06){
    vec2 g=P.xz-vec2(.055,.768);
    float fd=boxsd(mat2(.993,.119,-.119,.993)*g,vec2(.142,.19));
    float shade=.29*exp(-max(0.,fd)*33.)+.38*exp(-max(0.,fd)*146.);
    shade+=.54*exp(-max(0.,boxsd(P.xz-vec2(.609,.52),vec2(.166,.125)))*43.);
    shade+=.41*exp(-max(0.,boxsd(P.xz-vec2(.82,.92),vec2(.177,.133)))*38.);
    if(kind==3)shade+=.35*exp(-max(0.,boxsd(P.xz-vec2(.0,.771),vec2(.412,.315)))*75.);
    shade+=.45*exp(-max(0.,length(P.xz-lamp.xz)-.104)*39.);
    vec2 shadow=vec2(P.x-.072,P.z-.781);
    shade+=.24*exp(-max(0.,boxsd(shadow,vec2(.144,.198)))*27.);
    rgb*=max(.08,1.-shade);
    // Folding lid shadows the pad as it passes the vertical.
    float fold=boxsd(mat2(.993,.119,-.119,.993)*g+vec2(.141-.14*cos(cover),0),vec2(.144*abs(cos(cover)),.19));
    rgb*=1.-.52*exp(-max(0.,fold)*25.)*smoothstep(1.38,2.95,cover);
    // A soft strip of sunset reflected across the desk and pad
    rgb+=apricot*.087*gauss((P.z-.929+P.x*.42)/.10)*(1.-shade);
    rgb+=focus*.01*ice;
 }
 return rgb;
}
void main(){
 vec3 z=lit();
 paint=vec4(max(z,0.),kind==11?fade:1.);
}
