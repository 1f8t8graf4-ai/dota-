import zipfile,pickle,io,sys,os,time,json
import numpy as np
from PIL import Image
class St: pass
def load(p):
    z=zipfile.ZipFile(p); root=z.namelist()[0].split('/')[0]
    T={'FloatStorage':np.float32,'HalfStorage':np.float16}
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if m=='collections' and n=='OrderedDict':
                from collections import OrderedDict; return OrderedDict
            if m=='torch._utils' and n=='_rebuild_tensor_v2':
                def rb(st,off,size,stride,*a):
                    a_=st[off:off+int(np.prod(size))]; return a_.reshape(size)
                return rb
            if m=='torch' and n in T: return T[n]
            raise pickle.UnpicklingError(m+'.'+n)
        def persistent_load(s,pid): return np.frombuffer(z.read(f'{root}/data/{pid[2]}'),dtype=pid[1])
    d=U(io.BytesIO(z.read(root+'/data.pkl'))).load(); d=d.get('params_ema') or d.get('params') or d
    return {k:np.asarray(v,np.float32) for k,v in d.items()}
if __name__=='__main__':
    s=load('esr.pth'); print(len(s),[(k,v.shape) for k,v in list(s.items())[:4]],list(s.items())[-1][1].shape)
