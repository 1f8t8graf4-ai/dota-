function limb(P0,P1,P2,w1,wj,w2,o={}){
  const a=V.sub(P1,P0),b=V.sub(P2,P1),L1=V.len(a)||1e-6,L2=V.len(b)||1e-6,d1=V.nrm(a),d2=V.nrm(b),n1=V.perp(d1),n2=V.perp(d2);
  const bend=Math.atan2(V.cross(d1,d2),V.dot(d1,d2)),cv=bend>0?-1:1;
  const half=Math.abs(bend)/2,trim=wj*Math.tan(Math.min(half,1.2))*1.05;
  const side=s=>{const pts=[];
    for(const[f,w]of w1){if(s!==cv&&f*L1>L1-trim)continue;pts.push(V.add(V.add(P0,V.mul(d1,f*L1)),V.mul(n1,s*w)));}
    if(s===cv){const a0=Math.atan2(n1[1]*s,n1[0]*s),a1=Math.atan2(n2[1]*s,n2[0]*s);let da=a1-a0;while(da>Math.PI)da-=TAU;while(da<-Math.PI)da+=TAU;
      const N=Math.max(2,Math.ceil(Math.abs(da)/.3));for(let i=0;i<=N;i++){const tt=a0+da*i/N;pts.push([P1[0]+Math.cos(tt)*wj,P1[1]+Math.sin(tt)*wj]);}}
    else{const k=Math.min(1.55,1/Math.max(.35,Math.cos(half)));const dir=V.nrm(V.add(n1,n2));pts.push(V.add(P1,V.mul(dir,s*wj*k*(o.bunch||.94))));}
    for(const[f,w]of w2){if(s!==cv&&f*L2<trim)continue;pts.push(V.add(V.add(P1,V.mul(d2,f*L2)),V.mul(n2,s*w)));}
    return pts;};
  const A=side(1),B=side(-1);
  const end=[...A.slice(-1)[0],1],end2=[...B.slice(-1)[0],1];A[A.length-1]=end;B[B.length-1]=end2;
  let cap=[];
  if(o.cap){const r=w1[0][1],a0=Math.atan2(-n1[1],-n1[0]);for(let i=1;i<8;i++){const tt=a0-Math.PI*i/8;cap.push([P0[0]+Math.cos(tt)*r*(o.capK||1),P0[1]+Math.sin(tt)*r*(o.capK||1)]);}}
  const poly=[...A,...B.slice().reverse(),...cap];
  return{poly,A,B,bend,cv,P1,n1,n2,d1,d2,wj,L1,L2};}
// складки ткани на сгибе: тонкие серповидные тени изнутри сгиба к середине
function folds(L,col,k0=18,n=3,len=1){const k=cl((Math.abs(L.bend)/DG-k0)/75);if(k<=0)return;
  const s=-L.cv,dir=V.nrm(V.add(L.n1,L.n2)),da=V.nrm(V.add(L.d1,L.d2));
  for(let i=0;i<n;i++){const o=(i-(n-1)/2);
    const S0=V.add(L.P1,V.add(V.mul(dir,s*L.wj*.92),V.mul(da,o*.085)));
    const E0=V.add(L.P1,V.add(V.mul(dir,s*L.wj*(.92-1.05*k*len)),V.mul(da,o*.13+.03)));
    const C0=V.add(V.lerp(S0,E0,.5),V.mul(da,.05*o+.02));
    const pts=[],pt2=[];for(let j=0;j<=8;j++){const u=j/8,m=1-u;const p=[m*m*S0[0]+2*m*u*C0[0]+u*u*E0[0],m*m*S0[1]+2*m*u*C0[1]+u*u*E0[1]];
      const nn=V.perp(V.nrm(V.sub(E0,S0))),w=.016*k*Math.sin(Math.PI*Math.min(1,u*1.15));pts.push(V.add(p,V.mul(nn,w)));pt2.push(V.add(p,V.mul(nn,-w*.3)));}
    D.fill([...pts,...pt2.reverse()],col);}}
