const fs=require('fs'),{createCanvas,Path2D,loadImage,GlobalFonts}=require('@napi-rs/canvas')
GlobalFonts.registerFromPath('../../../tools/tt_demo_fonts/Montserrat-700.ttf','Mont')
GlobalFonts.registerFromPath('../../../tools/tt_demo_fonts/Caveat[wght].ttf','Sign')
const path=process.env.CACHE||'/tmp/zv',W=720,H=1280,r=W/540,film=createCanvas(W,H),c=film.getContext('2d')
const ed=fs.readFileSync('edit.txt','utf8').trim().split('\n').map(l=>{let [at,key,text]=l.split('|');return {at:Math.round(+at*80/3),key,text}})
const {sin,cos,PI,abs,pow,floor,min,max}=Math,cl=x=>max(0,min(1,x)),S=(x,a=0,b=1)=>{let z=cl((x-a)/(b-a));return z*z*(3-2*z)},mix=(a,b,x)=>a+(b-a)*x
let seed=1,R=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296),pick=a=>a[floor(R()*a.length)],T,t,u,k,f,n,sec
function push(x=0,y=0,s=1,a=0,h=s){c.save();c.translate(x,y);c.rotate(a);c.scale(s,h)}
function pop(){c.restore()}
function zoom(s,x=270,y=480){c.translate(x,y);c.scale(s,s);c.translate(-x,-y)}
function alpha(a){c.globalAlpha*=cl(a)}
const grad=(g,A)=>{A.forEach((v,i)=>g.addColorStop(i/(A.length-1),v));return g},G=(a,b,...p)=>grad(c.createLinearGradient(0,a,0,b),p),X=(a,b,...p)=>grad(c.createLinearGradient(a,0,b,0),p)
function box(a,x=0,y=0,w=540,h=960,d=0){c.fillStyle=a;if(!d)c.fillRect(x,y,w,h);else{c.beginPath();c.roundRect(x,y,w,h,d);c.fill()}}
function sky(...a){box(G(0,930,...a),-800,-600,2300,2100)}
function el(a,x,y,w,h=w,b=0){c.beginPath();c.ellipse(x,y,w,h,b,0,PI*2);c.fillStyle=a;c.fill()}
function glow(x,y,w,a,h=w){let g=c.createRadialGradient(x,y,0,x,y,w);g.addColorStop(0,a);g.addColorStop(1,a.slice(0,7)+'00');push(x,y,1,0,h/w);box(g,-x-w,-y-w,2*w,2*w);pop()}
// radial color follows the local coordinates
function light(x,y,w,a,h=w){push(x,y,1,0,h/w);glow(0,0,w,a);pop()}
function poly(a,...p){c.beginPath();c.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)c.lineTo(p[i],p[i+1]);c.closePath();c.fillStyle=a;c.fill()}
function line(a,w,...p){c.beginPath();c.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)c.lineTo(p[i],p[i+1]);c.strokeStyle=a;c.lineWidth=w;c.stroke()}
function curve(a,p,w){let q=new Path2D(p);if(w){c.strokeStyle=a;c.lineWidth=w;c.stroke(q)}else{c.fillStyle=a;c.fill(q)}}
function label(v,x,y,z,a='#ffefd7',align='center',font='Mont',width=1000){c.font=z+'px '+font;c.textAlign=align;c.fillStyle=a;c.fillText(v,x,y,width)}
const ink='#101725',suit='#192539',gold='#ffd38b',white='#fffcf2',skin='#de9568'
function rim(x,y,s,a=gold){light(x,y,s,a+'47');light(x,y,s*.32,a+'bd');el(white,x,y,s*.065,s*.028)}
function dots(b=0){seed=440;for(let i=0;i<60;i++){let x=R()*780-120+35*sin(T*.52+i),y=R()*740-20,s=3+R()*12;el(pick(['#ffdca839','#eef5fa22','#ff9e441d']),x,y,s);if(i%6===1)light(x,y,s*4,'#ffa6482c')}}
function city(day=false,shift=0){
 seed=18;sky(...(day?['#334b6a','#99b1bc','#ffdfb4','#555976']:['#0b1329','#243755','#b57969','#3d465d']))
 light(405-shift,385,300,day?'#ffd69aa9':'#ffb27059')
 for(let j=0;j<3;j++){push(-shift*(.2+j*.25),0);for(let x=-270;x<850;){
 let w=18+R()*48,y=495-j*8+R()*152;box(['#758397','#51637d','#293c57'][j],x,y,w,600);box('#151c342f',x,y,w*.25,600);if(R()<.25)line('#3e5069',1,x+6,y,x+6,y-29)
 for(let b=0;b<10;b++)for(let d=0;d<4;d++)if(R()<.35)box(pick(['#ffcc7c','#ffe1b8','#d0edff','#b3dcfc'])+(day?'55':'ba'),x+3+d*w/4,y+6+b*11,3,4)
 x+=w+2}pop()}
 push(155-shift*.82,526,1.08)
 for(let [x,w,h,l] of [[-125,67,167,-12],[88,70,285,-29],[145,58,224,28],[-35,83,322,24],[38,54,208,19],[-86,48,236,14],[102,57,132,-20]]){
 push(x,0);let q=new Path2D('M0 80L0 '+(-h)+'L'+w+' '+(-h+l)+'V80Z');c.save();c.clip(q);box(X(0,w,'#1d334a','#456889',day?'#90b4c0':'#435c7a','#182338'),0,-420,w,540)
 for(let i=-400;i<100;i+=7){line('#131d34ad',1.8,0,i,w,i+l*.3);if(R()>.48)line(day?'#ffeac961':'#ffca80c8',2,5,i+3,w*.42,i+3+l*.12)}
 for(let i=0;i<w;i+=7)line('#c9e6ed69',.9,i,-400,i,100)
 poly('#09182c77',0,-400,w*.65,-400,w*.25,0,0,0);c.restore();line('#ffdfaa91',1,0,-h,w,-h+l,w,40);el('#ff6046',w-2,-h+l-2,1.7);pop()}
 pop();box(G(510,740,'#20304400',day?'#5c6878':'#162339'),-200,510,990,700)
}
function windows(day,dx=0){
 city(day,dx*.14);push(dx,0)
 for(let x=-600;x<1050;x+=167){box(X(x,x+15,'#152033','#465772','#152135'),x,-80,17,850);line('#b9dcf9aa',1,x+16,-30,x+16,720);poly('#fff3cf13',x+16,390,x+16,260,x+164,67,x+164,199)}
 for(let y of [142,594,631])box('#1e2c43',-700,y,2000,9);pop()
 box(G(648,1000,'#1a283c','#556677','#0a1527'),-300,648,1200,470)
 for(let i=-5;i<6;i++)poly('#ccd7e21c',i*133+dx,650,i*133+dx+116,650,i*237+dx*2+105,1030,i*237+dx*2-97,1030)
}
function rain(q=1){seed=217;for(let i=0;i<300*q;i++){let y=(R()*1170+T*(350+R()*340))%1170-90,x=(R()*830-.19*y)%830;line('#ddeeff40',R()*1.7,x,y,x-5,y+22)}}
function desk(y=588){box(G(y,y+320,'#654437','#402c2c','#131421'),-380,y,1500,800);seed=72;for(let i=0;i<90;i++){let x=R()*850-170,h=y+R()*420;line('#d6a17714',R()*2,x,h,x+R()*220,h)}light(325,y+29,239,'#ffa95055',53)}
function chair(x,y,z){push(x,y,z);light(0,299,163,'#090e1ddb',24);line('#6e7382',12,0,201,0,285);for(let s of [-1,1])line('#515566',10,0,274,s*81,289,s*81,299)
 box(X(-103,110,'#635753','#2a2a32','#101420','#3b3a43'),-108,-155,216,342,36);box(G(-151,137,'#414450','#191b27','#11141e'),-87,-146,174,300,26)
 for(let i=-95;i<135;i+=37){line('#101322aa',3,-80,i,0,i+4,80,i);line('#ffffff1c',1,-79,i+2,0,i+6,80,i+2)}
 box(ink,-125,142,250,57,16);for(let s of [-1,1]){line('#a7a5a2',7,99*s,180,s*132,73);box('#292833',s*122-22,53,44,32,12)}pop()}
