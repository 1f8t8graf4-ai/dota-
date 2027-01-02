"""обратная таблица цвета: какой свет дать рисунку, чтобы после цветокоррекции Blender вышел ровно заданный цвет"""
import bpy,numpy as np,os,sys
def sdelat(exp=.22,look="AgX - Medium High Contrast",n=84,f="obr.npz"):
    s=bpy.context.scene; s.view_settings.view_transform="AgX"; s.view_settings.look=look; s.view_settings.exposure=exp; s.render.image_settings.file_format="PNG"; s.render.image_settings.color_mode="RGB"; s.render.image_settings.color_depth="16"
    g=np.r_[0,2.**np.linspace(-9,3.5,n-1)]; X=np.stack(np.meshgrid(g,g,g,indexing="ij"),-1).reshape(-1,3); w=1024; h=-(-len(X)//w); A=np.zeros((w*h,4),np.float32); A[:len(X),:3]=X; A[:,3]=1
    im=bpy.data.images.new("t",w,h,float_buffer=True); im.colorspace_settings.name="Linear Rec.709"; im.pixels.foreach_set(A.ravel()); im.update(); im.save_render(os.path.abspath("_o.png"),scene=s)
    j=bpy.data.images.load(os.path.abspath("_o.png")); j.colorspace_settings.name="Non-Color"; B=np.empty(w*h*4,np.float32); j.pixels.foreach_get(B); np.savez_compressed(f,X=X.astype(np.float32),Y=B.reshape(-1,4)[:len(X),:3])
if __name__=="__main__": sdelat()
