# контур «оболочкой»: тёмный край только по силуэту крупных форм; морщины и мелочь — без обводки
if os.getenv('LINE','1')!='0':
 ink=bpy.data.materials.new('Hull ink');ink.use_nodes=True;nt=ink.node_tree;nt.nodes.clear()
 out=nt.nodes.new('ShaderNodeOutputMaterial');gm=nt.nodes.new('ShaderNodeNewGeometry');mx=nt.nodes.new('ShaderNodeMixShader')
 em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=rgb(os.getenv('LC','2a1d22'));em.inputs[1].default_value=1
 tr=nt.nodes.new('ShaderNodeBsdfTransparent')
 nt.links.new(gm.outputs['Backfacing'],mx.inputs[0]);nt.links.new(em.outputs[0],mx.inputs[1]);nt.links.new(tr.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],out.inputs[0])
 ink.blend_method='BLEND' if hasattr(ink,'blend_method') else None
 bpy.context.view_layer.update()
 tw=float(os.getenv('LW','.0022'))
 n=0
 for o in list(scene.objects):
  if o.type!='MESH' or o.hide_render:continue
  bb=[o.matrix_world@V(c) for c in o.bound_box]
  diag=sqrt(sum((max(p[i] for p in bb)-min(p[i] for p in bb))**2 for i in range(3)))
  if not(float(os.getenv('LMIN','.09'))<diag<6):continue
  if o.name.startswith(('Skyline','Sky','Floor','Ceiling','Wall','Panelling','Rug')):continue
  sc=o.matrix_world.to_scale();k=(abs(sc.x)+abs(sc.y)+abs(sc.z))/3
  o.data.materials.append(ink);mi=len(o.data.materials)-1
  m=o.modifiers.new('Ink','SOLIDIFY');m.thickness=tw/max(k,1e-6);m.offset=1;m.use_flip_normals=True;m.material_offset=mi;m.use_rim=False
  n+=1
 print('КОНТУР: объектов',n)