function arm(x,y,ex,ey,hx,hy,w,col=suit){line('#0f1829',w+3,x,y,ex,ey,hx,hy);line(col,w,x,y,ex,ey,hx,hy);line('#8294aa69',2,x-w*.43,y,ex-w*.42,ey,hx-w*.38,hy);line('#e6dfd6',w*.83,hx,hy,hx+(hx-ex)*.09,hy+(hy-ey)*.09)}
function hand(x,y,z,a=0,b=1){push(x,y,z,a,z*b);curve(G(-24,34,'#ffd3a0','#dfa077','#a75543'),'M-21 -10 Q-22 -23 -12 -24 L16 -26 Q32 -20 36 2 L21 20 Q0 26 -18 13Z')
 for(let i=0;i<4;i++){let xx=16+i*1.15,yy=-21+i*10;box(G(yy,yy+11,'#ffd4a5','#c57c5a'),xx,yy,[33,37,32,24][i],10,5);line('#a56a4c',.75,xx+14,yy+3,xx+14,yy+6)}
 curve('#e7a176','M-12 -14Q1 -29 17 -30L37 -30Q44 -24 36 -20L19 -15L7 0Z');pop()}
function head(x,y,z,who='max',angle=0,flip=1,smile=0,back=false){
 push(x,y,z*flip,angle,z);let dark=who==='misha',boss=who==='boss',hair=boss?'#b8b2a7':who==='vad'?'#dca05b':'#231e27'
 if(back){box('#a96148',-15,9,30,27,6);el('#c58157',-25,0,5,10);el('#b37652',24,0,5,9);curve(X(-28,26,who==='max'?'#57392f':hair,hair,'#211d26'),'M-23 5Q-39 -43 -8 -44Q25 -50 28 -21L23 10L13 19L-14 17Z');if(who==='max'){curve('#a57148','M-25 -14Q-23 -43 4 -44Q-20 -36 -25 -14');curve('#6b4c37','M-19 -16 Q-7 -40 16 -37',1.2);curve('#130f1b7a','M-22 -4 Q-4 4 25 -11L22 7L13 19L-14 17Z')}pop();return}
 box('#ac6049',-19,4,30,36,6)
 curve(X(-32,35,'#774447','#c57953','#ffcd91'),'M-25 2Q-39 -44 -5 -47Q25 -50 29 -26L30 -11L37 -1L31 2L29 14L21 23Q12 25 -10 14Z')
 poly('#763e424f',-16,-18,5,-27,13,-15,9,-2,18,11,22,22,-14,12)
 if(!dark){curve(hair,'M-27 4L-34 -21Q-38 -52 -11 -52Q6 -58 31 -43L35 -34L23 -28Q3 -29 -5 -13L-8 -1L-14 -6L-19 10Z')
 curve(boss?'#e6d9bb':'#62443a','M-28 -27Q-20 -55 18 -44Q-9 -44 -28 -27')
 if(who==='gar')for(let i=0;i<26;i++)el(i%3?'#392931':'#493137',-4+28*cos(i*.75),-31+18*sin(i*.75),9+2*sin(i))}
 el('#cd805d',-14,-2,6,9,-.35);line('#934e3b',1.7,-16,-4,-12,-6,-12,1)
 curve('#42272a','M10 -16Q17 -21 29 -17L29 -14L10 -13Z')
 curve('#fff2d6','M13 -9Q19 -14 28 -10Q23 -5 13 -9');el('#281e27',23,-10,2.7);line('#68423e',1,14,-10,23,-12,28,-10)
 line('#904535',1.4,28,-8,34,-1,29,0);line('#652f2f',1.7,14,7-4*smile,21,8,29,7)
 if(smile>.45)poly('#ffead9',17,6,28,8,23,10)
 if(dark){poly('#48283385',-9,1,10,12,28,11,24,21,17,24,-6,15);line('#4c3636',3,6,-14,33,-13,30,-5,13,-5,9,-14,-13,-10)}
 pop()
}
function man(x,y,z,who='max',a=0,flip=1,smile=0,back=false){
 push(x,y,z*flip,a,z);let dark=who==='misha'
 curve(X(-65,58,'#384a61',dark?'#151521':'#24354e','#101623'),'M-58 168L-62 56Q-63 31 -18 25L14 23Q55 32 54 68L64 172Z')
 if(!back&&!dark){poly('#eee9dd',-15,24,19,21,29,112);poly('#733a45',8,44,19,40,28,102);poly('#445069',-16,25,-40,48,-24,52,-36,56,28,130);line('#8992a255',1,-16,27,26,125)}
 head(0,0,1,who,.04*sin(4*T),1,smile,back);if(dark)box('#101522',-26,21,50,21,6)
 if(back)line('#c3c6c5',5,-20,26,19,26);pop()}
