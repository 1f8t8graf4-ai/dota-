"""A self-contained Cycles rocks glass. Coordinates and mesh dimensions in metres."""
from math import cos, sin, tau, pi, sqrt
from random import Random

import bpy
from mathutils import Vector


class _Surface:
    """Small node builder. Colors are scene linear."""
    def __init__(self, name):
        self.mat = bpy.data.materials.new('Rocks | ' + name)
        self.mat.use_nodes = True
        self.tree = self.mat.node_tree
        self.tree.nodes.clear()
        self.output = self.node('OutputMaterial')
        self.output.location = (650, 0)
        self.geom = self.node('NewGeometry')

    def node(self, kind, **settings):
        n = self.tree.nodes.new('ShaderNode' + kind)
        for key, value in settings.items():
            setattr(n, key, value)
        return n

    def assign(self, n, socket, value):
        if isinstance(value, bpy.types.NodeSocket):
            self.tree.links.new(value, n.inputs[socket])
        else:
            n.inputs[socket].default_value = value

    def op(self, kind, *args, **settings):
        n = self.node(kind, **settings)
        for i, v in enumerate(args):
            self.assign(n, i, v)
        return n.outputs[0]

    def finish(self, shader):
        self.assign(self.output, 'Surface', shader)
        # Keep the generated node graphs inspectable in the shader editor.
        columns = {}

        def place(n, depth):
            if columns.get(n, -1) >= depth:
                return
            columns[n] = depth
            for port in n.inputs:
                for link in port.links:
                    place(link.from_node, depth+1)
        place(self.output, 0)
        offsets = {}
        for n in self.tree.nodes:
            d = columns.get(n, 1)
            y = offsets.get(d, 0)
            n.location = (650-245*d, y)
            offsets[d] = y - (780 if n.type == 'BSDF_PRINCIPLED' else 355)
        return self.mat

    def card(self, direction, width, tint, power, stretch=1):
        # Virtual reflection cards in world space. Only this material sees
        # them, so they cannot occlude the camera or illuminate nearby props.
        if not hasattr(self, 'ray'):
            ray = self.op('VectorMath', self.geom.outputs['Incoming'],
                          self.geom.outputs['Normal'], operation='REFLECT')
            self.ray = self.op('VectorMath', ray, operation='SCALE')
            self.ray.node.inputs['Scale'].default_value = -1
        scale = (1, 1, 1/stretch)
        v = self.op('VectorMath', self.ray, scale, operation='MULTIPLY')
        v = self.op('VectorMath', v, operation='NORMALIZE')
        axis = Vector((direction[0], direction[1], direction[2]/stretch)).normalized()
        dot = self.op('VectorMath', v, axis, operation='DOT_PRODUCT').node.outputs['Value']
        ramp = self.op('MapRange', dot, cos(width), cos(.47*width), 0, power,
                       interpolation_type='SMOOTHSTEP', clamp=True)
        return self.op('Emission', tint, ramp)


def _polished(name, color, metallic, rough, leather=False):
    g = _Surface(name)
    bs = g.node('BsdfPrincipled')
    g.assign(bs, 'Base Color', color)
    g.assign(bs, 'Metallic', metallic)
    g.assign(bs, 'Roughness', rough)
    if leather:
        noise = g.op('TexNoise', g.node('TexCoord').outputs['Object'])
        g.assign(noise.node, 'Scale', 2100)
        g.assign(noise.node, 'Detail', 3)
        bump = g.node('Bump')
        g.assign(bump, 'Height', noise)
        g.assign(bump, 'Strength', .34)
        g.assign(bump, 'Distance', .00016)
        g.assign(bs, 'Normal', bump.outputs[0])
        g.assign(bs, 'Sheen Weight', .13)
        return g.finish(bs.outputs[0])
    shine = g.card((-.7, -.52, .68), .34, (1, .61, .24, 1), 1.65, 1.6)
    return g.finish(g.op('AddShader', bs.outputs[0], shine))


