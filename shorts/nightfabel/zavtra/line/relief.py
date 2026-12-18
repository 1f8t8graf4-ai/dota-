"""Orthographic NPR pass, two local cameras. Z points towards the viewer."""

from knuckles import *
import moderngl as gl
import cv2

vs = """#version 330
uniform mat3 turn;
uniform vec4 crop;
in vec3 pos;
in vec3 norm;
in float material;
out vec3 local;
out vec3 n;
flat out int kind;
void main(){
 vec3 v=turn*pos;
 gl_Position=vec4((v.xy-crop.xy)*2./crop.zw-1.,-v.z/160.,1.);
 n=turn*norm;local=pos;kind=int(material+.5);
}
"""
fs = """#version 330
in vec3 local;
in vec3 n;
flat in int kind;
out vec4 outColor;
uniform int desk;
uniform int graphic;
float saturate(float x){return clamp(x,0.,1.);}
void main(){
 vec3 normal=normalize(n);
 vec3 light=normalize(vec3(-.69,-.61,.43));
 float l=dot(normal,light);
 vec3 c;
 if(kind<=1){
  float w=l*.47+.475;
  float v=.23*w+.28*smoothstep(.03,.24,w)+.23*smoothstep(.37,.445,w)+.17*smoothstep(.61,.72,w)+.085*smoothstep(.85,1.,w);
  vec3 skin=mix(vec3(125,68,67),vec3(221,150,112),saturate(v*1.6));
  skin=mix(skin,vec3(255,209,148),saturate((v-.59)*2.5));
  if(kind==1)skin=mix(skin,vec3(254,199,168),.46);
  c=skin;
  if(desk==1)c=mix(c,vec3(94,47,51),.64*smoothstep(-12.,.4,local.y));
  else c=mix(c,vec3(107,58,66),.3*smoothstep(21.,83.,local.y));
  c=mix(c,vec3(255,226,164),.7*smoothstep(.78,.97,dot(normal,normalize(vec3(-.8,-.52,.05)))));
  c=mix(c,vec3(162,185,208),.51*smoothstep(.90,1.,dot(normal,normalize(vec3(.94,-.35,.025)))));

  if(graphic==1){
   // Broad costume-colour planes. The fingertip shade breaks only on its underside.
   float along=desk==1 ? (local.x*.41+local.y*1.6+local.z*.54+38.)/110.
                        : (local.x*.62+local.y*.47+5.)/84.;
   float key=desk==1 ? .26-normal.y*.73-normal.x*.28 : .23-normal.x*.61-normal.y*.64;
   float fold=desk==1 ? smoothstep(-.40,-.31,key) : smoothstep(-.42,-.33,key);
   float band=desk==1 ? smoothstep(0.,.09,key) : smoothstep(-.02,.08,key);
   vec3 base=mix(vec3(247,188,132),vec3(190,109,84),clamp(along,.0,1.));
   c=base - (1.-band)*vec3(28,32,18) - (1.-fold)*vec3(12,14,7);
   c+=vec3(5,8,7)*smoothstep(.70,.94,key);
   if(desk==1)c-=vec3(20,21,13)*smoothstep(-6.,0.,local.y);
  }
 }else if(kind==2){
  c=mix(vec3(12,21,38),vec3(37,54,76),smoothstep(-66.,36.,-local.y));
  if(local.y< -19.0||local.y>55.)c*=.6;
  if(abs(local.y+19.)<.35 ||abs(local.y-55.)<.35)c+=vec3(44,40,43);
  c+=vec3(9,12,16)*smoothstep(.0,.56,sin(local.x*.04+local.y*.021));
 }else if(kind==3){
  c=mix(vec3(34,40,57),vec3(176,189,201),saturate(l*.48+.47+.14*cos(local.y*.08)));
  if(abs(local.z)>3.15)c+=vec3(42,40,37);
  if(abs(local.y+23.)<.5||abs(local.y-56.)<.5)c*=.3;
 }else if(kind==4)c=vec3(6,11,18);
 else if(kind==5)c=vec3(104,163,201);
 else c=vec3(245,207,146);
 outColor=vec4(c/255.,1.);
}"""


