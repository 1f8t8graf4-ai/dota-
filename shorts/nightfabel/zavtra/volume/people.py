"""Люди для объёмных роликов: тело и одежда из MPFB (MakeHuman для Blender, ассеты CC0),
поза — через цели IK, лицо — 52 мимических формы ARKit из пакета faceunits01 (CC0).

Установка один раз на машину — setup_people.sh. Готовых персонажей со стороны нет:
внешность задаётся параметрами телосложения и формы лица в CAST.
"""

import bpy, math
from math import radians
from mathutils import Vector, Euler, Matrix
import vol
from vol import D

MPFB = "bl_ext.user_default.mpfb"
_HS = _FS = None


def setup():
    global _HS, _FS
    if _HS:
        return
    bpy.ops.preferences.addon_enable(module=MPFB)
    from bl_ext.user_default.mpfb.services.humanservice import HumanService
    from bl_ext.user_default.mpfb.services.faceservice import FaceService
    _HS, _FS = HumanService, FaceService


# Внешность. Телосложение 0…1: gender 1 — мужчина, age 0,5 — 25 лет, 0,56 — около 30.
CAST = {
    # Вадим: лучший друг Макса, крупнее, лицо шире, тёмно-русый, серый костюм.
    "vadim": dict(
        pheno=dict(gender=1.0, age=0.57, muscle=0.55, weight=0.62, height=0.52, proportions=0.6),
        targets={"head-square": 0.45, "head-fat-incr": 0.25, "chin-width-incr": 0.35, "chin-prominent-incr": 0.2,
                 "nose-scale-horiz-incr": 0.25, "nose-hump-incr": 0.2, "eyebrows-trans-down": 0.35,
                 "neck-scale-horiz-incr": 0.3},
        hair="short04", brows="eyebrow006", lashes="eyelashes01", skin="middleage_caucasian_male",
        clothes=["male_elegantsuit01", "shoes02"], suit=(0.42, 0.44, 0.48), hair_col=(0.06, 0.04, 0.025),
    ),
    # Макс: 29 лет, вице-президент банка, худощавый, острый подбородок, тёмный костюм.
    "max": dict(
        pheno=dict(gender=1.0, age=0.55, muscle=0.6, weight=0.42, height=0.62, proportions=0.75),
        targets={"head-oval": 0.4, "chin-prominent-incr": 0.35, "chin-height-incr": 0.2, "nose-scale-vert-incr": 0.2,
                 "nose-point-width-decr": 0.3, "l-cheek-bones-incr": 0.3, "r-cheek-bones-incr": 0.3,
                 "eyebrows-trans-down": 0.2},
        hair="short02", brows="eyebrow001", lashes="eyelashes02", skin="young_caucasian_male",
        clothes=["male_elegantsuit01", "shoes02"], suit=(0.12, 0.12, 0.13), hair_col=(0.03, 0.02, 0.015),
    ),
}


def _mat_tune(o, kind, col=None):
    """Ткань, волосы, обувь: шероховатость и оттенок поверх текстуры MakeHuman."""
    for slot in o.material_slots:
        m = slot.material
        if not m or not m.use_nodes:
            continue
        nt = m.node_tree
        bs = next((n for n in nt.nodes if n.bl_idname == "ShaderNodeBsdfPrincipled"), None)
        mix = nt.nodes.get("diffuseIntensity")
        if not bs:
            continue
        nb = vol.NB(nt)
        if kind == "suit":
            bs.inputs["Roughness"].default_value = 0.78
            bs.inputs["Sheen Weight"].default_value = 0.35
            bs.inputs["Sheen Roughness"].default_value = 0.4
            if col and mix:
                src = mix.outputs[0]
                lum = nb.new("ShaderNodeRGBToBW")
                nt.links.new(src, lum.inputs[0])
                dark = nb.m("SUBTRACT", 1.0, nb.smooth(0.42, 0.62, lum.outputs[0]))
                shade = nb.m("MINIMUM", nb.m("DIVIDE", lum.outputs[0], 0.2), 2.0)
                tinted = nb.scale(col, shade)
                out = nb.mixc(dark, src, tinted)
                nt.links.new(out, bs.inputs["Base Color"])
        elif kind == "hair":
            bs.inputs["Roughness"].default_value = 0.42
            bs.inputs["Specular IOR Level"].default_value = 0.6
            if col and mix:
                src = mix.outputs[0]
                lum = nb.new("ShaderNodeRGBToBW")
                nt.links.new(src, lum.inputs[0])
                tinted = nb.scale(col, nb.m("MULTIPLY", lum.outputs[0], 3.0))
                nt.links.new(tinted, bs.inputs["Base Color"])
        elif kind == "shoes":
            bs.inputs["Roughness"].default_value = 0.22
            bs.inputs["Coat Weight"].default_value = 0.6


