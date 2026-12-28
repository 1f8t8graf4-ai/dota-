n1=fbm(.9,1); n2=fbm(5,11); n3=fbm(28,21,3); say('шум')
paint=ism('paint','steel_p'); base=hx('#4b4f35'); 
mix(base,1.*paint); C*=(1+(n1-.5)*.20+(n2-.5)*.12)[:,None]; mix(hx('#5f6440'),paint*sm(.55,.85,n1)*.30*np.clip(NR[:,2]+.2,0,1))       # выцвело на солнце
mix(hx('#333921'),paint*sm(.58,.80,fbm(2.3,31,3))*.40)
RO[:]=.66+(n2-.5)*.22
# материалы
for k,c,r,me in(('steel','#77736b',.42,.85),('rubber','#26262a',.86,0),('dark','#1d1f1e',.5,.1),('glass','#0e1816',.07,.2),('lamp','#cfd2c8',.12,.2),('track','#40382f',.7,.55)):
    m=ism(k); C[m]=hx(c)*(1+(n2[m]-.5)*.3)[:,None]; RO[m]=r+(n3[m]-.5)*.12*(r>.2); ME[m]=me
st=ism('steel_p'); mix(hx('#4c5138'),st*.7); RO[st]=.5
# сварка по рёбрам корпуса, швы люков
hull=isp('hull','doors'); w=.006
for a in(2.36,6.22): line(isp('hull')&(NR[:,2]>.8),np.abs(x-a),.0045,-.0018,.12)
line(isp('hull')&(np.abs(NR[:,1])>.6)&(z>1.06),np.abs(x-3.95),.0045,-.0018,.12)
# заклёпки крыльев и буртика
f=isp('fender')&(np.abs(NR[:,1])>.7); rivets(f,np.abs(z-1.018),x,.10,.0,.006); rivets(f,np.abs(z-.88),x,.10,.0,.006)
# болты на люках десанта и двигателя
top=(NR[:,2]>.75); e=isp('engine_deck')&top; rivets(e,np.abs(np.abs(y+.18)-.86),x,.16,.0,.009)
# сколы: по кромкам до грунта и металла
ed=1-edge; ch=sm(.03,.16,ed)*sm(.50,.72,n3)*paint; mix(hx('#6d5f4a'),ch*.55); mt=sm(.10,.30,ed)*sm(.62,.80,fbm(45,61,2))*paint; mix(hx('#7d7a72'),mt*.8); setv(ME,.7,mt*.8); setv(RO,.42,mt*.8)
wk=paint*top*isp('troops','hull','driver','commander')*sm(.60,.82,fbm(14,71,3))*sm(1.3,1.45,z); mix(hx('#6b6a55'),wk*.30); setv(RO,.45,wk*.5)          # натёрто сапогами
# потёки вниз по бортам
sd=paint*(np.abs(NR[:,2])<.6); q=np.stack([x*26,y*26,z*1.6],1); s1=noise(1,81,q); s2=noise(1,82,np.stack([x*60,y*60,z*2.5],1)); mix(hx('#3b3a29'),sd*sm(.62,.95,s1)*.38); mix(hx('#8c8064'),sd*sm(.70,.98,s2)*.24)
mix(hx('#5b3a24'),isp('exhaust','ports')*sm(.55,.9,n2)*.35); mix(hx('#24221f'),isp('exhaust')*sm(.35,.9,n1)*.55)
# пыль и грязь: снизу густо, вверху тонким слоем, в углах больше
dust=hx('#7a6b50'); mud=hx('#4a3c2a'); lo=1-sm(.35,1.12,z+(n1-.5)*.55); mix(dust,lo*(.35+.5*n2)*(~ism('glass','lamp')))
mix(mud,(1-sm(.25,.85,z+(n2-.5)*.6))*sm(.42,.70,n1)*.75*(~ism('glass','lamp'))); setv(RO,.92,lo*.8)
mix(dust,top*sm(.45,.80,n2)*.16*(~ism('glass'))); cv=(1-ao)**1.4; mix(hx('#6c6049'),cv*.55*(z>1.0)*(~ism('glass','lamp')))
wh=isp('road_wheel','wheels','sprocket','suspension'); mix(mud,wh*sm(.40,.72,n2+(1-ao)*.25)*.62*(~ism('rubber'))); mix(hx('#6a5b46'),wh*ism('rubber')*sm(.35,.75,n1)*.55)
H+= (n3-.5)*.0009*np.clip(lo+wh*.6,0,1)
# литая башня: мелкая бугристость
tr=isp('turret','gun'); H[tr]+=((fbm(34,91,3)[tr]-.5)*.0016)
# номер и знак
for s,fl in((1,False),(-1,True)): m=isp('turret')&(y*s>0)&(np.abs(NR[:,1])>.35); text('127',3.70,1.70,.17,x,z,hx('#d6d3c6'),m*(1-.55*sm(.55,.8,n3)),fl)
m=isp('doors')&(NR[:,0]>.4); text('127',.43,.92,.13,y,z,hx('#d6d3c6'),m&(y>0)*(1),True)
C*=(.62+.38*ao)[:,None]
finish((4096,2048) if S>=4096 else (S,))