function glass(x,y,z){push(x,y,z);light(0,6,66,'#050a19ba',10);poly('#bdcacf33',-24,-71,24,-71,21,0,-21,0);box(G(-32,-2,'#ffb544','#833a1e'),-20,-32,41,29);for(let i=0;i<3;i++){push(-16+i*10,-39+i*6,1,i*.33);box('#ffeab886',0,0,16,14,3);pop()}line('#fff2cc9c',2,-24,-70,-20,0,21,0,24,-70,-24,-70);line('#fffefd',3,-20,-64,-18,-29);el('#f3d9b670',0,-2,21,3);pop()}
function cabin(morning=false){
 sky('#090f20','#43516a','#13182b');city(morning,T*6%80);if(!morning){dots();rain()}
 box('#121c32a4',-100,-100,800,1100)
 for(let i=0;i<3;i++){let x=i*280-134;box(X(x,x+267,'#080e1a','#2e3749','#111527'),x,410,266,491,34);box(G(281,454,'#636174','#293445','#0e1828'),x+21,284,225,171,29);line('#bba19d60',1,x+32,440,x+32,310,x+233,310,x+233,440);for(let n=0;n<6;n++)line('#04091948',3,x+40+n*34,494,x+40+n*34,818)}
 box(G(700,952,'#101625','#314059','#151728'),-140,708,960,488,50);light(400,464,372,'#ffb35a45')
}
function bills(x,y,z,a){push(x,y,z,a);box('#908d70',0,4,126,78,4);for(let i=0;i<10;i++)line('#d1cbae',1,1,63+i*2,124,63+i*2);box('#dddabf',0,0,126,62,2);box('#58816f',4,4,118,54);box('#cfd6bb',6,6,114,50);el('#618679',61,30,18,23);el('#a6ae91',61,28,12,16);label('100',100,52,15,'#426658');label('100',19,19,11,'#42665a');box('#efdfaa',34,0,21,81);box('#948974',34,62,21,19);line('#bd825a',2,43,0,43,60);pop()}
function bag(x,y,z,h=0,grab=0,closed=false){
 push(x,y,z,-.075);light(0,142,320,'#020613ed',71)
 const leather=X(-230,230,'#241820','#654036','#432c2e','#291d25','#714335')
 box(leather,-222,-115,444,270,61)
 curve('#120f18','M-212 -68 Q-183 -160 182 -118 L218 -30 Q25 83 -207 -15Z')
 if(!closed)for(let i=0;i<3;i++)for(let j=0;j<3;j++)bills(-176+119*j+i*3,-116+i*41,.96,-.13+.14*j)
 curve(leather,'M-218 -55 Q-53 34 204 -60 Q238 -30 218 109 Q211 154 175 161 L-178 154 Q-244 142 -218 -55')
 for(let i of [1,9,142])curve(i===9?'#b98c65':'#89583f','M-212 '+(i-51)+' Q-32 '+(i+32)+' 208 '+(i-53),i===9?2:4)
 for(let s of [-1,1]){box('#211620',s*116-18,-18,36,173,5);box('#644032',s*116-14,-19,28,175,4);line('#cfa477',1,s*116-10,-14,s*116-10,149);box('#c9985c',s*116-15,-22,30,25,5);box('#3d2525',s*116-11,-18,22,17,3);el('#edba73',s*116,26,4)}
 box('#2c1b22',-40,41,80,32,5);line('#cba06c',2,-22,56,22,56)
 let yy=52-h*198;let q='M-116 -19 C-95 '+yy+' -29 '+yy+' 0 '+yy+' S100 '+yy+' 116 -19'
 curve('#100d15',q,24);curve('#714231',q,18);curve('#b47950',q,2)
 if(grab>0){push(390*(1-grab),-56*(1-grab));arm(425,-416,213,-220,36,yy-35,91);hand(30,yy-23,1.66,2.52,-1);for(let i=0;i<4;i++){let a=-32+19*i;box(G(yy-18,yy+22,'#ffcf94','#bb7051'),a,yy-16,18,42-i*2,8);line('#945039',1,a+4,yy+7,a+13,yy+6)}pop()}
 pop()
}
function phone(name,subtitle,x,y,z,a=0){
 push(x,y,z,a);light(0,35,239,'#050818af',349);arm(-46,471,-83,296,-98,126,139)
 box('#ba6a4d',-148,-58,282,296,73);for(let i=0;i<4;i++)box('#da9067',80,-107+55*i,66,47,22)
 box(X(-120,120,'#807f82','#dee1da','#6d798c'),-119,-232,238,467,31);box('#0b101b',-115,-229,230,460,28);box(G(-184,188,'#384e6a','#1a2e42','#0e1825'),-106,-186,212,372,5);box('#374158',-21,-207,42,5,3);el('#30343d',0,208,15)
 label(name,0,-94,32,white,'center','Mont',189);label(subtitle,0,-61,13,'#c7d7e3')
 for(let j=0;j<29;j++){let v=(.24+.76*abs(sin(j*.7+11*T)))*sin(PI*j/29)*26;line('#80c2cd',2,-84+j*6,14-v,-84+j*6,14+v)}
 el('#cc594e',0,128,26);curve(white,'M-15 128Q0 115 15 128 L11 135L6 131L7 127L-7 127L-6 131L-11 135Z')
 poly('#ffffff0c',-106,-185,104,-185,105,-120,-106,99)
 push(-137,116,1,-.28);box(G(-121,50,'#f3bb8c','#ac5d45'),-5,-116,45,177,22);box('#f8c49b',3,-108,24,32,10);line('#965841',1,4,-47,30,-44);pop();pop()
}
function logo(x,y,z,col=gold){push(x,y,z);line(col,2,-54,4,-34,-21,0,17,34,-21,54,4);line(col,2,-42,7,-34,-4,0,31,34,-4,42,7);label('V O O D O O',0,56,16,col);pop()}
function crowd(y,count,start=0){
 seed=642;for(let i=0;i<count;i++){let x=-145+R()*840+start,h=y+R()*177+6*sin(5*T+i),z=.42+(h-y)/181;push(x,h,z,.075*sin(i+T*3));let a=pick(['#101424','#1b1b32','#23172a','#131528']);el(a,0,-18,18,24);box(a,-30,0,60,365,22);if(i%4===0)line(a,12,18,20,43,-26,45+12*sin(T*6+i),-68);curve('#ef995852','M-17 -21Q-13 -50 9 -38',2);pop()}}