class Person:
    def __init__(self, key, c, loc=(0, 0, 0), rot_z=0.0, subdiv=1):
        setup()
        sp = CAST[key]
        info = _HS._create_default_human_info_dict()
        ph = dict(info["phenotype"])
        ph.update(sp["pheno"])
        ph["race"] = {"caucasian": 1.0, "asian": 0.0, "african": 0.0}
        info["phenotype"] = ph
        info["targets"] = [{"target": k, "value": v} for k, v in sp["targets"].items()]
        info.update({
            "name": key,
            "eyes": "high-poly/high-poly.mhclo", "eyebrows": f"{sp['brows']}/{sp['brows']}.mhclo",
            "eyelashes": f"{sp['lashes']}/{sp['lashes']}.mhclo", "teeth": "teeth_base/teeth_base.mhclo",
            "tongue": "tongue01/tongue01.mhclo", "hair": f"{sp['hair']}/{sp['hair']}.mhclo",
            "clothes": [f"{x}/{x}.mhclo" for x in sp["clothes"]],
            "skin_mhmat": f"{sp['skin']}/{sp['skin']}.mhmat", "skin_material_type": "ENHANCED_SSS",
            "rig": "game_engine", "alternative_materials": {},
        })
        st = _HS.get_default_deserialization_settings()
        st["subdiv_levels"] = subdiv
        self.body = _HS.deserialize_from_dict(info, st)
        self.rig = self.body.parent
        self.key = key
        self.objs = [self.rig] + [o for o in D.objects if o.parent == self.rig]
        for o in self.objs:
            vol.put(o, c)
            n = o.name.lower()
            if "suit" in n:
                _mat_tune(o, "suit", sp["suit"])
            elif sp["hair"] in n:
                _mat_tune(o, "hair", sp["hair_col"])
            elif "shoes" in n:
                _mat_tune(o, "shoes")
        self.rig.location = loc
        self.rig.rotation_euler = (0, 0, rot_z)
        self.c = c
        self._ik()

    # -------------------------------------------------- позы
    def _empty(self, name, loc):
        e = D.objects.new(f"{self.key} {name}", None)
        e.empty_display_size = 0.05
        self.c.objects.link(e)
        e.location = loc
        return e

    def bone_world(self, name, tail=False):
        b = self.rig.data.bones[name]
        return self.rig.matrix_world @ (b.tail_local if tail else b.head_local)

    def _ik(self):
        bpy.context.view_layer.update()
        R = self.rig
        self.T = {}
        fwd = R.matrix_world.to_3x3() @ Vector((0, -1, 0))
        for s in "lr":
            hand = self._empty(f"рука {s}", self.bone_world(f"hand_{s}"))
            pole = self._empty(f"локоть {s}", self.bone_world(f"lowerarm_{s}") - fwd * 0.0 + Vector((0, 0, 0)) +
                               (R.matrix_world.to_3x3() @ Vector((0.0, 0.45, -0.1))))
            c = R.pose.bones[f"lowerarm_{s}"].constraints.new("IK")
            c.target, c.pole_target, c.chain_count = hand, pole, 2
            c.pole_angle = radians(-90)
            foot = self._empty(f"стопа {s}", self.bone_world(f"foot_{s}"))
            knee = self._empty(f"колено {s}", self.bone_world(f"calf_{s}") + fwd * 0.6)
            c = R.pose.bones[f"calf_{s}"].constraints.new("IK")
            c.target, c.pole_target, c.chain_count = foot, knee, 2
            c.pole_angle = radians(-90)
            self.T[f"hand_{s}"], self.T[f"elbow_{s}"] = hand, pole
            self.T[f"foot_{s}"], self.T[f"knee_{s}"] = foot, knee
        look = self._empty("взгляд", self.bone_world("head") + fwd * 3.0 + Vector((0, 0, 0.05)))
        for b, inf in (("head", 0.75), ("neck_01", 0.35)):
            c = R.pose.bones[b].constraints.new("DAMPED_TRACK")
            c.target, c.track_axis, c.influence = look, "TRACK_Z", inf   # ось Z кости головы смотрит из лица
        self.T["look"] = look
        # руки по умолчанию опущены вдоль тела
        for s, sx in (("l", 1), ("r", -1)):
            self.T[f"hand_{s}"].location = R.matrix_world @ Vector((sx * 0.26, -0.03, 0.86))
            self.T[f"elbow_{s}"].location = R.matrix_world @ Vector((sx * 0.35, 0.4, 1.15))

    def local(self, v):
        """Координаты относительно тела: (вправо, вперёд, вверх) от лица героя, в метрах."""
        r, f, u = v
        return self.rig.matrix_world @ Vector((-r, -f, u))

    def face_dir(self):
        return (self.rig.matrix_world.to_3x3() @ Vector((0, -1, 0))).normalized()

    def put(self, target, v, frame=None, world=False):
        e = self.T[target]
        e.location = Vector(v) if world else self.local(v)
        if frame is not None:
            e.keyframe_insert("location", frame=frame)

    def spine(self, bend=0.0, twist=0.0, side=0.0, frame=None):
        for b, k in (("spine_01", 0.3), ("spine_02", 0.35), ("spine_03", 0.35)):
            pb = self.rig.pose.bones[b]
            pb.rotation_mode = "XYZ"
            pb.rotation_euler = (radians(bend * k), radians(twist * k), radians(side * k))
            if frame is not None:
                pb.keyframe_insert("rotation_euler", frame=frame)

    def face(self, units, frame=None):
        _FS.set_expression(self.body, units)
        if frame is not None:
            kb = self.body.data.shape_keys.key_blocks
            for k in units:
                sk = kb.get("!ex-" + k) or kb.get("$ex-" + k)
                if sk is None:
                    sk = next((x for x in kb if x.name.endswith(k)), None)
                if sk is not None:
                    sk.keyframe_insert("value", frame=frame)


