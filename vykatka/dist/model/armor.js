// Soviet vehicles. Local units in metres, origin on the ground, X toward the rear.
function armor(id){
 const f=factory(),{root,part,rod,box,ball,loft,group,metal,add,tube,hinge,star}=f;
 let apc=id==='btr',ifv=id==='bmp'||apc,aa=id==='zsu',heavy=!ifv&&!aa,ural=id==='t72';
 const paint=ural?0x535740:apc?0x53624c:0x566044,lip=0x6a714f,recess=0x343e31,tyre=0x222522,iron=metal(0x47483f,44),bolt=metal(0x868370,63),dark=0x161b18,lens=metal(0x152d37,112);
 let height=apc?1.86:ifv?1.53:aa?1.57:1.381;
 let scale=apc?1.64:heavy?1.65:1.76;
 root.scale.setScalar(scale);root.position.y=-1.964;
 const body=part('armor','airframe',[0,.48,0],true);
 const ring=(p,m,pos,r,h,n=36)=>rod(p,m,pos,[pos[0],pos[1]+h,pos[2]],r,r,n);
 const rim=(p,m,x,y,z,r,w,n=30)=>rod(p,m,[x,y,z],[x,y,z+w],r,r,n);
 const flat=(x,w,low,top)=>[x,w,(top-low)/2,(top+low)/2];
 const L=apc?3.72:ifv?3.33:aa?3.19:3.34,B=apc?1.196:ifv?1.238:1.221;
 loft(body,paint,[flat(-L,.016,.92,.94),flat(-L+.04,B-.075,.885,.99),flat(-L+.61,B,.42,1.173),flat(-L+1.51,B,.39,height),flat(L-.33,B,.414,height),flat(L,B-.022,.536,height-.021),flat(L+.004,.01,.83,.85)],.076,28);
 box(body,lip,[2*L-1.534,.076,B*2-.037],[.743,height-.028,0]);
 let motor=part('diesel','engine',[1.18,1.44,.52]),fuel=part('cell','fuel',[.7,.76,-1.62]);
 const mx=id==='bmp'?-1.786:2.24;
 box(motor,iron,[1.22,.55,1.37],[mx,.836,0]);
 for(let s of [-1,1]){
   for(let j=0;j<6;j++){
     let z=(j-2.5)*.216;
     box(motor,bolt,[.28,.32,.179],[mx+s*.313,1.121,z],[0,0,s*.388]);
     tube(motor,0x896541,[[mx+.067*s,1.07,z],[mx+.12*s,1.269,z],[mx+.51*s,1.244,z]],.023)
   }
   box(fuel,paint,[1.152,.66,.36],[mx,.82,s*.956]);
   let x=mx+.178*s;
   box(body,recess,[.595,.058,1.513],[x+s*.169,height+.012,0]);
   for(let j=0;j<11;j++)box(body,j%2?lip:paint,[.036,.075,1.438],[x+s*(j*.052-.081),height+.047,0],[0,0,.19])
 }
 // Individual shoes follow flat ground, sloping approach, idler and sprocket.
 for(let s of [-1,1]){
   let z=s*(apc?1.214:1.398),a=part('running','gear',[0,-.213,s*1.14]),mud=part('guards','airframe',[0,.79,s*1.523],true);
   let count=apc?4:6,r=apc?.549:ural?.39:heavy?.346:aa?.342:.335;
   for(let j=0;j<count;j++){
      let x=apc?[-2.389,-1.08,1.031,2.351][j]:(j-2.5)*(heavy?.878:.844),y=r+(apc?0:.077);
      let wheel=group(a,[x,y,z]);f.rotors.push(wheel);wheel.userData.axis='z';
      for(let d of [-1,1]){
        let c=d*(apc?.106:.135);
        rim(wheel,tyre,0,0,c-.083,r,.166,32);
        rim(wheel,paint,0,0,c,r*(apc?.615:ural?.844:.892),d*.106);
        rim(wheel,recess,0,0,c+.104*d,r*.61,d*.024);
        rim(wheel,lip,0,0,c+.127*d,r*.466,d*.018);
        rim(wheel,paint,0,0,c+.133*d,r*.278,d*.053);
        for(let i=0;i<8;i++){
          let t=i*pi/4;
          rim(wheel,bolt,r*.371*Math.cos(t),r*.371*Math.sin(t),c+.146*d,.016,d*.016,6);
          if(ural||ifv)rim(wheel,dark,r*.68*Math.cos(t),r*.68*Math.sin(t),c+.106*d,.029,d*.006,8)
        }
      }
      if(apc)for(let k=0;k<34;k++){
        let o=group(wheel);o.rotation.z=k*pi/17;
        for(let sign of [-1,1])box(o,tyre,[.062,.026,.188],[0,r-.004,.095*sign],[0,sign*.314,0]);
      }
      rod(a,recess,[x+.27,.71,z-s*.43],[x,y,z-s*.145],.071)
   }
   if(!apc){
     for(let side of [-1,1]){
       let x=side*2.83;
       rim(a,recess,x,.616,z-.195,.29,.39);
       for(let dz of [-.167,.167])rim(a,lip,x,.616,z+dz,.301,.073);
       rim(a,paint,x,.616,z,.18,.27*s);
       rim(a,iron,x,.616,z,.108,.286*s);
       for(let j=0;j<12;j++)rim(a,dark,x+.235*Math.cos(pi*j/6),.616+.235*Math.sin(pi*j/6),z,.037,.254*s,10)
     }
     function shoe(x,y,b,n){
        let t=group(a,[x,y,z]);t.rotation.z=b;
        box(t,n%4?iron:recess,[.133,.06,.478]);
        box(t,0x535249,[.047,.027,.461],[.024,-.032,0]);
        for(let d of [-1,1])box(t,iron,[.053,.066,.059],[-.059,.014,d*.215]);
        rim(t,bolt,-.047,.004,.237*s,.019,.015*s,7)
     }
     let n=0;
     for(let j=0;j<=32;j++)shoe(-2.328+j*.1455,.048,0,n++);
     for(let j=0;j<40;j++)shoe(-2.764+j*.1417,.951,pi,n++);
     for(let side of [-1,1]){
       for(let j=1;j<=5;j++)shoe(side*(2.33+j*.123),.048+.061*j,side*.466,n++);
       for(let j=0;j<7;j++){
         let b=.594+j*.375;
         shoe(side*(2.83+.337*Math.sin(b)),.618-.337*Math.cos(b),b*side,n++)
       }
     }
   }
   let ly=apc?1.226:1.043;
   box(mud,paint,[2*L-.116,.1,.567],[.011,ly,z]);
   for(let j=0;j<10;j++){
     let x=(j-4.5)*(L*.197);
     box(mud,j%3===0?lip:paint,[L*.194,.065,.593],[x,ly+.076,z]);
     box(mud,lip,[.029,.073,.603],[x-.291,ly+.085,z]);
     if(heavy){
       let drop=ural?.402:.183;
       box(mud,ural?tyre:paint,[.64,drop,.039],[x,ly-drop*.43,z+s*.302]);
       for(let dz of [-.23,0,.23])rim(mud,bolt,x+dz,ly+.011,z+.325*s,.021,.015*s,6)
     }
   }
   box(mud,tyre,[.061,.457,.548],[-L+.038,ly-.214,z],[0,0,-.086]);
   if(heavy){
     for(let j=0;j<5;j++){
       let x=1.567+(j-2)*.644;
       box(mud,paint,[.626,.27,.54],[x,1.247,z]);
       box(mud,lip,[.64,.036,.554],[x,1.387,z]);
       for(let sign of [-1,1])box(mud,recess,[.036,.312,.563],[x+sign*.214,1.248,z]);
     }
     let drum=part('drums','fuel',[1,0,s*.737]);
     rim(drum,paint,L+.311,1.058,.169*s,.307,1.041*s);
     for(let t of [.189,.35,.739,1.051,1.208])rim(drum,t===.35||t===1.051?iron:lip,L+.311,1.058,t*s,.32,.029*s);
   }
   let light=part('lights','avionics',[-.7,.49,s*.39]);
   rod(light,recess,[-L+.779,1.256,s*.881],[-L+.568,1.256,s*.881],.098,.101);
   rod(light,s>0?0xc0ad7b:lens,[-L+.566,1.256,s*.881],[-L+.54,1.256,s*.881],.081);
   for(let j of [-.08,.08])tube(light,iron,[[-L+.484,1.119,s*.881+j],[-L+.459,1.397,s*.881+j],[-L+.834,1.392,s*.881+j],[-L+.871,1.192,s*.881+j]],.014);
   for(let k=0;k<3;k++)box(body,iron,[.126,.04,.68],[-L+.194+k*.125,1.034+.041*k,s*.53],[0,0,.316]);
 }
 if(heavy){
   for(let s of [-1,1]){
     for(let n=0;n<2;n++){
       let z=(.46+n*.11)*s;
       tube(body,iron,[[-L+.35,1.106,z],[-L+.171,1.131,z],[-L+.091,1.014,z],[-L+.298,.94,z]],.039)
     }
     box(body,recess,[.499,.079,.364],[-1.445,height+.094,s*.386]);
     for(let i=0;i<4;i++)box(body,lip,[.521,.084,.027],[-1.453,height+.098,s*(.233+i*.097)]);
     for(let j=0;j<4;j++)tube(body,iron,[[-L+.31,1.101,s*(.521+j*.019)],[-L+.419,1.138,s*.051],[-L+.791,1.246,s*.276],[-L+.949,1.28,s*.54]],.019);
   }
   ring(body,recess,[-1.541,height+.09,0],.327,.103);
   ring(body,paint,[-1.541,height+.198,0],.279,.044);
   box(body,lip,[.176,.126,.263],[-1.892,height+.111,0]);
   box(body,lens,[.049,.093,.204],[-1.983,height+.127,0]);
 }
 if(ifv||aa){
   for(let s of [-1,1]){
     // Roof access, lifting loops, splash shields, tie-downs and side hatches.
     let x=apc?-1.721:-.871;
     ring(body,recess,[x,height+.043,.69*s],.329,.039);
     ring(body,paint,[x,height+.09,.69*s],.293,.041);
     tube(body,lip,[[x-.12,height+.14,.71*s],[x-.12,height+.22,.71*s],[x+.09,height+.22,.71*s],[x+.09,height+.14,.71*s]],.02);
     for(let i=0;i<5;i++){
       let ax=-1.988+i*.979;
       let u=height-.142;
       box(body,recess,[.414,.178,.038],[ax,u,1.228*s]);
       box(body,lip,[.379,.146,.039],[ax,u,1.255*s]);
       rim(body,iron,ax,u,1.287*s,.092,.057*s,14);
       rim(body,dark,ax,u,1.341*s,.049,.016*s,12);
       tube(body,lip,[[ax-.312,height-.024,1.078*s],[ax-.312,height+.086,1.156*s],[ax+.217,height+.086,1.156*s],[ax+.217,height-.014,1.076*s]],.023);
       for(let j=0;j<3;j++)rim(body,bolt,ax-.164+j*.162,u-.137,1.221*s,.017,.024*s,7)
     }
     if(apc){
       let gate=group(body,[-L+1.141,1.574,.55*s]);gate.rotation.z=.656;
       box(gate,recess,[.552,.068,.875]);box(gate,lens,[.44,.093,.779]);
       box(gate,lip,[.382,.052,.846],[.152,.178,0],[0,0,-.644]);
       tube(body,paint,[[-1.28,height,.729*s],[-1.261,height+.045,.994*s],[-.954,height+.091,.979*s],[-.949,height,.759*s]],.027);
       box(body,recess,[.747,.673,.112],[.021,1.151,1.239*s]);
       box(body,paint,[.704,.634,.116],[.021,1.151,1.259*s]);
       rod(body,recess,[1.807,1.569,1.25*s],[3.214,1.569,1.25*s],.118);
       for(let j=0;j<13;j++)rim(body,iron,1.901+j*.094,1.579,1.324*s,.036,.047*s)
     }else{
       for(let j=0;j<2;j++){
         box(body,recess,[.792,.049,.79],[1.61+j*.833,height+.048,.564*s]);
         box(body,paint,[.751,.069,.752],[1.61+j*.833,height+.052,.564*s]);
         for(let d of [-1,1])box(body,lip,[.128,.048,.154],[1.584+j*.833+d*.233,height+.104,.864*s])
       }
       box(body,paint,[2.08,.199,.534],[1.737,1.162,1.388*s]);
       for(let d of [-1,0,1])box(body,iron,[.046,.224,.563],[1.702+d*.733,1.162,1.388*s]);
     }
     for(let j=0;j<3;j++)box(body,iron,[.143,.096,.234],[-L+1.535,height+.056,s*(.259+j*.296)])
   }
   for(let i=0;i<8;i++)box(body,lip,[.041,.051,1.724],[-L+.321+i*.071,1.071+i*(apc?.042:.032),0]);
   rod(body,recess,[-L+.194,1.079,-1.101],[-L+.194,1.079,1.101],.052)
 }
 ring(body,recess,[0,height,0],heavy?1.076:.816,.096);
 let mount=group(root,[id==='bmp'?.422:0,height+.081,0]);f.turn=mount;
 let turret=part('turret','airframe',[0,1.36,0],true,mount);
 const top=heavy?.812:aa?1.31:.776;
 if(heavy){
   // A cast dome with a flared lower shoulder.
   const cross=[[.966,-.036],[1.013,.11],[1,.307],[.945,.492],[.817,.681],[.573,.795],[.088,.835],[0,.84]];
   f.sheet(turret,paint,(u,v)=>{
     let [r,y]=cross[Math.round(v*7)],t=u*pi*2;
     return [Math.cos(t)*r*(ural?1.45:1.34)-.094,y,Math.sin(t)*r*(ural?1.29:1.23)]
   },56,7);
   for(let s of [-1,1]){
     let c=makeCanvas(384,200),ctx=c.getContext('2d');
     ctx.fillStyle=ural?'#535740':'#566044';ctx.fillRect(0,0,384,200);
     ctx.textAlign='center';ctx.textBaseline='middle';ctx.font='bold 146px sans-serif';ctx.fillStyle='#ded9be';ctx.fillText(ural?'721':'643',192,106,324);
     ctx.fillStyle=ural?'#535740':'#566044';
     for(let i=0;i<270;i++)ctx.fillRect(i*37.81%384,(i*i*.713)%200,1+(i%6),3);
     let map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;
     let label=new T.MeshPhongMaterial({map,side:T.DoubleSide});
     f.sheet(turret,label,(u,v)=>{
       let y=.138+.331*v,r=y<.307?1.013-(y-.11)*.013/.197:1-(y-.307)*.055/.185;
       let t=pi/2+s*(.5-u)*.502-.036;
       return [Math.cos(t)*r*(ural?1.45:1.34)-.094,y,s*(.006+Math.sin(t)*r*(ural?1.29:1.23))]
     },14,10);

     box(turret,paint,[.811,.384,.42],[.78,.42,s*1.033],[0,s*.39,0]);
     for(let d of [-1,1])box(turret,recess,[.039,.396,.437],[.786+d*.23,.426,s*(1.042-d*.099)],[0,s*.39,0]);
     tube(turret,lip,[[.419,.549,s*1.225],[.18,.606,s*1.314],[-.669,.547,s*1.199],[-.936,.482,s*.976]],.018);
     for(let i=0;i<(ural?5:3);i++){
       let x=-.692-i*.108,z=s*(1.097-.063*i);
       rod(turret,recess,[x,.286,z],[x-.178,.548,z+s*.09],.051);
       rod(turret,iron,[x-.179,.551,z+s*.09],[x-.2,.593,z+s*.096],.057)
     }
   }
   box(turret,paint,[.424,.451,1.645],[1.311,.36,0]);
   for(let i of [-.752,-.22,.22,.752])box(turret,iron,[.441,.485,.041],[1.319,.345,i]);
   let ir=part('scope','avionics',[-.8,.593,.57],false,mount);
   rod(ir,lip,[-1.137,.529,.578],[-1.51,.529,.578],.191,.206);
   rod(ir,lens,[-1.515,.529,.578],[-1.538,.529,.578],.174);
   for(let i=0;i<6;i++)box(ir,iron,[.031,.312,.012],[-1.555,.529,.441+i*.052])
 }else if(aa){
   box(turret,paint,[2.379,1.271,2.466],[.158,.614,0]);
   for(let s of [-1,1]){
     box(turret,paint,[.599,.951,.436],[-1.105,.554,s*.961],[0,s*.369,0]);
     for(let i=0;i<4;i++)box(turret,lip,[.438,.759,.078],[.086+i*.46,.586,s*1.236]);
     tube(turret,lip,[[-.567,.82,s*1.298],[.09,1,s*1.315],[1.25,1,s*1.315],[1.33,.719,s*1.249]],.023)
   }
   let dish=part('dish','avionics',[1.44,.836,0],false,mount),boom=hinge(dish,'dish',[1.245,1.183,0],'z',-1.184);
   box(boom,recess,[.25,.601,.316],[0,.248,0]);
   f.sheet(boom,lip,(u,v)=>[.117-v*v*.39,.889+.666*v*Math.sin(u*2*pi),v*.722*Math.cos(u*2*pi)],42,9);
   for(let i=0;i<8;i++)rod(boom,recess,[-.28,.889+.656*Math.sin(i*pi/4),.695*Math.cos(i*pi/4)],[-.704,.889,0],.014);
   box(boom,iron,[.269,.207,.201],[-.692,.889,0])
 }else{
   rod(turret,paint,[0,0,0],[0,.585,0],apc?.736:.969,apc?.561:.742,14);
   ring(turret,lip,[0,.586,0],apc?.565:.741,.047);
   if(!apc)rod(turret,recess,[-.62,.957,0],[.736,.957,0],.114,.114,18);
   for(let s of [-1,1])for(let i=0;i<3;i++)rod(turret,iron,[-.497,.296,s*(.415+.088*i)],[-.725,.494,s*(.415+.088*i)],.05);
 }
 let hatch=part('hatch','pilot',[0,1.724,0],false,mount);
 for(let z of heavy||aa?[-.455,.46]:[.241]){
   let y=top-(ifv?.13:.028);
   ring(hatch,recess,[.082,y-.08,z],.342,.19);
   let lid=hinge(hatch,'hatch',[.389,y+.125,z],'z',-1.24);
   ring(lid,lip,[-.314,0,0],.324,.068);
   tube(lid,iron,[[-.49,.061,0],[-.47,.119,0],[-.193,.119,0],[-.177,.065,0]],.02);
   box(hatch,recess,[.197,.157,.29],[-.255,y+.095,z]);
   box(hatch,lens,[.036,.084,.205],[-.367,y+.106,z])
 }
 let gnu=part('barrel','weapons',[-1.451,.306,0],false,mount),pivot=hinge(gnu,'elevate',[heavy?-1.177:aa?-1.09:-.616,aa?.684:heavy?.355:.303,0],'z',aa?-1.042:-.205);
 box(pivot,recess,[.583,aa?.898:.459,aa?1.36:.549],[-.038,0,0]);
 let length=heavy?4.862:aa?2.16:2.42,R=heavy?.106:.049;
 for(let [y,z] of aa?[[.225,.49],[-.225,.49],[.225,-.49],[-.225,-.49]]:[[0,0]]){
   let p=group(pivot,[0,y,z]);f.recoil??=[];f.recoil.push(p);
   rod(p,paint,[0,0,0],[-length,0,0],R*1.46,R,28,true);
   for(let r of [.094,.121,.19,.207,.39,.53,.59,.63,.74,.91,.978])rod(p,recess,[-length*r,0,0],[-length*r-.028,0,0],R*(1.6-.41*r),R*(1.6-.41*r));
   if(heavy)rod(p,lip,[-2.26,0,0],[-2.916,0,0],.161,.171,32);
   rod(p,iron,[-length+.11,0,0],[-length-.047,0,0],R*1.18,R*1.13,30,true);
   rod(p,dark,[-length+.013,0,0],[-length-.038,0,0],R*.988,R*.988,30)
 }
 if(!aa){
   rod(hatch,iron,[.18,top+.051,-.41],[.18,top+.49,-.41],.041);
   box(hatch,iron,[.66,.111,.117],[-.059,top+.483,-.41]);
   rod(hatch,dark,[-.37,top+.499,-.41],[-1.42,top+.495,-.41],.029);
   box(hatch,recess,[.186,.218,.193],[.117,top+.481,-.55])
 }
 tube(turret,iron,[[.329,.31,.361],[.387,.943,.407],[.451,1.481,.42],[.584,2.283,.463]],.011);
 const rack=part('rack','weapons',[.4,.487,-1.444]),crew=part('people','pilot',[-.031,1.55,0]);
 if(heavy){
   f.carousel=rack;f.slotAngle=2*pi/(ural?22:28);
   ring(rack,iron,[0,.51,0],.875,.099);
   ring(rack,lip,[0,.588,0],.209,.151);
   for(let j=0;j<(ural?22:28);j++){
     let a=j*2*pi/(ural?22:28),b=group(rack);b.rotation.y=a;
     rod(b,0x927459,[.362,.659,0],[.839,.659,0],.061);
     const brass=j===0?0xc68a44:0x9b8654;
     if(ural)rod(b,brass,[.362,.795,0],[.843,.795,0],.064);
     else rod(b,brass,[.85,.678,0],[.85,1.079,0],.064);
     box(b,j===0?0xba4427:lip,[.494,.043,.018],[.566,.595,.079]);
     rod(b,iron,[.757,.659,0],[.811,.659,0],.065);
     rod(b,lip,[.211,.659,0],[.377,.659,0],.01,.058);
   }
 }else for(let s of [-1,1])box(rack,0x7b6842,[1, .41,.288],[.291,.834,s*.818]);
 for(let [x,z] of [[-1.23,.246],[.11,-.52],[.16,.52],...(aa?[[.819,0]]:[])]){
   let y=x<0?.94:height+.04;
   ball(crew,0x82725b,[.15,.188,.161],[x,y+.312,z]);
   box(crew,0x53513c,[.321,.487,.38],[x,y-.051,z]);
   box(crew,tyre,[.319,.628,.479],[x+.154,y-.124,z])
 }
 return f
}
