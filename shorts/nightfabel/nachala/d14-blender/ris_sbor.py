# вызывается из s3r.py: всё превращает в рисунок
import subprocess; subprocess.run(["/root/venv-duh/bin/python","lico.py","rl/m.png"],check=True)
NG=lambda o:(np.array([v.co for v in o.data.vertices]))
def golstr(P): return (P-np.array([0,-.035,1.475]))*1.075+np.array([0,-.035,1.475])     # как увеличена голова
MW=lambda P:P@H3.T+np.array(HX.translation)
K1=kontur_mat("2a1414"); K2=kontur_mat("0d1122"); K3=kontur_mat("3a2410")
KOZHA=[(-9,"a3604e"),(-.25,"cc8a69"),(.05,"e9b08d")]
m_k=ton("r_kozha",KOZHA,img="rl/m.png",rimw=.62)
# маска рисунка: только перед лица
fm=G2.sm(-.055,-.075,U0[:,1])*(U0[:,2]>1.44)*(abs(U0[:,0])<.075); vek(ko.data,"uvl",np.c_[(U0[:,0]+.10)/.20,(U0[:,2]-1.43)/.26,fm])
# заплатка на глаз: гладкое закрытое веко, на нём рисунок
cap=[]
for k in(1,-1):
    c=np.array([G2.GLC[0]*k,G2.GLC[1],G2.GLC[2]]); R_=G2.GLR+.0021; th=np.linspace(0,1.22,26); ph=np.linspace(0,2*math.pi,40,endpoint=False)
    vs=np.array([c+R_*np.array([math.sin(t_)*math.cos(p),-math.cos(t_),math.sin(t_)*math.sin(p)]) for t_ in th for p in ph]); f=np.array([(i*40+j_,i*40+(j_+1)%40,(i+1)*40+(j_+1)%40,(i+1)*40+j_) for i in range(25) for j_ in range(40)])
    o=setka("veko",MW(golstr(vs)),f[:,::-1]); vek(o.data,"uvl",np.c_[(vs[:,0]+.10)/.20,(vs[:,2]-1.43)/.26,np.ones(len(vs))]); cap.append(o)
# волосы: сплошная форма причёски
z_=np.load("head.npz"); ph_=z_["P"]; fh_=z_["F"]; ph_=ph_+G2.lepka(ph_); ch_=G2.Cherep(ph_,fh_); est=G2.volosy_est(ch_,ph_); k_=est>-.004; pv,fv,uv_=kusok(ph_,fh_,k_); es=est[uv_]; bz=ch_.na(pv); nr=(bz-G2.C0)/np.linalg.norm(bz-G2.C0,axis=1,keepdims=True)
H_=G2.obem(pv)*(.25+.75*G2.sm(-.001,.013,es)); W_=pv*(1-G2.sm(0,.006,es))[:,None]+bz*G2.sm(0,.006,es)[:,None]+nr*H_[:,None]
Ew=np.unique(np.sort(np.concatenate([fv[:,[0,1]],fv[:,[1,2]],fv[:,[2,3]],fv[:,[3,0]]]),1),axis=0); W_=gladko(W_,Ew,14); hr=setka("prich",MW(golstr(W_)),fv); chis(hr.data,"est",es)
nn_h=.45*normali(hr.data,gladko(MW(golstr(W_)),Ew,60))+.55*nr@H3.T; nn_h/=np.linalg.norm(nn_h,axis=1,keepdims=True)
m_h=ton("r_volosy",[(-9,"7d5228"),(-.10,"b07c3f"),(.34,"d6a75c")],maska="est",rimw=.66)
Th=BVHTree.FromPolygons([V(x) for x in MW(golstr(W_))],[list(map(int,f)) for f in fv])
def linii(n,cnt,L0,r,mt_,seed,reg,off=.0005):
    """пряди строго по поверхности причёски"""
    G2.RN=np.random.default_rng(seed); q=pv[(es>.007)&reg(pv)]; p0=q[G2.RN.choice(len(q),cnt,replace=False)]; S_=MW(golstr(G2.puti(ch_,p0,G2.RN.uniform(.55,1.1,cnt)*L0,np.full(cnt,1.),G2.RN.normal(0,.05,cnt),18)))
    for a in S_:
        for i_ in range(len(a)): l_,n_,_i,_d=Th.find_nearest(V(a[i_])); a[i_]=np.array(l_+n_*(off if n_.dot(V(a[i_])-V(MW(golstr(G2.C0[None]))[0]))>0 else -off))
    return G2.krivye(n,S_,r,r*.10,mt_)