def _optic(kind):
    ice = kind == 'Ice'
    drink = kind == 'Whisky'
    rim = kind == 'Lip'
    g = _Surface(kind)
    tint = ((.82, .26, .03, 1) if drink else
            (.83, .947, .997, 1) if ice else (.987, .995, 1, 1))
    ior = 1.355 if drink else 1.31 if ice else 1.52
    rough = .105 if ice else .027
    # Retain a direct path through nested interfaces at low sample counts.
    clear = g.op('BsdfTransparent', tint)
    glass = g.op('BsdfGlass', tint, rough, ior)
    body = g.op('MixShader', .35 if ice else .14 if drink else .12, clear, glass)
    fresnel = g.op('Fresnel', ior)
    gloss = g.op('BsdfGlossy', (1, .99, .96, 1), rough)
    body = g.op('MixShader', fresnel, body, gloss)
    if drink:
        # A luminous gold caustic near the heel, darker copper up at the pour.
        z = g.op('SeparateXYZ', g.node('TexCoord').outputs['Generated']).node.outputs['Z']
        grad = g.node('ValToRGB')
        g.assign(grad, 'Fac', z)
        ramp = grad.color_ramp
        ramp.elements[0].color = (.37, .061, .003, 1)
        ramp.elements[1].color = (.39, .061, .002, 1)
        ramp.elements.new(.12).color = (1.45, .48, .023, 1)
        ramp.elements.new(.34).color = (.84, .19, .006, 1)
        ramp.elements.new(.90).color = (.26, .032, .001, 1)
        glow = g.op('Emission', grad.outputs[0], .46)
        body = g.op('AddShader', body, glow)
    elif ice:
        haze = g.op('Emission', (.52, .75, .91, 1), .18)
        body = g.op('AddShader', body, haze)
    # Amber softbox, cool narrow return, and the back edge of the bar.
    strength = 1.55 if rim else .43 if drink else .81 if ice else 1
    for direction, width, color, power, stretch in [
            ((-.81, -.56, .73), .22, (1, .76, .47, 1), 2.45, 2.6),
            ((.91, .33, .24), .095, (.58, .81, 1, 1), 2.0, 3.2),
            ((-.36, .86, .4), .16, (1, .57, .19, 1), 3.4, 1.7)]:
        card = g.card(direction, width, color, power*strength, stretch)
        body = g.op('AddShader', body, card)
    if rim:
        body = g.op('AddShader', body, g.op('Emission', (1, .79, .53, 1), .21))
    # Cards are visible to the eye and through the crystal but don't
    # contribute noisy emission samples to the entire room.
    g.mat.cycles.emission_sampling = 'NONE'
    shadow = g.node('LightPath').outputs['Is Shadow Ray']
    return g.finish(g.op('MixShader', shadow, body, clear))