function club(shift=0,bare=false){
 push(shift,0);seed=19;sky(...(bare?['#131825','#455365','#131829']:['#170f25','#43233c','#100f22']))
 box(G(581,965,bare?'#58616c':'#42213a','#101326'),-950,581,2350,600)
 for(let i=-9;i<10;i++){let x=i*107+270;line('#13152984',2,x,583,270+i*370,990);line('#171422',8,x,261,270+i*412,-22)}
 for(let j=1;j<8;j++)line('#16192957',2,-860,580+j*j*8,1450,580+j*j*8)
 for(let i=-8;i<=8;i++){let x=i*110+270;box(bare?'#525a62':'#261628',x,269,107,311)
 if(bare){for(let j=0;j<65;j++)el('#111d2617',x+R()*108,270+R()*309,R()*5,R()*9);line('#22293c',1,x,429,x+110,429)}
 else {box('#fd9359',x+8,302,2,263);light(x+8,435,56,'#ff804749',201);for(let b=0;b<8;b++){box('#ac613755',x+19,486+b*8,86,3)}}}
 for(let i=-5;i<6;i++){let x=270+i*205;box(X(x,x+34,'#161522','#353045','#1a1b29'),x,0,34,214);line('#141624',3,x+17,205,x+17,286);if(!bare){let end=x+210*sin(T*2+i);poly(G(279,692,'#ffca935a','#ff965300'),x+14,280,x+23,280,end+155,682,end-155,682);rim(x+17,280,86);light(end,669,154,'#ff835c65',32)}}
 if(!bare){
 box('#161627',143,318,254,153,6);logo(270,380,1.22);light(270,392,142,'#ffa74548')
 el('#0b0c1a',270,696,321,58);box(X(25,510,'#27192b','#995239','#4c2231'),23,521,494,131);el('#5e2836',270,647,247,60)
 for(let j=0;j<38;j++){let a=PI*j/37;line('#ffbb7477',3,270+243*cos(a),526+54*sin(a),270+243*cos(a),644+56*sin(a))}
 for(let i=0;i<4;i++)el(['#f19d57','#512933','#fbc681','#28172c'][i],270,533-i*4,252-i*8,64-i*4)
 for(let j=0;j<22;j++){let x=168+j*10;box(pick(['#665356','#ecaa64','#865457']),x,469+R()*17,7,37,2);box('#ffdeae',x+2,468,3,11)}
 light(260,598,226,'#ff844d50',49);crowd(547,31);dots()
 }else{
 light(271,372,163,'#ccccbe40',324);line(ink,4,279,0,281,265);el('#efdbab',281,271,6,10);rim(280,268,85)
 for(let i=0;i<3;i++)line(ink,4,-360,320+i*14,71,320+i*14,71,545)
 light(262,727,179,'#050b168a',44)
 let w=(t*1.35)%1;el('#acc7de',273,301+w*w*339,2,6)
 poly(X(212,323,'#181f2b','#878f92','#344255'),210,632,322,632,307,722,224,722);el('#bbbbae',266,632,57,15);el('#1d2c37',266,633,54,12)
 let a=w*46;el('#94acba88',270,634,a,a*.17);el('#223240',270,634,a*.93,a*.145)
 curve('#152234','M212 642Q262 743 319 642',3)
 }
 pop()
}
function plan(x,y,z,a=0){
 push(x,y,z,a);box('#0a0c1b9f',-218,-148,458,323,8);box('#eee2be',-229,-162,458,320,4);box('#1c3748',-221,-154,442,303)
 for(let i=-210;i<220;i+=15)line('#c6eee426',1,i,-152,i,146)
 for(let i=-147;i<151;i+=15)line('#c6eee426',1,-219,i,219,i)
 logo(147,-79,.78)
 push(-52,-1,.86);for(let w of [120,97,47,30]){el('#9ebbb7',0,0,w);el('#1c3748',0,0,w-2)}
 for(let j=0;j<14;j++){push(0,0,1,j*.449);box('#bbd2c5',-16,-89,32,16);box('#224150',-14,-87,28,12);el('#d3e2d3',0,-60,7);pop()}
 pop();line('#abbebb',2,70,-12,193,-12);label('МОСКВА',131,14,13,'#cedecc');label('01   /   12',145,118,12,'#cee5cc');pop()
}
function note(v,y,size=64){light(268,y-24,320,'#040917ed',93);label(v,267,y+4,size,ink,'center','Mont',490);label(v,267,y,size,white,'center','Mont',490)}
function party(restaurant=false){
 sky('#120f22','#4a2935','#22192a');windows(false,30*sin(t*.4));box('#1c10257c',-280,0,1100,790)
 for(let j=0;j<6;j++){let x=-70+j*152-22*u,y=180+j%3*60;line('#120d1b',3,x,-90,x,y);poly('#201b2a',x-24,y-36,x+24,y-36,x+62,y,x-62,y);el('#ffcd8b',x,y,61,6);light(x,y,121,'#ffc07588');poly(G(y,686,'#fcaf681e','#fc985200'),x-44,y,x+44,y,x+187,675,x-187,675)}
 crowd(479,22);dots()
 if(restaurant){box('#43202a',-70,536,780,198,28);for(let j=0;j<21;j++)line('#1a1324',3,j*31,545,j*31,697)}
}
function partyShot(){
 party();let b=S(u,.17,.42)-S(u,.59,.79)
 man(282-34*u,399,1.72,'max',-.08,-1,b)
 arm(349,481,384,639,305,602,56);hand(300,600,1.05,3.3);glass(260,607,1);desk(655);glass(464,779,2.1)
 push(-30+50*u,592-87*S(u,.07,.45),1.25,-.13);box('#090d19',-50,-34,172,105,14);box('#192238',8,-70,67,48,5);box('#dfd9c9',14,-65,56,25);el('#32303a',98,17,44);el('#060f1f',100,18,34);el('#313b55',109,11,14);pop();light(42,453,274,'#f2ffff'+(floor(255*b)).toString(16).padStart(2,'0'))
}
function meetingDinner(){party(true);man(334+10*sin(T*2),400,1.48,'misha',-.09,-1)
 let a=sin(T*4);arm(383,475,438,586,337,568+13*a,52,'#1c1d2a');hand(326,566+13*a,-.99,.23,1)
 desk(618);glass(105-u*26,713,1.34);glass(443,685,1);plan(270-26*u,819-123*S(u,.44,.92),.73,-.24)
 arm(274,474,216,576,185,603-48*a,44,'#191a28');hand(173,601-48*a,-1.02,.16+a*.5);box('#0b0e1e85',-135,750,169,311,55)
}
