# 3D city calculated once through the panoramic window
backmat=emittex('Sunrise','softCity.png',sel(.98,.851,1.016))
node=backmat.node_tree;tex=node.nodes.get('Image Texture');tone=node.nodes.new('ShaderNodeMixRGB')
tone.inputs[0].default_value=sel(.115,.23,.365)
tone.inputs[2].default_value=rgb(sel('c9e2f8','89cee7','dae7dd'))
node.links.new(tex.outputs[0],tone.inputs[1]);node.links.new(tone.outputs[0],node.nodes.get('Emission').inputs[0])
y=29;d=(y+2.14)*.5625;z=1.466
uvquad('Skyline through the window',[(-d,y,z-d),(d,y,z-d),(d,y,z+d),(-d,y,z+d)],backmat)
exec(open('city.py').read().split('# casement')[1].split('for s in [-1,1]:')[0])