def tumbler(x, y, z):
    """Build the prop at the tabletop contact point and return its parent Empty."""
    collection = bpy.context.collection
    root = bpy.data.objects.new('Old fashioned | tabletop', None)
    collection.objects.link(root)
    root.location = (x, y, z)
    root.empty_display_size = .012
    rng = Random(82)

    def mesh(name, verts, faces, material, parent=root):
        data = bpy.data.meshes.new(name)
        data.from_pydata(verts, [], faces)
        data.update()
        data.materials.append(material)
        data.polygons.foreach_set('use_smooth', [True]*len(faces))
        obj = bpy.data.objects.new(name, data)
        collection.objects.link(obj)
        obj.parent = parent
        return obj

    def lathe(name, profile, mat, n=144, loop=False, lip=None):
        # Profile in mm, underside to outside to inside. The optional third
        # coordinate cuts twenty concave flutes fading into the round bowl.
        verts, faces = [], []
        for r, h, *cut in profile:
            for j in range(n):
                a = tau*j/n
                k = (.5-.5*cos(20*a+.42))**.69 if cut else 0
                radius = .001*(r-(cut[0]*k if cut else 0))
                verts.append((radius*cos(a), radius*sin(a), h*.001))
        m = len(profile)
        for i in range(m if loop else m-1):
            a, b = i*n, (i+1)%m*n
            for j in range(n):
                k = (j+1)%n
                faces.append((a+j, a+k, b+k, b+j))
        if not loop:
            faces.extend([tuple(reversed(range(n))), tuple(range((m-1)*n, m*n))])
        obj = mesh(name, verts, faces, mat)
        if lip:
            obj.data.materials.append(lip)
            for f in obj.data.polygons:
                if f.center.z > .105:
                    f.material_index = 1
        return obj

    def wire(name, r, h, w, mat):
        profile = [(r+w*cos(tau*i/12), h+w*sin(tau*i/12)) for i in range(12)]
        return lathe(name, profile, mat, loop=True)

    leather = _polished('Espresso hide', (.049, .016, .009, 1), 0, .48, True)
    brass = _polished('Brushed brass', (.66, .32, .078, 1), .89, .245)
    lathe('Coaster | padded leather', [(52, 0), (54.4, 0), (55, .4), (55, 3.4),
          (54, 4), (52, 4), (51.4, 3.78), (50.8, 4), (49, 4), (48.5, 3.8),
          (47.9, 4), (46, 4), (2, 4)], leather)
    lathe('Coaster | rolled edging', [(54.8, .15), (55.7, .15), (56, .44),
          (56, 3.67), (55.76, 4.05), (55.32, 4.24), (54.84, 4.22),
          (54.32, 3.96), (54.32, .4)], brass, loop=True)
    wire('Coaster | hairline inlay', 51.38, 3.87, .21, brass)
    wire('Coaster | lower bead', 55.8, .91, .2, brass)

    # Glass stands 103 mm above the 4 mm pad. A shallow punt and a
    # diamond bevel split the reflected light under the 12 mm solid heel.
    crystal = _optic('Lead crystal')
    lathe('Crystal | cut flutes and rolled lip', [
        (2, 5.7), (26, 5.7), (32, 5.42), (35, 4.9), (36.2, 4.14),
        (36.9, 4), (39.7, 4), (40.6, 4.19), (42.5, 5.75), (43, 6.42),
        (43.22, 7.1), (43.3, 9.4), (43.12, 10), (42.82, 10.36),
        (42.85, 10.68), (43.38, 11.31), (43.56, 12.6, .18),
        (43.72, 15, 1.2), (43.78, 18, 2.15), (43.91, 25, 2.31),
        (44.1, 42, 2.12), (44.26, 51, 1.78), (44.4, 57, 1.24),
        (44.46, 61, .54), (44.52, 64, .1), (44.56, 66), (44.96, 100),
        (45, 105.7), (44.91, 106.3), (44.64, 106.71), (44.23, 106.96),
        (43.86, 107), (43.43, 106.92), (43.06, 106.62), (42.91, 106.17),
        (42.89, 105.4), (42.65, 88), (41.67, 66), (39.42, 43), (38.83, 24),
        (38.57, 20.8), (37.68, 18.5), (36.3, 17.12), (34.15, 16.28),
        (31, 16), (2, 16)], crystal, n=240, lip=_optic('Lip'))
    lathe('Single malt | meniscus', [
        (2, 16.08), (31, 16.08), (34.06, 16.38), (36.21, 17.23),
        (37.58, 18.58), (38.46, 20.83), (38.73, 24), (39.32, 43),
        (40.53, 55.5), (40.7, 57.4), (40.64, 57.63), (40.48, 57.48),
        (40.17, 56.74), (39.61, 56.26), (38.4, 56.04), (36, 56), (2, 56)],
        _optic('Whisky'))

    ice = _optic('Ice')
    air = _polished('Trapped air', (.76, .86, .9, 1), .25, .16)

    def cube(index, location, size, angles):
        # Shared grid vertices across all six faces, projected onto a
        # softened box and gently warped for irregular, melting corners.
        verts, faces, lookup = [], [], {}
        steps = [-1, -.982, -.94, -.88, -.8, -.68, -.42, 0,
                 .42, .68, .8, .88, .94, .982, 1]

        def point(key):
            if key not in lookup:
                p = Vector(key)
                q = Vector(max(-.74, min(.74, t)) for t in key)
                p = q + (p-q).normalized()*.26
                a, b, c = p
                p.x += .033*sin(3*b+index)*cos(3*c)+.034*b*c
                p.y += .035*cos(4*a+index)*sin(2*c)+.018*a
                p.z += .031*cos(4*b)*sin(3*a+index)-.034*a*b
                lookup[key] = len(verts)
                verts.append(tuple(t*d*.0005 for t, d in zip(p, size)))
            return lookup[key]

        for axis in range(3):
            for sign in (-1, 1):
                grid = []
                for a in steps:
                    row = []
                    for b in steps:
                        xyz = (sign, a, b)
                        row.append(point(xyz[-axis:]+xyz[:-axis]))
                    grid.append(row)
                for u, v in zip(grid, grid[1:]):
                    for j in range(len(steps)-1):
                        f = (u[j], v[j], v[j+1], u[j+1])
                        faces.append(f if sign > 0 else f[::-1])
        block = mesh('Ice | hand cut %d' % index, verts, faces, ice)
        block.location = tuple(t*.001 for t in location)
        block.rotation_euler = angles
        # A few threads of trapped air just below the top face.
        verts, faces = [], []
        for j in range(18):
            r = rng.uniform(.14, .56)
            center = Vector((rng.uniform(-5, 6), rng.uniform(-8, -3),
                             rng.uniform(2, size[2]*.5-2)))
            start = len(verts)
            for k in range(5):
                theta = pi*(k+1)/6
                for m in range(8):
                    phi = m*tau/8
                    v = Vector((cos(phi)*sin(theta), sin(phi)*sin(theta), 1.4*cos(theta)))
                    verts.append(tuple((center+r*v)*.001))
            for k in range(4):
                for m in range(8):
                    i, l = start+k*8+m, start+k*8+(m+1)%8
                    faces.append((i, i+8, l+8, l))
            faces.extend([tuple(range(start, start+8)), tuple(range(start+39, start+31, -1))])
        mesh('Ice | bubbles %d' % index, verts, faces, air, block)

    cube(1, (-16, -9, 62), (28, 29, 34), (.15, -.09, -.12))
    cube(2, (16, -9, 52), (27, 28, 32), (-.09, -.15, .09))
    cube(3, (1, 20, 42), (31, 24, 35), (.08, .27, -.06))
    return root
