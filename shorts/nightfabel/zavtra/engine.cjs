function stamp(frame){let time=Math.round(frame*1000/30);return new Date(time).toISOString().slice(11,23).replace('.',',')}
let caps=[],srt=''
for(let i=0;i<ed.length-1;i++){
 let {at,key,text}=ed[i],end=ed[i+1].at
 if(!text)continue
 let chunks=text.replace(/\[.*?\]\s*/g,'').split(' / '),bounds=chunks.map(x=>Math.max(14,x.length)**.76)
 if(key==='window')bounds=[.83,1.57]
 let offset=0,len=bounds.reduce((a,b)=>a+b)
 for(let j=0;j<chunks.length;j++){
  let a=at+Math.round((end-at)*offset/len);offset+=bounds[j];let b=at+Math.round((end-at)*offset/len)
  let v=chunks[j].replaceAll('сука','с**а');caps.push({a,b,v});srt+=caps.length+'\n'+stamp(a)+' --> '+stamp(b)+'\n'+v+'\n\n'
 }
}
if(!process.env.PREVIEW)fs.writeFileSync('Zavtra-RU.srt',srt.trimEnd()+'\n')
function subtitle(){
 let cap=caps.find(v=>n>=v.a&&n<v.b);if(!cap)return
 let v=cap.v.toUpperCase().replace(/^— /,'').replace(/[.,]$/,'').replace('ТРИСТА ТЫСЯЧ ДОЛЛАРОВ','300 000 $').replace('ШЕСТЬСОТ ТЫСЯЧ ДОЛЛАРОВ','600 000 $').replace('ДВАДЦАТЬ ЧЕТЫРЕ МИЛЛИОНА ЕВРО','24 000 000 €').replace('ДВЕ ТЫСЯЧИ ДВЕНАДЦАТЫЙ ГОД','2012 ГОД')
 let z=v.length<12?44:v.length>40?27:31
 c.font=z+'px Mont'
 let lines=[v],best=1e6
 if(c.measureText(v).width>443){let w=v.split(' ');for(let i=1;i<w.length;i++){let p=[w.slice(0,i).join(' '),w.slice(i).join(' ')],l=Math.max(...p.map(v=>c.measureText(v).width));if(l<best){best=l;lines=p}}}
 push(254,726+(1-S(n-cap.a,0,4))*6);light(0,-12,358,'#05091aea',100);c.textAlign='center';c.lineWidth=7;c.strokeStyle='#080e1bee'
 lines.forEach((v,j)=>{let h=(j-lines.length+1)*(z+5);c.strokeText(v,0,h,454);c.fillStyle=/МАКС!|ТРИСТА|300 000|600 000|ЗАВТРА|ВЛАДЕЛЬЦЫ|24 000|ВСЕГО|ТВОЙ$/.test(v)?gold:white;c.fillText(v,0,h,454)});pop()
}
const grain=createCanvas(768,1350),gc=grain.getContext('2d'),d=gc.createImageData(768,1350)
for(let i=0;i<d.data.length;i+=4){let v=R()*255;d.data.set([v,v,v,255],i)}gc.putImageData(d,0,0)
async function master(id,index){let a=await loadImage(path+'/'+id+'/'+Math.round(index)+'.jpg');c.drawImage(a,0,0,540,960)}
async function draw(idx,at){
 let sc=ed[idx];k=sc.key;n=at;T=n/30;f=n-sc.at;sec=(ed[idx+1].at-sc.at)/30;t=f/30;u=f/(30*sec);seed=502
 c.setTransform(r,0,0,r,0,0);c.lineJoin='round';c.lineCap='round';box('#101623')
 push();await scene();pop()
 box(G(0,200,'#0508194a','#05081900'),0,0,540,200);box(G(628,965,'#03071300','#0307138a'),0,628,540,344)
 box(X(0,540,'#0509263d','#08072700','#08072700','#08072700','#070c2833'))
 push();alpha(.046);c.drawImage(grain,-(n*17%44)/r,-(n*29%68)/r,768/r,1350/r);pop()
 if(['town','income','land','bar','dawn'].includes(k)){push();alpha(1-S(f,0,9));box('#ffebce');pop()}
 if(['folder','estate','reveal','offer','vadcall','fence','meeting','walk','again','mcall','street','hotel','knock','gas'].includes(k)){
 let x=730+1080*S(f,0,8);poly('#0a1020',x-1150,-1,x+50,-1,x-35,970,x-1150,970);box(X(x-62,x,'#0b102100','#0b1021ce'),x-62,0,62,968)}
 // Travel through an obstruction at the end of the preceding shot.
 let next=ed[idx+1].key
 if(['folder','estate','reveal','offer','vadcall','fence','meeting','walk','again','mcall','street','hotel','knock','gas'].includes(next)){
 let x=-190+950*S(n,ed[idx+1].at-8,ed[idx+1].at);poly('#0a1020',x-1150,-1,x+50,-1,x-35,970,x-1150,970)}
 if(!process.env.NO_SUB)subtitle()
}
async function main(){
 let preview=process.env.PREVIEW
 for(let i=0;i<ed.length-1;i++){
 if(i<+process.argv[2]||i>=+process.argv[3])continue
 if(preview){await draw(i,ed[i].at+floor(+preview*(ed[i+1].at-ed[i].at)));fs.writeFileSync(path+'/test/'+String(i).padStart(2,'0')+'.jpg',film.toBuffer('image/jpeg',90));continue}
 console.error(i,ed[i].key)
 for(let j=ed[i].at;j<ed[i+1].at;j++){await draw(i,j);let data=film.data(),p=0;while(p<data.length)p+=fs.writeSync(1,data,p,data.length-p)}
 }}
main().catch(e=>{console.error(e);process.exit(1)})
