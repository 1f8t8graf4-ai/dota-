async function scene(){
 switch(k){
 case 'window':case 'knock':case 'blame':case 'yell':case 'glass':case 'recall':{
 let loud=['blame','yell'].includes(k)
 let i=({window:9,knock:0,blame:17,yell:34,glass:32,recall:10})[k]
 if(loud||k==='glass')zoom((k==='yell'?1.43:1.04)+u*.14,281,320)
 if(k==='recall')zoom(1.16-u*.16)
 c.translate(0,8*Math.exp(-f/4)*sin(f*3))
 await master('a',mix(i,k==='yell'?73:70,u))
 if(k==='glass'||k==='yell'){rain(.37);light(453-u*331,121,205,'#eab18236')}
 break}
 case 'money':case 'cash':case 'strap':case 'drop':case 'stop':{
 let take=['strap','drop','stop'].includes(k),g=k==='strap'?S(u,.01,.58):k==='drop'?1-S(u,.27,.87):take?1:0,h=k==='strap'?S(u,.48,1):k==='drop'?1-S(u,.19,.59):take?1:0
 zoom((take?1.18:1)+.14*u,270,553);c.translate(21-u*48,-32);cabin();bag(283,584,1.03,h,g);light(650-u*825,445,222,'#ffb35a45',602);box(X(-120,51,'#374055','#080f21'),-234+u*46,-125,253,1250,58);break}
 case 'run':await master('a',76+u*118);light(240,650,210,'#ff511c42');break
 case 'town':{zoom(1+.12*u);city(false,u*63);dots();box(G(377,893,'#10192800','#0a1021'),0,377,540,628)
 line(gold,2,63,594,63+414*S(u,.05,.6),594);label('М О С К В А',270,566,49,white);label('2   0   1   2',270,637,25,gold);break}
 case 'party':zoom(1+.095*u);partyShot();break
 case 'income':case 'office':case 'chair':case 'seat':case 'folder':case 'boss':{
 let d=k==='office'?u:k==='income'?u-1:k==='chair'?u+1:2
 zoom(k==='seat'?1+.3*u:k==='boss'?1.48-.2*u:1,260,438)
 windows(true,-d*74)
 if(k==='boss')man(264,366,1.85,'boss',0,-1)
 else chair(k==='income'?540:840-d*288,486,1.09)
 desk(679);glass(411-d*121,754,1.3);box('#151f30',-44,712,250,138,4)
 if(k==='income'){box('#111c32a4',0,0,540,960);label('ГОДОВОЙ ДОХОД',270,360,16,gold);note((Math.round(500*S(u,0,.54)))+' 000 €',450);line(gold,1.5,89,480,451,480)}
 if(k==='office'||k==='chair'){let x=695-d*518;box(X(x,x+46,'#131d30','#58667a','#131d30'),x,-70,46,1230)}
 if(k==='folder'){push(257,1078-S(u,.04,.68)*627,1.13,-.25+.21*u);box('#162c32',-195,-247,390,555,11);box('#253d3e',-179,-241,365,539,7);line('#b99662',1,-165,-218,166,-218,166,272,-165,272,-165,-218);label('РАЙ',0,-62,56,gold);label('МИЛЛИОНЕРОВ',0,-25,27,gold);label('КРЕДИТНОЕ ДЕЛО',0,143,12,gold);hand(-207,128,1.52,-.35);pop()}
 light(491,278,266,'#ffda9d60');break}
 case 'pen':await master('d',u*44);break
 case 'estate':await master('d',46+u*93);if(u>.14&&u<.72){push();alpha(S(u,.14,.23)-S(u,.62,.72));note('24 000 000 €',242,44);pop()}break
 case 'dinner':zoom(1+.12*u);meetingDinner();break
 case 'reveal':case 'dream':case 'bar':case 'seek':case 'empty':{
 let sh=85-165*u;if(k==='dream')zoom(1.81-.81*S(u,0,.84),274,529)
 if(k==='seek')zoom(1.28+.17*sin(T*6))
 if(k==='empty'){
 let x=815-1300*S(u,.01,.55)
 club(sh,true);if(x>0){push();c.beginPath();c.rect(-5,-5,x+4,980);c.clip();club(sh);pop()}
 box(X(x-100,x+100,'#181628','#060a15','#202336'),x-100,-100,200,1300)
 }else club(sh)
 if(k==='seek'){for(let i=0;i<3;i++){let x=778-((u*1910+635*i)%1910);box('#0c101c',x,0,139,980);light(x+62,331,262,'#9774ff73')}}
 if(k==='bar'){man(386-48*u,402,1.71,'max',-.13,-1,1);desk(666);glass(124,749,1.8);glass(374,695,1.36)}
 break}
 case 'blueprint':case 'offer':case 'share':case 'again':case 'same':{
 desk(-100);glass(456,167,1.65);glass(59,779,2.1)
 let s=k==='same'?1.26+u*.44:k==='share'?.79+u*.57:k==='offer'?1.16+.14*u:1+u*.16;plan(260,k==='share'?226+296*S(u):417,s,k==='share'?-.13*u:k==='offer'?.04+.17*u:-.21+.25*u)
 if(k==='blueprint'||k==='share'){let y=524-u*116;arm(720,231,594,338,432,y,99,'#171725');hand(416,y,1.79,2.7)}
 else if(k!=='same'){for(let j=0;j<6;j++){let v=k==='offer'?S(u,.23+j*.07,.57+j*.07):1-S(u,0,.4);bills(85+j*36-530*v,356-j*8,1.42,.03*j-.19)}note(k==='offer'?'− 600 000 $':u<.51?'300 000 $':'+ 300 000 $',596,52)}
 else{light(380,320,118,'#fff6ce53');box('#0d1b32b4',0,0,540,960);logo(260,397,3.2)}
 break}
 case 'vadcall':case 'answer':case 'ring':case 'mcall':case 'later':case 'dial':{
 if(['mcall','later','vadcall'].includes(k))party();else windows(true,-u*37)
 box('#0e172970',-30,-86,680,1190);dots()
 let p=['mcall','later'].includes(k);phone(p?'Миша Вуду':'Вадим',k==='ring'?'Входящий вызов':k==='answer'||k==='later'?'00:03':'Вызов…',277+14*cos(T*3),487+(k==="later"?0:260)*(1-S(u,0,.26))+5*sin(T*5),1.04+.16*u,-.15+.18*u+.016*sin(T*5));break}
 case 'word':case 'sum':{
 club(0);box('#070f20da');if(k==='word'){note('«ВСЕГО»',453,62+10*u);break}
 let m=S(u,.44,.63),b=S(u,.77,1)
 zoom(1+7*b,422,435)
 if(m<1){push();alpha(1-m);note('300 000 $',354+m*88,59);note('+ 300 000 $',551-m*88,56);pop()}
 if(m>0){push();alpha(m);note('$ 600 000',461,72);el('#ffca7b',422,438,21*b,24*b);pop()}break}
 case 'land':await master('d',141-u*93);break
 default:return second()
 }}
