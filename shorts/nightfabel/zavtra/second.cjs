function paper(x,y,z,a,kind){
 push(x,y,z,a);box('#120b178a',-176,-236,382,515,5);box(G(-254,255,'#fffef1','#e9dfc9'),-187,-254,374,507)
 let col='#263342',type=kind==='fired'
 label(type?'ДИРЕКТОРУ БАНКА':'КРЕДИТНЫЙ ДОГОВОР',type?71:0,-199,15,col)
 label(type?'ЗАЯВЛЕНИЕ':'«РАЙ МИЛЛИОНЕРОВ»',0,-105,24,col)
 if(type){label('Прошу уволить меня',-141,-47,20,col,'left');label('по собственному желанию.',-141,-15,20,col,'left')}
 else{label('24 000 000 €',0,-52,26,col);seed=65;for(let i=0;i<13;i++)line('#a3a29d',2,-141,-30+i*8,129-80*R(),-30+i*8)}
 line('#595257',1,5,170,155,170);label('ПОДПИСЬ',83,192,10,col)
 if(!type)curve('#334c72','M12 171Q77 43 47 141T77 136Q45 199 92 141Q72 169 147 138L26 181',2)
 pop()
}
function fence(){
 sky('#273951','#c0c6c1','#566675');light(397,379,250,'#ffe6b968');seed=266
 for(let i=0;i<170;i++){let x=R()*780-80,h=385+R()*76;poly('#34455365',x-24,519,x,h,x+23,519)}
 for(let i=-1;i<4;i++){let x=170*i-29*u;box('#434953',x,453,154,130);poly('#232e40',x-4,456,x+36,418,x+158,437,x+159,456);for(let l=0;l<6;l++)box('#1e293a',x+8+l*22,476,14,30)}
 for(let x of [393,431]){box(X(x,x+20,'#514c4c','#785151','#59454b'),x,298,20,161);for(let j=0;j<3;j++)box('#b0a9a0',x,318+j*49,20,18)}
 box(G(562,960,'#56605a','#202834'),-80,562,720,450)
 push(-170-115*u,0)
 for(let i=-25;i<30;i++){let x=i*58;line('#152133c9',2,x,312,x+500,960);line('#1a283aba',2,x,312,x-500,960)}
 for(let x=0;x<990;x+=388){line('#192133',17,x+73,984,x+73,302,x+49,234);line('#55616a',4,x+67,985,x+67,309,x+42,235)}
 for(let j=0;j<3;j++){line(ink,3,-50,306-32*j,1100,306-32*j);for(let i=0;i<25;i++)line(ink,2,i*43,300-32*j,i*43+8,312-32*j)}
 push(517,479,1,-.07);box('#391f22',-183,-87,366,174,6);box('#903e32',-178,-82,356,164,5);box('#d8c398',-171,-76,342,152);box('#85362d',-168,-73,336,146)
 label('ПОЛИГОН',0,1,39,white);label('ПРОХОД ЗАПРЕЩЁН',0,40,20,white);for(let i of [-158,158])for(let j of [-63,63])el('#34292b',i,j,4)
 pop();pop();rain(.38)
}
function officeCrash(){
 windows(true,-53*u);for(let i=0;i<5;i++){
 let x=i*144-43*u,y=501+(i%2)*37-29*S(u,.25+i*.06,.51+i*.06)
 man(x,y,.86,'max',.13*sin(T*6+i),i<2?1:-1,0,u<.29+i*.06)
 box('#132236',x-74,549,133,81,5);line('#49536a',7,x-9,632,x-9,653)}
 desk(651);man(251,386,1.3,'max',-.19,-1,0,true)
 let a=S(u,0,.43)
 arm(191,458,136-32*a,540-66*a,292-278*a,595-193*a,47);hand(292-277*a,598-199*a,1.05,3*a)
 arm(293,454,345,535,383,609,52)
 seed=465
 for(let j=0;j<18;j++){
 let v=cl((u-R()*.23)*1.23),s=R(),x=235+(s-.51)*790*v,y=653-4*v*(1-v)*(136+377*R())+160*v*v
 push(x,y,.35+R()*.75,v*7*(s-.5));box(j%5?'#edeadd':'#70869b',-65,-34,130,68);for(let m=0;m<4;m++)line('#54596655',1,-41,-18+7*m,21+6*m,-18+7*m);pop()}
}
function exitWalk(){
 let phase=T*8.15,dx=-u*365
 windows(true,dx);push(dx,0)
 for(let i=-1;i<=7;i++){let x=i*176;box('#192a41',x,0,20,665);box('#b0c5d42b',x+21,162,152,491);line('#ffffff4a',2,x+19,0,x+19,641);box('#475771',x+18,605,168,56)}
 for(let i=0;i<6;i++)man(18+176*i,517,.69,'max',0,-1,0,true)
 box('#233249',-60,587,1369,81);pop()
 let x=(k==='walk'?143+196*u:242+83*u),y=367-6*abs(sin(phase))
 push(x,y,1.11,-.03)
 light(-9,372,136,'#080e1bb0',17)
 for(let s of [-1,1]){
 let a=s*sin(phase),b=max(0,s*cos(phase)),xx=56*a,yy=355-26*b
 let col=s>0?'#142035':'#293950'
 line(col,32,-8*s,144,21+24*a+22*b,251,xx,yy)
 line('#7183a34f',2,-8*s+12,153,36+24*a+22*b,252,xx+12,yy)
 push(xx,yy,1,b*.34);curve('#0b111c','M-16 -5L12 -7Q22 3 36 4L42 11Q28 18 -17 13Z');line('#614f45',3,-15,13,39,13);pop()}
 let phoneUp=k==='relief'?1:S(u,.7,1)
 man(0,0,1,'max',.04+.04*sin(phase),1,k==='walk'?.93:.52)
 arm(36,58,68,124,111-72*phoneUp,172-164*phoneUp,33)
 hand(111-72*phoneUp,172-164*phoneUp,.68,-1.23)
 push(129-86*phoneUp,141-155*phoneUp,.65,-.27);box('#0c1426',-13,-22,27,64,4);box('#4c6680',-11,-15,20,46);pop()
 // Box held against left hip. Upper arm behind, supporting forearm and fingers in front.
 push(-15,118,1,-.05);box('#6c4938',-57,-41,145,86);box('#bdc6c3',-44,-79,19,64);box('#536d81',-25,-71,24,55);box('#7d4037',5,-84,14,60);box('#fff1d2',41,-61,30,44,4)
 poly('#c2935e',-59,-35,46,-34,46,54,-58,51);poly('#865331',46,-34,91,-43,91,37,46,54);box('#e4b375',-60,-38,107,9)
 box('#53362b',-14,-17,27,6,3);box('#f1d8ac',-38,4,43,22);for(let i=0;i<10;i++)line('#3a3230',i%3?1:2,-33+i*3,9,-33+i*3,21)
 pop();arm(-42,52,-80,139,-20,164,34,'#30445f');hand(-14,166,.79,-.23)
 pop()
 for(let j=0;j<4;j++){let y=175+j*104-u*30;poly('#ffdf9a13',0,y,540,y-175,540,y-135,0,y+38)}
 let xx=620-1100*u;box(X(xx,xx+48,'#182539','#0d1729','#203045'),xx,0,52,983)
 light(526,220,286,'#ffe08785')
}
function queue(){
 sky('#13192b','#384256','#192034');let d=k==='queue'?u:1+u*.36
 zoom(k==='owners'?1.24+u*.23:1+.16*u,249,505)
 push(-75*d,0)
 for(let i=-1;i<6;i++){let x=i*167;box('#212431',x,0,164,620);for(let y of [62,208]){box('#101523',x+22,y,120,108);box(i%2?'#846043':'#374264',x+28,y+4,108,97);line(ink,6,x+84,y,x+84,y+104)}}
 box('#080e1f',46,324,367,363);box('#5a4d48',66,415,327,244);for(let j=0;j<4;j++){box('#172132',73+80*j,428,73,230);box('#455063',77+80*j,445,62,189)}
 logo(223,351,.94);light(214,407,195,'#ffb74f45')
 for(let x of [37,400,630]){rim(x,390,117);light(x,711,87,'#ffce8080',213)}
 pop()
 seed=416
 for(let i=0;i<10;i++){
 let z=.52+i*.123,x=89+i*51-d*(22+13*i)+sin(i+T)*5,y=506+i*8-(i%3)*16+23*sin(4*i)
 man(x,y,z,['max','boss','gar','max','misha','vad','max','boss','gar','max'][i],.03*sin(i+T*3),-1,0,i%3===0||i===5)
 arm(x-27*z,y+55*z,x-48*z,y+130*z,x-75*z,y+111*z,33*z)
 push(x-82*z,y+93*z,z,-.19+.13*sin(T+i));box('#d5c7ac',-34,-45,72,98);logo(0,-11,.41,ink);line('#423d3a',1,-22,21,21,21);hand(29,30,-.46,.22);pop()}
 box(G(663,825,'#11162700','#101322'),0,663,540,360);rain();dots()
}
function hallway(){
 let hotel=k==='hotel',p=hotel?u:k==='door'?.3*u:.3+u*.17
 zoom(1+.36*p,270,440);sky('#15172b','#796050','#332837')
 for(let i=0;i<8;i++){let x=i*80;box('#18162657',x,0,4,702)}
 box(G(702,960,'#51403e','#1b1929'),-30,702,650,379)
 for(let j=-4;j<5;j++)line('#110d1d9e',2,259+j*76,704,259+159*j,979)
 box('#251e23',80,171,367,549);box('#9a7860',88,182,349,529);box('#141725',99,194,327,518)
 if(!hotel){box(G(193,712,'#57738a','#bad0d4','#64758b'),102,192,321,521);for(let i=0;i<6;i++)box('#21324580',114+i*49,189,4,520)
 for(let j=0;j<2;j++){let x=261+j*113+8*cos(T+j);man(x,392+17*j,1.31,'max',.02,j?-1:1,0,true);box('#111c32',x-32,334+j*17,67,28,8);line('#111322',7,x-37,358+j*17,x+37,359+j*17);box('#1a2437',x-64,554,140,159)}
 poly('#e6faff37',120,713,423,713,545,980,148,980)}
 let s=hotel?1-.19*S(u,.6,1):.53-.15*p
 push(99,192,s,0,1);box(X(0,327,'#54392d','#86543c','#4f3027'),0,0,327,521);for(let j=0;j<18;j++)line('#261e213b',2,j*19,0,j*19,520)
 box('#261e27',115,99,94,50,5);label(hotel?'1208':'47',162,134,25,gold);box('#29202a',264,248,32,105,6);line(gold,8,279,299,227,299);pop()
 rim(451,266,135);box('#f8dfb3',447,235,20,64,5);light(447,293,214,'#ffaa5d4c')
}
function second(){
 switch(k){
 case 'fence':fence();break
 case 'files':{desk(-60);zoom(1+.27*u);for(let j=0;j<3;j++){push(211+36*j,485-30*j+750*S(u,.06+j*.28,.39+j*.28),1,-.22+.16*j);box('#907652',-213,-274,427,556,4);box('#ccae7f',-208,-277,414,547,4);box('#f3ecd9',-162,-214,324,89);label(['ЗЕМЕЛЬНЫЙ УЧАСТОК','ЗАСТРОЙЩИК','ПРОЕКТ'][j],0,-162,19,ink);if(j===2){push(0,0,1,-.15);line('#99493c',3,-137,-53,137,-53,137,19,-137,19,-137,-53);label('НЕТ ДАННЫХ',0,-7,31,'#99493c');pop()}pop()}break}
 case 'sign':case 'fired':desk(-25);paper(246,406,k==='sign'?1.12+.40*u:1.04+.24*u,-.15+.09*u,k);break
 case 'meeting':{windows(true,-21*u);chair(281,470,.98);man(294,339,1.55,'gar',-.16,-1);desk(548);glass(86,667,1.35)
 let h=S(u,.06,.82);arm(231,419,143,523,209,545+66*h,53);paper(278,547+h*189,.54+.35*h,.22-.3*h,'fired');hand(214,548+66*h,1.14,.28);light(418,233,193,'#ffd19052');break}
 case 'lift':{sky('#252038','#9d7965','#2a293c');windows(true,0);man(277,350,1.85,'boss',0,-1,1);box(ink,0,641,612,433)
 let p=183*(1-S(u,.27,.87));for(let s of [-1,1]){push(270+s*p,0,s,0,1);box(X(0,364,'#1c2433','#586272','#333f53','#abb6ba','#49566c'),0,0,456,990);line(ink,5,0,0,0,960);line('#ffffff46',2,4,0,4,960);pop()}
 box('#121c2c',0,0,540,224);box('#050d18',187,115,166,64,8);label('▼   32',266,158,29,gold);break}
 case 'break':officeCrash();break
 case 'walk':case 'relief':exitWalk();break
 case 'card':{party();desk(605);glass(115,696,1.46);let h=S(u,0,.68);push(370-127*h,483+13*h,.5+h*.86,.26-.46*h);arm(380,-285,215,-144,113,-32,67);box('#e1b572',-148,-87,295,175,8);box('#152538',-143,-82,285,164,6);logo(-5,-28,1.31);hand(125,-40,-.99,.18);pop();break}
 case 'queue':case 'owners':queue();break
 case 'hotel':case 'door':case 'silence':hallway();break
 case 'take':{windows(false,0);box('#46263989');box('#2b2332',-50,386,638,340,15);box('#dac9ba',6,483,220,110,24);line(gold,5,110,291,110,488);poly('#e8b47d',51,241,165,241,191,325,31,325);rim(110,326,152);man(373,369,1.48,'misha',-.11,-1);desk(602);bag(230-90*S(u,.57,.99),588-125*S(u,.45,.97),.88+.33*u,S(u,.1,.76),1);break}
 default:return finale()
 }}