# Готовые выражения лица (имена форм ARKit)
FACES = {
    "rest": {},
    "shout": {"jawOpen": 0.55, "mouthStretchLeft": 0.45, "mouthStretchRight": 0.45, "browDownLeft": 0.75,
              "browDownRight": 0.75, "browInnerUp": 0.25, "noseSneerLeft": 0.45, "noseSneerRight": 0.45,
              "eyeWideLeft": 0.25, "eyeWideRight": 0.25, "mouthUpperUpLeft": 0.35, "mouthUpperUpRight": 0.35},
    "plead": {"browInnerUp": 0.9, "mouthFrownLeft": 0.5, "mouthFrownRight": 0.5, "jawOpen": 0.18,
              "eyeSquintLeft": 0.2, "eyeSquintRight": 0.2, "mouthShrugLower": 0.3},
    "cold": {"browDownLeft": 0.35, "browDownRight": 0.35, "eyeSquintLeft": 0.35, "eyeSquintRight": 0.35,
             "mouthPressLeft": 0.5, "mouthPressRight": 0.5, "jawForward": 0.15},
}


def all_units():
    keys = set()
    for f in FACES.values():
        keys |= set(f)
    return keys


def set_face(p, name, frame=None, w=1.0):
    units = {k: 0.0 for k in all_units()}
    units.update({k: v * w for k, v in FACES[name].items()})
    p.face(units, frame)
