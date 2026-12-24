type Beat = [number,string,string,string,string]
const find = <T extends HTMLElement>(id:string):T => document.getElementById(id) as T
const beats:Beat[] = JSON.parse(find("data").textContent!)
const v=find<HTMLVideoElement>("film")
const nav=find("rail")
let i=0,repeat=false,follow=true
function clock(t:number):string{
 const pad=(n:number)=>String(Math.floor(n)).padStart(2,"0")
 return pad(t/60)+":"+pad(t%60)+"."+Math.floor(t*10+.00001)%10
}
function end(j:number){return beats[j+1]?.[0]??4012/30}
function show(next:number, scroll=false){
 i=next
 const [start,category,title,notice,action]=beats[i]
 find("counter").textContent=String(i+1).padStart(2,'0')+" / "+beats.length+"    ·    "+category
 find("topic").textContent=title
 find("where").textContent=clock(start)+" — "+clock(end(i))
 find("notice").textContent=notice
 find("action").textContent=action
 find<HTMLButtonElement>("prev").disabled=i===0
 find<HTMLButtonElement>("next").disabled=i===beats.length-1
 nav.querySelector(".live")?.classList.remove("live")
 const link=nav.children[i] as HTMLElement
 link.classList.add("live")
 if(scroll)nav.scrollTop=link.offsetTop-nav.clientHeight/2+link.clientHeight/2
}
function choose(next:number,play=false){
 show(Math.max(0,Math.min(next,beats.length-1)),true)
 v.currentTime=beats[i][0]+.001
 if(play)void v.play()
}
beats.forEach(([t,,title],idx)=>{
 const b=document.createElement("button")
 const time=document.createElement("time")
 time.textContent=clock(t)
 b.append(time,title)
 b.onclick=()=>choose(idx)
 nav.appendChild(b)
})
const el=find<HTMLButtonElement>("repeat")
el.onclick=()=>{
 repeat=!repeat;el.setAttribute('aria-pressed',String(repeat))
 if(repeat)choose(i,true)
}
find("prev").onclick=()=>choose(i-1)
find("next").onclick=()=>choose(i+1)
find("reset").onclick=()=>choose(i,true)
find<HTMLSelectElement>("speed").onchange=e=>v.playbackRate=Number((e.target as HTMLSelectElement).value)
function step(d:number){
 v.pause()
 if(repeat){repeat=false;el.setAttribute('aria-pressed','false')}
 v.currentTime=Math.max(.001,Math.min(4011/30+.001,(Math.floor(v.currentTime*30+.001)+d)/30+.001))
}
find("back").onclick=()=>step(-1)
find("fwd").onclick=()=>step(1)
document.querySelectorAll<HTMLButtonElement>("[data-jump]").forEach(b=>b.onclick=()=>{
 const t=Number(b.dataset.jump)
 v.pause(); show(Math.max(0,beats.filter(([k])=>k<=t).length-1),true)
 v.currentTime=t+.001;find("player").scrollIntoView({block:'start'})
})
nav.onmouseenter=()=>follow=false
nav.onmouseleave=()=>follow=true
function sync(){
 const t=v.currentTime
 if(!v.seeking){
  if(repeat&&!v.paused&&t>=end(i)-.012){v.currentTime=beats[i][0]+.001}
  else{
   const next=Math.max(0,beats.filter(([k])=>k<=t+.0001).length-1)
   if(i!==next)show(next,follow)
  }
  const label=clock(t)+"   /   "+Math.min(4011,Math.floor(t*30+.0001))
  if(find("now").textContent!==label)find("now").textContent=label
 }
 requestAnimationFrame(sync)
}
v.onended=()=>{if(repeat)choose(i,true)}
show(0);sync()

const pair = find<HTMLVideoElement>("pair")
function pose(frame:number){
 pair.pause()
 pair.currentTime=(Math.max(0,Math.min(frame,273))+.03)/30
}
document.querySelectorAll<HTMLButtonElement>("[data-pair]").forEach(b=>b.onclick=()=>{
 pose(Number(b.dataset.pair))
 if(innerWidth<681)pair.scrollIntoView({block:"center"})
})
find("pairBack").onclick=()=>pose(Math.floor(pair.currentTime*30)-1)
find("pairNext").onclick=()=>pose(Math.floor(pair.currentTime*30)+1)
find("slow").onclick=()=>{
 pair.playbackRate=pair.playbackRate===1 ? 0.25 : 1
 find("slow").setAttribute("aria-pressed",String(pair.playbackRate<1))
}
pair.ontimeupdate=()=>find("pairNow").textContent=clock(pair.currentTime)+" / "+Math.min(273,Math.floor(pair.currentTime*30))
const players = document.querySelectorAll<HTMLVideoElement>('video')
players.forEach(x=>x.onplay=()=>players.forEach(y=>{if(x!==y)y.pause()}))