async function finale(){
 switch(k){
 case 'street':await master('s',139+98*u);break
 case 'gas':await master('a',76+u*52);break
 case 'away':await master('a',128+66*u);break
 case 'mirror':{
 sky('#0c1421','#345070','#131a27');dots();rain();push(252,432,1.05,-.055);box('#080c1a',-227,-164,462,333,72)
 c.save();c.beginPath();c.roundRect(-213,-152,434,301,59);c.clip();c.translate(-242,-408);zoom(.99,236,437)
 await master('reflection',f);box('#7590a426');pop();line('#adb4c04b',2,-161,-143,159,-143);pop();box('#0c1423',0,660,540,435);break}
 case 'night':case 'steer':case 'rage':case 'dawn':{
 let day=k==='dawn',rage=k==='rage';let p=k==='night'?u*.34:k==='steer'?.34+u*.36:.7+u*.3
 if(rage){zoom(1.21+.18*u,280,490);c.translate(4*sin(T*28),5*cos(T*38))}
 city(day,day?u*140:p*163)
 box(day?'#8295ac42':'#121b3099');poly('#142136',203,451,379,451,800,837,-315,837)
 for(let i=0;i<9;i++){
 let h=((i+T*3.1)%9)/9,s=h*h
 for(let l of [-1,1]){let x=288+l*(74+310*s),y=455+s*235
 line('#28314a',3+6*s,x,y,x,438-273*s,x-l*(12+40*s),431-273*s)
 if(!day)rim(x-l*(12+40*s),431-273*s,16+s*92)}
 line('#e1d6b69b',2+s*5,320+s*135,455+235*s,320+s*146,455+260*s)
 }
 if(!day){rain();dots();light(139,505,160,'#ffb46569')}
 poly('#0b1120',-1,-1,541,-1,541,190,375,141,127,141,-1,213)
 poly(ink,0,81,62,152,0,587);poly(ink,540,91,471,141,540,587)
 box('#0b1221',-40,602,620,435,51);box('#313649',-37,584,655,44,21);box(ink,100,554,251,119,51)
 for(let x of [165,278]){el('#475164',x,607,51);el('#0b1220',x,607,48);for(let i=0;i<11;i++){let a=3.6+i*.37;line('#ffebc5',2,x+38*cos(a),607+38*sin(a),x+44*cos(a),607+44*sin(a))}line('#fe6a4e',3,x,607,x+17+sin(T*7)*4,577)}
 push(217,716,1,.05*sin(T*5));el('#0a0f1d',0,0,185);el('#414a58',0,0,177);el('#151d2b',0,0,172)
 for(let s of [-1,1]){let x=s*148,y=-39-43*sin(PI*p)
 arm(228*s,292,x+s*42,109,x,y+34,80);hand(x-2*s,y,1.5,-1.65,s);for(let i=0;i<4;i++)box('#db976f',x-24+i*12,y-38,12,31,5)}
 el('#262e3c',0,0,74);el('#737886',0,0,26);el(ink,0,0,22);pop()
 if(!day){push(490-206*p,329+201*p,3.45,.18+p*.24);head(0,0,1,'max',0,-1,0,true);curve(X(-92,112,'#111722','#253246','#0b1120'),'M-92 173L-79 70Q-70 31 -21 29L15 25Q65 27 88 61L101 177Z');poly('#c5cad3',-30,27,19,23,29,39,-40,34);pop();light(517,412,287,'#ffbb6c3b')}
 else {bag(495,810,.67,0,0,true);light(428,291,262,'#ffe1a6a4')}
 break}
 case 'end':case 'chairend':{
 let e=k==='end',a=e?S(u,0,.54):0
 windows(true,-83);box('#42587254');chair(299,488,1.27);desk(676);bag(65,762,.61,0,0,true)
 push();alpha(.36+a*.64);box('#091122');pop()
 if(e){push();alpha(S(u,.05,.43));label('З А В Т Р А',270,405,48,white);line(gold,2,219-73*u,445,321+73*u,445);label('Макс Андреев  ·  Духless',270,501,23,gold);pop()}
 break}
 default:throw Error(k)
 }}