top_=lambda p:(p[:,2]>1.630)&(p[:,1]<.06)&(abs(p[:,0]-G2.XP)>.012)&(p[:,1]>-.085); sid=lambda p:(p[:,2]<=1.630)&(p[:,1]<.03)
linii("pr1",34,.080,.00075,ploskiy("vl_t","8a5a2a"),3,top_); linii("pr2",16,.060,.00085,ploskiy("vl_s","f6dca0"),8,top_); linii("pr4",9,.095,.00110,ploskiy("vl_t3","5d3a1c"),11,top_); linii("pr3",70,.026,.00045,ploskiy("vl_t2","835427"),5,sid)
# ткани
SUIT=[(-9,"10152a"),(-.05,"1b2644"),(.42,"2a3a62")]; LAP=[(-9,"141a32"),(0.,"222f53"),(.45,"33456f")]; SH=[(-9,"857c86"),(-.05,"bdb2a8"),(.30,"e2d8c8")]; TIE=[(-9,"560f18"),(0.,"8c1a22"),(.40,"b22c2e")]
m_s=ton("r_suit",SUIT,rimw=.66); m_l=ton("r_lap",LAP,rim=None); m_sh=ton("r_sh",SH,rim=None); m_t=ton("r_tie",TIE,rim=None)
ob=[o for o in bpy.data.objects if o.type=="MESH"]; bv=tree(*[o for o in ob if o.name.split(".")[0] in("kozha","jacket_","prich","coatcollar","collar","lapel")])
nazn={"jacket_":(m_s,24,K2,.0013),"lapel":(m_l,2,K2,.0010),"coatcollar":(m_l,4,K2,.0010),"coatfill":(m_l,2,K2,0),"shirt":(m_sh,8,K2,0),"collar":(m_sh,2,K2,.0009),"stand":(m_sh,2,K2,0),"cuff":(m_sh,2,K2,.0010),"platok":(m_sh,1,K2,.0008),"tie":(m_t,4,K1,.0009),"knot":(m_t,3,K1,.0009),"button":(ploskiy("r_but","0c1224"),1,K2,0)}
for o in ob:
    n_=o.name.split(".")[0]
    if o.modifiers: x=bake(o); bpy.data.objects.remove(o); o=obj(n_,x,None,False)
    if n_=="shirt": q=o.modifiers.new("s","SUBSURF"); q.levels=q.render_levels=2; x=bake(o); bpy.data.objects.remove(o); o=obj(n_,x,None,False)
    if n_ in nazn: a=nazn[n_]; narisovat(o,a[0],a[1] if n_!="shirt" else 24,None,a[3],a[2],bv,ten=n_ in("jacket_","shirt","lapel","coatcollar"),sgl={"jacket_":34,"shirt":16}.get(n_,5))
wk=np.where(U0[:,2]>1.44,1.,.15)*1.; narisovat(ko,m_k,int(KR.get("gl",90)),wk,.0011,K1,bv,rm=np.where(U0[:,2]>1.44,G2.sm(.046,.060,abs(U0[:,0])),1.),sgl=12)
for o in cap: narisovat(o,m_k,2,None,0,K1,None)
narisovat(hr,m_h,1,None,.0012,K3,None,nn_h)
