import numpy as np,onnx,onnxruntime as ort,json,os,sys,time
from onnx import helper as H,TensorProto as T,numpy_helper as N
from PIL import Image,ImageFilter
from esr import load
s=load('esr.pth'); nodes=[];init=[];x='x'
idx=sorted({int(k.split('.')[1]) for k in s})
for i in idx:
    W=s[f'body.{i}.weight']; o=f'h{i}'
    if W.ndim==4:
        init+= [N.from_array(W,f'w{i}'),N.from_array(s[f'body.{i}.bias'],f'b{i}')]
        nodes.append(H.make_node('Conv',[x,f'w{i}',f'b{i}'],[o],pads=[1,1,1,1]))
    else:
        init.append(N.from_array(W.reshape(-1,1,1),f'w{i}')); nodes.append(H.make_node('PRelu',[x,f'w{i}'],[o]))
    x=o
nodes.append(H.make_node('DepthToSpace',[x],['d'],blocksize=4,mode='CRD'))
init.append(N.from_array(np.array([1,1,4,4],np.float32),'sc')); nodes.append(H.make_node('Resize',['x','','sc'],['u'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'))
nodes.append(H.make_node('Add',['d','u'],['y']))
g=H.make_graph(nodes,'g',[H.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[H.make_tensor_value_info('y',T.FLOAT,[1,3,None,None])],init)
m=H.make_model(g,opset_imports=[H.make_opsetid('',17)]); m.ir_version=9; onnx.save(m,'esr.onnx')
so=ort.SessionOptions(); so.intra_op_num_threads=4; S=ort.InferenceSession('esr.onnx',so,providers=['CPUExecutionProvider'])
def up(p,out,w=1280,q=82):
    im=Image.open(p).convert('RGBA'); a=np.asarray(im,np.float32)/255; al=a[...,3:]; rgb=a[...,:3]
    # разлив цвета под прозрачность, чтобы не было каймы
    pre=Image.fromarray((np.dstack([rgb*al,al])*255).astype(np.uint8),'RGBA')
    f=np.zeros_like(rgb); wsum=np.zeros_like(al)
    for r in (1,2,4,8,16,40):
        b=np.asarray(pre.filter(ImageFilter.GaussianBlur(r)),np.float32)/255; m_=(wsum<.02); 
        c=b[...,:3]/np.maximum(b[...,3:],1e-3); f=np.where(m_&(b[...,3:]>.02),c,f); wsum=np.where(m_&(b[...,3:]>.02),1,wsum)
    fill=np.clip(rgb*al+f*(1-al),0,1)
    y=S.run(None,{'x':fill.transpose(2,0,1)[None].astype(np.float32)})[0][0].transpose(1,2,0)
    A=S.run(None,{'x':np.repeat(al,3,2).transpose(2,0,1)[None].astype(np.float32)})[0][0].mean(0)
    o=np.dstack([np.clip(y,0,1),np.clip(A,0,1)]); O=Image.fromarray((o*255+.5).astype(np.uint8),'RGBA')
    bb=O.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox()
    O=O.resize((w,w*O.height//O.width),Image.LANCZOS); O.save(out,quality=q,method=5); return O
if __name__=='__main__':
    os.makedirs('up',exist_ok=True); ids=sys.argv[1:] or [p['id'] for p in json.load(open('planes_full.json'))]
    t=time.time()
    for i,k in enumerate(ids):
        f=f'big/{k}.png'
        if not os.path.exists(f) or os.path.exists(f'up/{k}.webp'): continue
        up(f,f'up/{k}.webp')
        if i%20==0: print(i,k,round(time.time()-t),flush=True)
    print('done',round(time.time()-t))
