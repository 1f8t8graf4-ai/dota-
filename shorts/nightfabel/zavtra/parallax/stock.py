"""Cotton paper edges & loose ends of a strapped sheaf. Coordinates in metres."""
import random
from math import sin,cos,pi
def pile(env):
    material=env['material']; printmat=env['printmat']
    shade=[material('Layers '+str(i),c,.9) for i,c in enumerate(('b2a987','d7cba7','a19e84','e6dec4','cec8a9'))]
    B=env['band']
    for mt,detail,amount in [(printmat,2200,.265),(B,1600,.18)]:
        nt=mt.node_tree
        bs=nt.nodes.get('Principled BSDF')
        bs.inputs['Specular IOR Level'].default_value=.19
        tex=nt.nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=detail;tex.inputs['Detail'].default_value=2
        nt.links.new(nt.nodes.new('ShaderNodeTexCoord').outputs['Object'],tex.inputs['Vector'])
        bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=amount
        bump.inputs['Distance'].default_value=.000075
        nt.links.new(tex.outputs['Fac'],bump.inputs['Height'])
        nt.links.new(bump.outputs[0],bs.inputs['Normal'])
        if mt==printmat:
            col=nt.nodes.new('ShaderNodeMixRGB');col.blend_type='MULTIPLY';col.inputs[0].default_value=.27
            nt.links.new(env['tex'].outputs[0],col.inputs[1]);nt.links.new(tex.outputs[0],col.inputs[2])
            nt.links.new(col.outputs[0],bs.inputs['Base Color'])
    def stack(center,rot):
        rng=random.Random(str(center))
        U=rng.uniform
        q=env['Euler'](rot).to_matrix()
        def at(x,y,z):return env['Vector'](center)+q@env['Vector']((x,y,z))
        box=env['box']
        bx=U(.027,.038)
        box(env['sheets'],center,(.152,.063,.0105),.00036,rot)
        # 100 sheets, uneven fore-edges. Vary thickness and cockle under the stripe.
        n=27 if center[2]>.166 else 8
        phase=U(-2,3)
        for k in range(n):
            t=k/n
            x,y=U(-.00068,.00068),U(-.00049,.00049)
            box(rng.choice(shade),at(x,y,-.0056+.011*t),(.1558,.0659,.01085/n),0,rot)
        for k in range(3):
            th=.003*(k-1)+U(-.003,.003)
            rows=9;cols=32
            verts=[]
            for j in range(rows+1):
                for i in range(cols+1):
                    x=(i/cols-.5)*.156;y=(j/rows-.5)*.066
                    d=(x-bx)/.112
                    curl=d*d*(.0011+.0008*sin(80*y+phase))+.0024*(x/.078)**12*(y/.033)**6
                    z=.00555+.00018*k+curl*(.37+k*.32)+.00031*sin(89*x+phase+36*y)*d
                    verts.append(at(x-th*y,y+th*x,z))
            faces=[]
            for j in range(rows):
                for i in range(cols):
                    a=j*(cols+1)+i
                    faces.append((a,a+1,a+cols+2,a+cols+1))
            if k<2:
                env['poly'](shade[1+2*k],verts,faces,0,True)
            else:
                data=env['bpy'].data.meshes.new('Cotton / curls')
                data.from_pydata(verts,[],faces);data.materials.append(printmat)
                uv=data.uv_layers.new()
                for l in data.loops:
                    v=l.vertex_index
                    uv.data[l.index].uv=(v%(cols+1)/cols,(v//(cols+1))/rows)
                data.polygons.foreach_set('use_smooth',[True]*len(faces))
                env['obj']('Loose leaf',data,env['cash'])
        box(B,at(bx,0,0),(.020,.0678,.01245),.00036,rot)
        for dx in [-.008,.007,.0085]:
            box(env['stripe'],at(bx+dx,0,0),(.00064,.068,.01257),0,rot)
    return stack
