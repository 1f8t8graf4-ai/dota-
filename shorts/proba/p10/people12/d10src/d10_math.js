(()=>{
const STY=Q.get('style')||'-';
let D=null;
async function loadDuh(){
  const src=await (await fetch('/s/proba/p10/people12/anime-cel/src/duh8.js?'+Date.now())).text();
  let b=src.slice(src.indexOf('(() => {')+8);b=b.slice(0,b.lastIndexOf('})();'));
  b=b.replace(/if \(!window\.NO_DUH8\) shots\(\[\[0, shot\]\]\);/,'');
  b='let G;'+b+';return {path,cel,fill,line,ell,inLocal,headSide,sideNeck,chair,walker,C,dark,hx,HS,setG:g=>{G=g},pos:(x,y,s)=>{OX=x;OY=y;S=s},mode:m=>{MODE=m}};';
  D=new Function('W','H',b)(W,H);
}
// ---------------- математика ----------------
const DG=Math.PI/180,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{const t=cl((x-a)/(b-a));return t*t*(3-2*t);};
const V={add:(a,b)=>[a[0]+b[0],a[1]+b[1]],sub:(a,b)=>[a[0]-b[0],a[1]-b[1]],mul:(a,k)=>[a[0]*k,a[1]*k],len:a=>Math.hypot(a[0],a[1]),
  nrm:a=>{const l=Math.hypot(a[0],a[1])||1;return[a[0]/l,a[1]/l];},rot:(a,t)=>{const c=Math.cos(t),s=Math.sin(t);return[a[0]*c-a[1]*s,a[0]*s+a[1]*c];},
  perp:a=>[-a[1],a[0]],cross:(a,b)=>a[0]*b[1]-a[1]*b[0],dot:(a,b)=>a[0]*b[0]+a[1]*b[1],lerp:(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k]};
const V3={add:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],mul:(a,k)=>[a[0]*k,a[1]*k,a[2]*k],
  dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],
  nrm:a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return[a[0]/l,a[1]/l,a[2]/l];},lerp:(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k],
  rot:(v,k,t)=>{const c=Math.cos(t),s=Math.sin(t),d=V3.dot(k,v),x=V3.cross(k,v);return[v[0]*c+x[0]*s+k[0]*d*(1-c),v[1]*c+x[1]*s+k[1]*d*(1-c),v[2]*c+x[2]*s+k[2]*d*(1-c)];}};
// кривая по ключам: монотонный кубический сплайн — скорость непрерывна, без «стоп-кадров» на каждом ключе
function trk(keys){const n=keys.length,T=keys.map(k=>k[0]),Y=keys.map(k=>k[1]),d=[],m=new Array(n).fill(0);
  for(let i=0;i<n-1;i++)d.push((Y[i+1]-Y[i])/Math.max(1e-6,T[i+1]-T[i]));
  for(let i=1;i<n-1;i++){if(d[i-1]*d[i]<=0)m[i]=0;else{m[i]=(d[i-1]+d[i])/2;const lim=3*Math.min(Math.abs(d[i-1]),Math.abs(d[i]));if(Math.abs(m[i])>lim)m[i]=lim*Math.sign(m[i]);}}
  return t=>{if(t<=T[0])return Y[0];if(t>=T[n-1])return Y[n-1];let i=0;while(t>T[i+1])i++;const h=T[i+1]-T[i],u=(t-T[i])/h,u2=u*u,u3=u2*u;
    return(2*u3-3*u2+1)*Y[i]+(u3-2*u2+u)*h*m[i]+(-2*u3+3*u2)*Y[i+1]+(u3-u2)*h*m[i+1];};}
const softmin=(k,...v)=>{const m=Math.min(...v);let s=0;for(const x of v)s+=Math.exp(-(x-m)/k);return m-k*Math.log(s);};
function hexRGB(c){const m=/^#([0-9a-f]{6})$/i.exec(c);if(m){const n=parseInt(m[1],16);return[n>>16,n>>8&255,n&255];}const r=/rgba?\(([^)]+)\)/.exec(c);return r?r[1].split(',').slice(0,3).map(Number):[128,128,128];}
const mixc=(a,b,k)=>{const A=hexRGB(a),B=hexRGB(b);return'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')';};
const rgba=(c,a)=>'rgba('+hexRGB(c).join(',')+','+a+')';