@lru_cache(None)
def gpu():
    ctx = gl.create_standalone_context(backend="egl")
    sh = ctx.program(vertex_shader=vs, fragment_shader=fs)
    ctx.enable(gl.DEPTH_TEST)
    return ctx, sh


@lru_cache(4)
def target(w, h):
    glc, _ = gpu()
    tex = glc.texture((w, h), 4)
    dep = glc.depth_texture((w, h))
    return glc.framebuffer([tex], dep), dep


@lru_cache(10)
def get_model(table, level, cradle=False):
    p = desk_hand(level, cradle == 2) if table else grip(level, cradle)
    if cradle == 2:
        p.detail.clear()
    data = p.surface(0.79)
    return data if table else merged([data, handset()])


def camera(table, level, spin=0):
    if table:
        return axis(0, -24) @ axis(1, -10 + spin)
    return axis(1, 41 + spin + level * 5) @ axis(0, -4)


def draw(table, level, spin=0, scale=3, cradle=False, phone_only=False):
    ctx, sh = gpu()
    crop = (-39, -61, 199, 125) if table else (-66, -52, 161, 190)
    if spin:
        crop = (-155, -85, 310, 230)
    X, Y, W, H = crop
    w, h = W * scale, H * scale
    fb, depth = target(w, h)
    fb.use()
    fb.clear()
    M = camera(table, level, spin + (8 - level if not table and cradle == 2 else 0))
    sh["crop"].value = (X, Y, W, H)
    sh["turn"].write(M.T.astype("f").tobytes())
    sh["desk"].value = int(table)
    sh["graphic"].value = int(cradle == 2)
    v, f = handset() if phone_only else get_model(table, level, cradle)
    vb = ctx.buffer(v)
    ib = ctx.buffer(f)
    vao = ctx.vertex_array(sh, [(vb, "3f 3f 1f", "pos", "norm", "material")], ib)
    vao.render()
    vao.release()
    ib.release()
    vb.release()
    im = (
        np.frombuffer(fb.read(components=4, alignment=1), np.uint8)
        .reshape((h, w, 4))
        .copy()
    )
    z = (0.5 - np.frombuffer(depth.read(), np.float32).reshape((h, w))) * 320
    # Short-range ambient occlusion and cast shadows, in the same camera as the normals.
    shadow = np.zeros_like(z)
    contact = np.zeros_like(z)
    for j in (1, 2, 4, 6, 9, 13):
        k = round(scale * j)
        q = np.roll(z, (round(k * 0.56), k), (0, 1)) - z
        shadow = np.maximum(shadow, np.clip((q - j * 0.8) / 4, 0, 1) * (1 - j * 0.044))
    for i, j in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        q = np.roll(z, (j * scale * 2, i * scale * 2), (0, 1)) - z
        contact += np.clip((q - 2) * 0.24, 0, 1)
    dark = cv2.GaussianBlur(shadow * 0.24 + contact * 0.11, (0, 0), 0.55 * scale)
    if cradle == 2:
        dark[im[:, :, 0] > 110] *= 0.24
    im[:, :, :3] = (
        (im[:, :, :3] * (1 - dark[:, :, None] * [0.74, 0.94, 0.87]))
        .clip(0, 255)
        .astype("uint8")
    )
    return im, crop, M


if __name__ == "__main__":
    import time

    for tbl in [0, 1]:
        t = time.time()
        frames = []
        for s in [0, 1]:
            im, c, M = draw(tbl, s, scale=4)
            frames.append(
                np.where(
                    im[:, :, 3:] > 0,
                    im[:, :, :3],
                    np.array([41, 46, 61], dtype="uint8"),
                )
            )
        print(time.time() - t, get_model(tbl, 0)[0].shape)
        cv2.imwrite(
            "/tmp/hand%d.jpg" % tbl,
            cv2.cvtColor(np.hstack(frames), cv2.COLOR_RGB2BGR),
            [1, 97],
        )
