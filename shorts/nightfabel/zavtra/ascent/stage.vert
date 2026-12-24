#version 330
uniform mat4 world;
uniform mat4 vp;
in vec3 position, normal, tint;
in vec2 coords;
in float material;
out vec3 P,N,C,L;
out vec2 uv;
flat out int kind;
void main(){
    vec4 p = world*vec4(position,1);
    P=p.xyz; L=position;
    N=mat3(world)*normal; C=tint;
    uv=coords;
    kind=int(material+.01);
    gl_Position=vp*p;
}
